"""Generate the mechanical parts of InputGatedEvidence.md from run inputs (read-only)."""
import sys, os, re, json, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from extract import parse_deltas, meta_rows, records, placements, state, tree_annotations, RUN

DEL = parse_deltas()
META = meta_rows()
REC = records()
PLACE = placements()
STATE = state()
ANN, TREEBLOCK = tree_annotations()
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)))

TYPE_MAP = {'journal-article': 'journal article', 'proceedings-article': 'conference paper', 'preprint': 'preprint'}
PEER_MAP = {'journal-article': 'Refereed (journal)',
            'proceedings-article': 'Refereed (conference)',
            'preprint': 'Not refereed (preprint at accessed version)'}

def fam(r):
    doi = r['doi'].strip().lower()
    if doi.startswith('10.48550'): return 'arXiv'
    if doi.startswith('10.1109'): return 'IEEE'
    if doi.startswith('10.3390'): return 'MDPI'
    if doi.startswith('10.1145'): return 'ACM'
    if doi.startswith('10.1016'): return 'Elsevier'
    if doi.startswith('10.1007') or doi.startswith('10.1038'): return 'Springer Nature'
    if doi.startswith('10.1049') or doi.startswith('10.1155') or doi.startswith('10.1002') or doi.startswith('10.1177'):
        return 'Wiley / IET / Hindawi'
    if doi.startswith('10.21203'): return 'Research Square (preprint server)'
    if doi.startswith('10.20944'): return 'Preprints.org (preprint server)'
    if doi: return 'Other publisher'
    if r['arxiv_id'].strip(): return 'arXiv'
    return 'No publisher identifier retrieved'

def esc(s):
    return re.sub(r'\s+', ' ', str(s)).replace('|', '\\|').strip()

def first_sentence(txt, cap=200):
    t = re.sub(r'\s+', ' ', txt).strip()
    m = re.match(r'(.+?[.!?])(\s|$)', t)
    s = m.group(1) if m else t
    if len(s) > cap:
        s = s[:cap].rsplit(' ', 1)[0] + ' …'
    return s

def paper_table():
    lines = ['| ID | Title | Authors | Year | Venue | Publication type | Peer-review status | D Domain | E Evidence | L Lens | T Technique | Key finding (A) | Limitations | E–T–A appraisal (label — brief grounded rationale) | Access | Identifier |',
             '|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|']
    for sid in sorted(DEL):
        d = DEL[sid]; m = META[sid]
        app = '; '.join(
            '**%s**: %s — %s' % (k, d['appraisal'][k][0], first_sentence(d['appraisal'][k][1]))
            for k in ('E', 'T', 'A'))
        ident = ('DOI ' + m['doi']) if m['doi'].strip() else (('arXiv ' + m['arxiv_id']) if m['arxiv_id'].strip() else 'Not retrieved')
        pdf = ident.split()[0] if ident != 'Not retrieved' else ''
        lines.append('| ' + ' | '.join([
            sid, esc(m['title']), esc(m['authors']) or 'Not retrieved',
            esc(m['year']) or 'Not retrieved', esc(m['venue']) or 'Not retrieved',
            TYPE_MAP[m['type']], PEER_MAP[m['type']],
            esc(d['fields']['D']), esc(d['fields']['E']), esc(d['fields']['L']),
            esc(d['fields']['T']), esc(d['fields']['A']), esc(d['limitations']),
            esc(app), esc(d['access']), esc(ident)]) + ' |')
    return '\n'.join(lines) + '\n'

def bibtex():
    src = open(os.path.join(RUN, 'bib/references.bib'), encoding='utf-8').read()
    entries = {}
    for chunk in re.split(r'\n(?=@)', src.strip()):
        m = re.match(r'@(\w+)\{([^,]+),', chunk)
        if m:
            entries[m.group(2)] = (m.group(1), chunk.strip())
    out = []
    for sid in sorted(entries):
        kind, body = entries[sid]
        body = body.rstrip()
        if not body.endswith('}'):
            raise SystemExit('unterminated entry ' + sid)
        inner = body[:-1].rstrip()
        if 'keywords' not in inner:
            inner += ',\n  keywords = {evidence}'
        if inner.rstrip().endswith(','):
            inner = inner.rstrip()[:-1]
        out.append(inner + '\n}')
    missing = [s for s in DEL if s not in entries]
    extra = [s for s in entries if s not in DEL]
    assert not missing and not extra, (missing, extra)
    return '\n\n'.join(out) + '\n'

def provenance():
    q = STATE['queries']
    rows = ['| Query ID | Exact query string | Subtopic | Source | Date | Route | Observed screened | Observable unscreened | Stop reason |',
            '|---|---|---|---|---|---|---|---|---|']
    for x in q:
        rows.append('| %s | %s | %s | %s | %s | %s | %s | %s | `%s` |' % (
            x['id'], esc(x['string']), esc(x['subtopic']), esc(x['source']), x['date'],
            '`%s`' % x['route'], x['screened_hits'], x['observable_unscreened_hits'],
            x['stop_reason']))
    return '\n'.join(rows)

def chase_table():
    q = [x for x in STATE['queries'] if x.get('kind') == 'chase']
    seeds = {s: i for i, s in enumerate([y for y in STATE['chase']['per_subtopic'][0]['seeds']] +
                                        [y for y in STATE['chase']['per_subtopic'][1]['seeds']])}
    rows = ['| Chase record | Seed study | Subtopic branch | Source / route | Date | Screened | Observable unscreened | Stop reason |',
            '|---|---|---|---|---|---|---|---|']
    branch = {}
    for s in STATE['chase']['per_subtopic'][0]['seeds']: branch[s] = 'Arrival direction map (DoA)'
    for s in STATE['chase']['per_subtopic'][1]['seeds']: branch[s] = 'Wi-Fi Sensing'
    for x in q:
        seed = re.search(r'C-(S[12]-\d+)-01', x['id']).group(1)
        rows.append('| %s | %s | %s | OpenAlex / `citation_chase` | %s | %s | %s | `%s` |' % (
            x['id'], seed, branch.get(seed, ''), x['date'], x['screened_hits'],
            x['observable_unscreened_hits'], x['stop_reason']))
    return '\n'.join(rows)

def stats():
    inc = [s['id'] for s in STATE['studies'] if s['disposition'] == 'included']
    fams = collections.Counter(fam(META[s]) for s in inc)
    cov = [x for x in STATE['queries'] if x.get('kind') == 'coverage']
    ch = [x for x in STATE['queries'] if x.get('kind') == 'chase']
    out = dict(
        counts=STATE['counts'],
        n_queries=len(STATE['queries']), n_cov=len(cov), n_chase=len(ch),
        cov_screened=sum(x['screened_hits'] for x in cov),
        cov_unscreened=sum(x['observable_unscreened_hits'] for x in cov),
        chase_screened=sum(x['screened_hits'] for x in ch),
        chase_unscreened=sum(x['observable_unscreened_hits'] for x in ch),
        cov_stops=dict(collections.Counter(x['stop_reason'] for x in cov)),
        chase_stops=dict(collections.Counter(x['stop_reason'] for x in ch)),
        families={k: v for k, v in fams.most_common()},
        n_families=len(fams), max_family=fams.most_common(1),
        access=dict(collections.Counter(s['access_status'] for s in STATE['studies'] if s['disposition'] == 'included')),
        retraction=dict(collections.Counter(s['retraction'] for s in STATE['studies'] if s['disposition'] == 'included')),
        types=dict(collections.Counter(META[s]['type'] for s in inc)),
        notdrawn=dict(collections.Counter(r['level3'] for r in PLACE if r['tier'] != 'E')),
        n_drawn=sum(1 for r in PLACE if r['tier'] == 'E'),
        unresolved=[(s['id'], s['unresolved_impact']) for s in STATE['studies'] if s['disposition'] == 'unresolved'],
        appraisal=dict(collections.Counter(l for v in DEL.values() for l, r, q in v['appraisal'].values())),
        coverage=[(c['source'], c['subtopic'], c['status']) for c in STATE['coverage_cells']],
        n_sources=len(STATE['sources']), sources_by_class=dict(collections.Counter(s['class'] for s in STATE['sources'])),
        queries_per_subtopic=dict(collections.Counter(x['subtopic'] for x in cov)),
        plan_budget=STATE['run']['protocol']['query_budget'],
    )
    return out

if __name__ == '__main__':
    open(os.path.join(OUT, 'paper_table.md'), 'w', encoding='utf-8').write(paper_table())
    open(os.path.join(OUT, 'bibtex.md'), 'w', encoding='utf-8').write(bibtex())
    open(os.path.join(OUT, 'provenance.md'), 'w', encoding='utf-8').write(provenance())
    open(os.path.join(OUT, 'chase_table.md'), 'w', encoding='utf-8').write(chase_table())
    json.dump(stats(), open(os.path.join(OUT, 'stats.json'), 'w', encoding='utf-8'), indent=1)
    print(json.dumps(stats(), indent=1))
