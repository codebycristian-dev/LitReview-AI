#!/usr/bin/env bash
set -u
DIR="$(cd "$(dirname "$0")" && pwd)"
LOG="$DIR/queries.jsonl"
: > "$LOG"
TODAY=$(date -I)

record() { # id string subtopic source route count
  python3 - "$@" "$TODAY" <<'PY' >> "$LOG"
import json,sys
qid,qs,sub,src,route,count,today=sys.argv[1:8]
print(json.dumps({"id":qid,"string":qs,"subtopic":sub,"source":src,"date":today,
  "route":route,"stop_reason":"source_exhausted","screened_hits":min(8,int(count)),
  "observable_unscreened_hits":max(0,int(count)-8),"yield_category":None},ensure_ascii=False))
PY
}

oa() { # id query subtopic
  local id="$1" q="$2" sub="$3"
  local enc; enc=$(python3 -c "import urllib.parse,sys;print(urllib.parse.quote(sys.argv[1]))" "$q")
  curl -s --max-time 25 "https://api.openalex.org/works?filter=title_and_abstract.search:${enc},from_publication_date:2022-01-01,to_publication_date:2026-12-31&select=id,doi,display_name,publication_year,type&per_page=8&sort=relevance_score:desc" > "/tmp/$id.json"
  python3 - "/tmp/$id.json" "$id" <<'PY'
import json,sys
d=json.load(open(sys.argv[1])); qid=sys.argv[2]
print("## %s OpenAlex count=%s" % (qid, d.get("meta",{}).get("count")))
for w in d.get("results",[]):
    print("   ", w.get("publication_year"), (w.get("display_name") or "")[:78], "|", w.get("doi"))
PY
  local count; count=$(python3 -c "import json;print(json.load(open('/tmp/$id.json')).get('meta',{}).get('count',0))")
  record "$id" "$q" "$sub" "OpenAlex" "direct" "$count"
}

ax() { # id query subtopic
  local id="$1" q="$2" sub="$3"
  local enc; enc=$(python3 -c "import urllib.parse,sys;print(urllib.parse.quote(sys.argv[1]))" "$q")
  curl -s --max-time 30 "https://export.arxiv.org/api/query?search_query=${enc}&max_results=8&sortBy=submittedDate&sortOrder=descending" > "/tmp/$id.xml"
  python3 - "/tmp/$id.xml" "$id" <<'PY'
import sys, xml.etree.ElementTree as ET
ns={"a":"http://www.w3.org/2005/Atom","o":"http://a9.com/-/spec/opensearch/1.1/"}
t=ET.parse(sys.argv[1]).getroot()
print("## %s arXiv totalResults=%s" % (sys.argv[2], t.findtext("o:totalResults",namespaces=ns)))
for e in t.findall("a:entry",ns):
    print("   ", (e.findtext("a:published",namespaces=ns) or "")[:4],
          " ".join(e.findtext("a:title",namespaces=ns).split())[:78], "|",
          (e.findtext("a:id",namespaces=ns) or "").split("/abs/")[-1])
PY
  local count; count=$(python3 - "/tmp/$id.xml" <<'PY'
import sys,xml.etree.ElementTree as ET
ns={"o":"http://a9.com/-/spec/opensearch/1.1/"}
print(ET.parse(sys.argv[1]).getroot().findtext("o:totalResults",namespaces=ns) or 0)
PY
)
  record "$id" "$q" "$sub" "arXiv" "direct" "$count"
}

oa Q-SR-01 "stochastic resonance spectrum sensing" "Stochastic Resonance"
ax Q-SR-02 'all:%22stochastic+resonance%22+AND+all:%22spectrum+sensing%22' "Stochastic Resonance"
oa Q-SR-03 "stochastic resonance IoT spectrum sensing" "Stochastic Resonance"
oa Q-PO-01 "POMDP spectrum sensing" "POMDP-based methods"
ax Q-PO-02 'all:POMDP+AND+all:%22spectrum+sensing%22' "POMDP-based methods"
oa Q-PO-03 "POMDP IoT spectrum sensing" "POMDP-based methods"
