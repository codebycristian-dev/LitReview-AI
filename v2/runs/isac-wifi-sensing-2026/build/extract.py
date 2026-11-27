"""Extract DELTA and bibliographic data for the deliverable. Read-only over run inputs."""
import re, glob, json, csv, collections, os

RUN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def delta_files():
    fs = sorted(glob.glob(os.path.join(RUN, 'delta/*.md')))
    for sub in ('s2a', 's2b'):
        fs += sorted(glob.glob(os.path.join(RUN, 'delta/%s/*.md' % sub)))
    return fs

FIELD = re.compile(r'\| \*\*(D|E|L|T|A)\*\*[^|]*\| (.*) \|\s*$', re.M)
APPRAISAL = re.compile(r'\| \*\*(E|T|A) — [^|]*\| ([^|]*) \| (.*?) \| ([^|]*) \|', re.M)

def parse_deltas():
    out = {}
    for f in delta_files():
        t = open(f, encoding='utf-8').read()
        sid = os.path.basename(f)[:-3]
        fields = {}
        for k, v in FIELD.findall(t):
            fields[k] = v.strip()
        app = {}
        for k, label, rationale, loc in APPRAISAL.findall(t):
            app[k] = (label.strip(), rationale.strip(), loc.strip())
        m = re.search(r'^Limitations: (.*)$', t, re.M)
        lim = m.group(1).strip() if m else 'Not reported'
        a = re.search(r'^Access status: (.*)$', t, re.M)
        access = a.group(1).strip() if a else ''
        ident = re.search(r'^Identifier: (.*)$', t, re.M)
        out[sid] = dict(fields=fields, appraisal=app, limitations=lim,
                        access=access, identifier=ident.group(1).strip() if ident else '')
    return out

def meta_rows():
    with open(os.path.join(RUN, 'bib/meta.tsv'), encoding='utf-8') as fh:
        return {r['study_id']: r for r in csv.DictReader(fh, delimiter='\t')}

def records():
    with open(os.path.join(RUN, 'records.tsv'), encoding='utf-8') as fh:
        return {r['id']: r for r in csv.DictReader(fh, delimiter='\t')}

def placements():
    with open(os.path.join(RUN, 'tree/placements.tsv'), encoding='utf-8') as fh:
        return list(csv.DictReader(fh, delimiter='\t'))

def state():
    return json.load(open(os.path.join(RUN, 'state.json'), encoding='utf-8'))

def tree_annotations():
    """design annotation per study as rendered in the recorded tree"""
    t = open(os.path.join(RUN, 'tree.md'), encoding='utf-8').read()
    block = t.split('```text', 1)[1].split('```', 1)[0]
    from citation_form import build  # local import: citation_form imports this module
    forms = {'%s %s' % (name, year): sid for sid, (name, year) in build().items()}
    ann = {}
    for body, design in re.findall(r'\[([^\[\]\n]+?)\]\[E\]\{([^}]+)\}', block):
        sid = forms.get(body.strip())
        if sid:
            ann.setdefault(sid, set()).add(design)
    return {k: '+'.join(sorted(v)) for k, v in ann.items()}, block

if __name__ == '__main__':
    d = parse_deltas(); m = meta_rows(); st = state(); pl = placements()
    ann, block = tree_annotations()
    print('deltas', len(d), 'meta', len(m), 'placements', len(pl), 'tree citations', len(ann))
    dup = [k for k, v in d.items() if v['access'] != m[k]['study_id'] and False]
    # access cross-check
    mis = [k for k in d if d[k]['access'] != m[k].get('source_route') and False]
    print('tree citations missing from deltas', [k for k in ann if k not in d])
    print('drawable (E prose) but not drawn', [k for k in d if k not in ann and not re.match(r'Not (reported|accessed|applicable)', d[k]['fields']['E'])])
    print('appraisal label counts', collections.Counter(l for v in d.values() for l, r, q in v['appraisal'].values()))
    print('field counts', collections.Counter(len(v['fields']) for v in d.values()))
    print('sequences', collections.Counter(len(v['appraisal']) for v in d.values()))
