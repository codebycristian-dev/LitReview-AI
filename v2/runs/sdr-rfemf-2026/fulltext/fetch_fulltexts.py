#!/usr/bin/env python3
"""Fetch every advanced record whose full text is reachable without credentials.

Routes handled (see ../access-audit.tsv):
  oa_pdf           -> download best_oa_location.pdf_url
  direct_publisher -> resolve an OpenAlex record by title, then download its pdf_url
  anything else    -> skipped, stays in manifest.tsv for the requester

Writes auto/<study_id>.pdf and fetch-log.tsv with one row per attempt. Nothing is
assumed: a record is logged as fetched only when the download is a PDF of nonzero
size, and every failure keeps the HTTP status or error text observed.
"""
import csv
import json
import os
import re
import time
import urllib.error
import urllib.parse
import urllib.request

RUN = os.path.dirname(os.path.abspath(__file__))
AUDIT = os.path.join(RUN, "..", "access-audit.tsv")
INDEX = os.path.join(RUN, "..", "studies-index.tsv")
AUTO = os.path.join(RUN, "auto")
UA = {"User-Agent": "litreviewe/2.0 (sdr-rfemf-2026; full-text acquisition)"}
OA = "https://api.openalex.org/works?"


def get_json(url, timeout=60):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as f:
        return f.status, json.load(f)


def download(url, timeout=90):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as f:
        body = f.read()
        return f.status, f.headers.get("Content-Type", ""), body


def resolve_pdf_by_title(title):
    """Ask OpenAlex for the record by title and return its open pdf url, if any."""
    if not title:
        return None, "no title recorded"
    params = {"filter": "title.search:" + title[:180], "per-page": 3, "select": "id,title,open_access,best_oa_location"}
    try:
        status, d = get_json(OA + urllib.parse.urlencode(params))
    except urllib.error.HTTPError as e:
        return None, f"openalex title search HTTP {e.code}"
    except Exception as e:  # noqa: BLE001 - transport errors are evidence too
        return None, f"openalex title search failed: {e}"
    if status != 200 or not d.get("results"):
        return None, "openalex title search returned no record"
    best = d["results"][0]
    bol = best.get("best_oa_location") or {}
    if bol.get("pdf_url"):
        return bol["pdf_url"], f"resolved via title search to {best['id'].rsplit('/', 1)[-1]}"
    return None, f"title search matched {best['id'].rsplit('/', 1)[-1]} without an open pdf"


def main():
    os.makedirs(AUTO, exist_ok=True)
    audit = list(csv.DictReader(open(os.path.join(RUN, "..", "access-audit.tsv")), delimiter="\t"))
    titles = {r["study_id"]: r["title"] for r in csv.DictReader(open(INDEX), delimiter="\t")}
    log = []
    for row in audit:
        route = row["fetch_route"]
        if route not in ("oa_pdf", "direct_publisher"):
            continue
        sid = row["study_id"]
        dest = os.path.join(AUTO, sid + ".pdf")
        url, note = row["pdf_url"], ""
        if route == "direct_publisher":
            url, note = resolve_pdf_by_title(titles.get(sid, ""))
        if not url:
            log.append([sid, route, "", "NO_URL", note or "no pdf url recorded"])
            print(f"{sid}: NO_URL ({note})", flush=True)
            continue
        if os.path.exists(dest) and os.path.getsize(dest) > 1024:
            log.append([sid, route, url, "ALREADY_PRESENT", note])
            continue
        try:
            status, ctype, body = download(url)
            if status == 200 and body[:4] == b"%PDF" and len(body) > 1024:
                with open(dest, "wb") as f:
                    f.write(body)
                log.append([sid, route, url, f"OK {len(body)}", note])
                print(f"{sid}: OK {len(body)} bytes", flush=True)
            else:
                log.append([sid, route, url, f"NOT_PDF status={status} ctype={ctype} bytes={len(body)}", note])
                print(f"{sid}: NOT_PDF status={status} ctype={ctype}", flush=True)
        except urllib.error.HTTPError as e:
            log.append([sid, route, url, f"HTTP {e.code}", note])
            print(f"{sid}: HTTP {e.code}", flush=True)
        except Exception as e:  # noqa: BLE001
            log.append([sid, route, url, f"ERROR {type(e).__name__}: {e}", note])
            print(f"{sid}: ERROR {type(e).__name__}", flush=True)
        time.sleep(0.4)
    with open(os.path.join(RUN, "fetch-log.tsv"), "w", newline="") as f:
        w = csv.writer(f, delimiter="\t")
        w.writerow(["study_id", "route", "url", "result", "note"])
        w.writerows(log)
    ok = sum(1 for r in log if r[3].startswith("OK") or r[3] == "ALREADY_PRESENT")
    print(f"SUMMARY attempted={len(log)} fetched={ok} failed={len(log) - ok}", flush=True)


if __name__ == "__main__":
    main()
