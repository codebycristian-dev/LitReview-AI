#!/usr/bin/env bash
set -u
DIR="$(cd "$(dirname "$0")" && pwd)"; LOG="$DIR/queries.jsonl"; TODAY=$(date -I)
rec() { python3 - "$@" "$TODAY" <<'PY' >> "$LOG"
import json,sys
qid,qs,sub,src,route,kind,count,today=sys.argv[1:9]
c=int(count); per=10
print(json.dumps({"id":qid,"string":qs,"subtopic":sub,"source":src,"date":today,"route":route,
 "kind":kind,"stop_reason":"source_exhausted","screened_hits":min(per,c),
 "observable_unscreened_hits":max(0,c-per),"yield_category":None},ensure_ascii=False))
PY
}
oa() { local id="$1" q="$2" sub="$3"
  local enc; enc=$(python3 -c "import urllib.parse,sys;print(urllib.parse.quote(sys.argv[1]))" "$q")
  curl -s --max-time 30 "https://api.openalex.org/works?search=${enc}&filter=from_publication_date:2019-01-01,to_publication_date:2026-12-31&select=id,doi,display_name,publication_year,type&per_page=10&sort=relevance_score:desc" > "/tmp/$id.json"
  python3 - "/tmp/$id.json" "$id" <<'PY'
import json,sys
d=json.load(open(sys.argv[1])); print("## %s OpenAlex count=%s" % (sys.argv[2], d.get("meta",{}).get("count")))
for w in d.get("results",[]):
    print("  -",w.get("publication_year"),w.get("type"),(w.get("display_name") or "")[:88],"|",(w.get("doi") or "").replace("https://doi.org/",""))
PY
  rec "$id" "$q" "$sub" "OpenAlex" "direct" "coverage" "$(python3 -c "import json;print(json.load(open('/tmp/$id.json')).get('meta',{}).get('count',0))")"
}
ax() { local id="$1" q="$2" sub="$3"
  local enc; enc=$(python3 -c "import urllib.parse,sys;print(urllib.parse.quote(sys.argv[1]))" "$q")
  curl -s --max-time 30 "https://export.arxiv.org/api/query?search_query=${enc}&max_results=10&sortBy=relevance" > "/tmp/$id.xml"
  python3 - "/tmp/$id.xml" "$id" <<'PY'
import sys, xml.etree.ElementTree as ET
ns={"a":"http://www.w3.org/2005/Atom","o":"http://a9.com/-/spec/opensearch/1.1/"}
t=ET.parse(sys.argv[1]).getroot()
print("## %s arXiv totalResults=%s" % (sys.argv[2], t.findtext("o:totalResults",namespaces=ns)))
for e in t.findall("a:entry",ns):
    print("  -",(e.findtext("a:published",namespaces=ns) or "")[:4]," ".join(e.findtext("a:title",namespaces=ns).split())[:88],"|",(e.findtext("a:id",namespaces=ns) or "").split("/abs/")[-1])
PY
  rec "$id" "$q" "$sub" "arXiv" "direct" "coverage" "$(python3 - "/tmp/$id.xml" <<'PY'
import sys,xml.etree.ElementTree as ET
ns={"o":"http://a9.com/-/spec/opensearch/1.1/"}
print(ET.parse(sys.argv[1]).getroot().findtext("o:totalResults",namespaces=ns) or 0)
PY
)"
}
S1="SDR sensing and RF-EMF metrological quantification"
S2="Cooperative sense and machine learning in dense IoT"
S3="RF-EMF interior mapping and selective sampling"
oa Q1-S1 "software defined radio spectrum sensing RF electromagnetic field exposure measurement" "$S1"
ax Q2-S1 'all:%22software+defined+radio%22+AND+all:%22spectrum+sensing%22' "$S1"
oa Q1-S2 "cooperative spectrum sensing machine learning dense IoT" "$S2"
ax Q2-S2 'all:%22cooperative+spectrum+sensing%22+AND+all:%22machine+learning%22' "$S2"
oa Q1-S3 "indoor electromagnetic field mapping radiofrequency exposure spatial interpolation selective sampling" "$S3"
ax Q2-S3 'all:%22electromagnetic+field%22+AND+all:indoor+AND+all:mapping' "$S3"
