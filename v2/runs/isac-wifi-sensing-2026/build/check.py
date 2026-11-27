"""Contract checks on the delivered InputGatedEvidence.md (read-only over the document and run inputs)."""
import os, re, sys, json, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from extract import parse_deltas, meta_rows, placements, state
import citation_form

HERE = os.path.dirname(os.path.abspath(__file__))
RUN = os.path.dirname(HERE)
DOC = os.path.join(RUN, 'InputGatedEvidence.md')

fails = []
CHECKS = [0]
def check(name, ok, detail=''):
    CHECKS[0] += 1
    print(('PASS  ' if ok else 'FAIL  ') + name + (': ' + detail if detail else ''))
    if not ok:
        fails.append(name)

def load():
    return open(DOC, encoding='utf-8').read()

def citation_map():
    """{rendered form: study id} for the tree style `[Liu 2024]` and the narrative style `[Liu, 2024]`."""
    tree, narrative = {}, {}
    for sid, (name, year) in citation_form.build().items():
        tree['%s %s' % (name, year)] = sid
        narrative['%s, %s' % (name, year)] = sid
    return tree, narrative

def cited(form_map, text, pattern):
    """Study ids for every citation in `text` matching `pattern`; group 1 is the form body."""
    ids, bad = set(), []
    for groups in re.findall(pattern, text):
        if isinstance(groups, tuple):
            body = ', '.join(groups).strip()
        else:
            body = groups.strip()
        sid = form_map.get(body)
        if sid:
            ids.add(sid)
        else:
            bad.append(body)
    return ids, bad

def main():
    doc = load()
    lines = doc.split('\n')
    delt = parse_deltas(); meta = meta_rows(); state_ = state(); pl = placements()
    included = [s['id'] for s in state_['studies'] if s['disposition'] == 'included']
    tree_forms, narrative_forms = citation_map()

    # ---- six numbered top-level sections
    h2 = [l for l in lines if l.startswith('## ')]
    check('exactly six H2 sections', len(h2) == 6, str(len(h2)))
    nums = [re.match(r'## (\d)\. ', h).group(1) for h in h2 if re.match(r'## (\d)\. ', h)]
    check('sections numbered 1..6 in order', nums == list('123456'), ','.join(nums))
    check('no other deliverable file in run root',
          not [f for f in os.listdir(RUN) if f.endswith('.md') and f not in
               ('InputGatedEvidence.md', 'protocol.md', 'tree.md', 'synthesis.md', 'duplicates.md')])

    # ---- paper table
    rows = [l for l in lines if re.match(r'^\| S[12]-\d{3} \|', l)]
    ids = [l.split('|')[1].strip() for l in rows]
    check('paper table has 346 rows', len(rows) == 346, str(len(rows)))
    check('paper table ids are distinct', len(set(ids)) == len(ids), str(len(set(ids))))
    check('every included id appears in the paper table', set(included) <= set(ids),
          'missing ' + str(sorted(set(included) - set(ids))[:5]))
    check('paper table rows equal included set', set(ids) == set(included), str(len(included)))
    check('sixteen columns per row', all(len(r.split('|')) == 18 for r in rows),
          str(collections.Counter(len(r.split('|')) for r in rows)))

    # ---- bibtex
    bib = doc.split('```bibtex', 1)[1].split('```', 1)[0]
    entries = re.findall(r'^@\w+\{([^,]+),', bib, re.M)
    check('bibtex entry count equals paper-table works', len(entries) == len(rows) == 346,
          '%d entries' % len(entries))
    check('bibtex keys are distinct', len(set(entries)) == len(entries))
    check('every entry carries a tier tag', bib.count('keywords = {evidence}') == len(entries),
          str(bib.count('keywords = {evidence}')))
    check('grep -c "^@" equals cited works',
          len(re.findall(r'^@', bib, re.M)) == len(set(ids)), str(len(re.findall(r'^@', bib, re.M))))

    # ---- citations resolve to study ids and to BibTeX keys
    check('every citation form maps to exactly one study', len(set(tree_forms.values())) == len(included)
          and len(set(narrative_forms.values())) == len(included),
          '%d tree forms, %d narrative forms over %d included' % (
              len(set(tree_forms.values())), len(set(narrative_forms.values())), len(included)))
    tree_region = doc.split('## 2. Taxonomy tree', 1)[1].split('## 3. Literature review', 1)[0]
    narrative_region = doc.split('## 3. Literature review', 1)[1].split('## 4. Next-search worklist', 1)[0]
    tree_block = tree_region.split('```text', 1)[1].split('```', 1)[0]
    body_ids, body_bad = cited(tree_forms, tree_block, r'\[([^\[\]\n]+?)\]\[E\]')
    check('every tree citation resolves by its author-year form', not body_bad,
          'unresolved ' + str(body_bad[:3]) + ' (%d resolved)' % len(body_ids))
    check('tree citations resolve to included studies', body_ids <= set(included),
          str(sorted(body_ids - set(included))[:5]))
    check('tree citations resolve to bibtex keys', body_ids <= set(entries),
          'dangling ' + str(sorted(body_ids - set(entries))[:5]))
    id_form = re.findall(r'\[(S[12]-\d{3}) (\d{4}[a-z]?)\]\[E\]', tree_block)
    check('only the two documented studies are cited by study id in the tree',
          sorted(sid for sid, _ in id_form) == ['S2-300', 'S2-609'], str(id_form))
    check('tree note states which studies are cited by study id',
          'S2-609' in tree_region and 'S2-300' in tree_region and 'cited by study id' in tree_region)
    check('tree note states the lettered disambiguation mapping',
          'Chaudhari & Pise & Fukate & Gawande 2026a' in tree_region
          and 'Hasanzadeh & Valaee 2026c' in tree_region)
    check('tree note cites R-5.3-13 for the short form', 'R-5.3-13' in tree_region)
    narr_bodies = re.findall(r'\[([^\[\]\n]+?), (\d{4}[a-z]?)\]', narrative_region)
    narr_ids, narr_bad = cited(narrative_forms, narrative_region, r'\[([^\[\]\n]+?), (\d{4}[a-z]?)\]')
    check('every narrative citation resolves by its `[Author, Year]` form', not narr_bad,
          'unresolved ' + str(narr_bad[:3]) + ' (%d citations, %d studies)' % (len(narr_bodies), len(narr_ids)))
    check('narrative citations resolve to bibtex keys', narr_ids <= set(entries),
          'dangling ' + str(sorted(narr_ids - set(entries))[:5]))
    check('narrative uses the comma form and no id form',
          not re.findall(r'\[S[12]-\d{3}[,\s]\d{4}', narrative_region)
          and narrative_region.count('[Author, Year]') >= 1)
    check('narrative preamble cites R-6-01 and the tree note R-5.3-13',
          'R-6-01' in narrative_region.split('### 3.1')[0] and 'R-5.3-13' in tree_region)
    check('no undocumented study-id citation remains anywhere',
          set(re.findall(r'\[(S[12]-\d{3}) (?:\d{4}|n\.d\.)\]', doc)) <= {'S2-300', 'S2-609'})
    brack = set(re.findall(r'\((S[12]-\d{3})\)', doc))
    check('no bracketed working-state id used as a citation', not (brack - set(entries)),
          str(sorted(brack - set(entries))[:5]))

    # ---- provenance
    prov = doc.split('### 1.7 ', 1)[1].split('#### 1.7.1', 1)[0]
    qrows = [l for l in prov.split('\n') if re.match(r'^\| (Q|C)-', l)]
    check('provenance table has 37 rows', len(qrows) == 37, str(len(qrows)))
    check('provenance rows equal state queries', len(qrows) == len(state_['queries']))
    qids = [l.split('|')[1].strip() for l in qrows]
    check('provenance ids match state order', qids == [q['id'] for q in state_['queries']])
    chase = [l for l in doc.split('#### 1.7.1')[1].split('### 1.8')[0].split('\n') if re.match(r'^\| C-', l)]
    check('chase seed table has 20 rows with seed ids', len(chase) == 20 and all(
        re.match(r'\| C-S[12]-\d{3}-01 \| S[12]-\d{3} \|', l) for l in chase), str(len(chase)))

    # ---- tree
    tree = doc.split('```text', 1)[1].split('```', 1)[0]
    check('tree draws 302 [E] citations', len(re.findall(r'\[E\]', tree)) == 302,
          str(len(re.findall(r'\[E\]', tree))))
    check('tree has no A/X/G tier', not re.search(r'\[(A|X|G)\]', tree))
    check('no unknown/not-applicable design token', '{unknown}' not in doc and '{n/a}' not in doc)
    check('every [E] has a design annotation',
          len(re.findall(r'\[E\]\{[^}]+\}', tree)) == 302,
          str(len(re.findall(r'\[E\]\{[^}]+\}', tree))))
    drawn = {r['study_id'] for r in pl if r['tier'] == 'E'}
    notdrawn = {r['study_id'] for r in pl if r['tier'] != 'E'}
    check('tree citations equal placements drawn set', body_ids == drawn,
          'diff ' + str(len(body_ids ^ drawn)))
    note = doc.split('**Not drawn (44 included studies).**', 1)[1].split('These 44 studies are absent')[0]
    note_ids, note_bad = cited(tree_forms, note, r'\[([^\[\]\n]+?)\]')
    check('not-drawn note lists exactly the 44 undrawn', note_ids == notdrawn and not note_bad,
          'diff ' + str(len(note_ids ^ notdrawn)) + (' unresolved ' + str(note_bad[:3]) if note_bad else ''))
    check('not-drawn note states that it groups by reason, not by an E-field token',
          'by the reason a study is not drawn, not by an E-field token' in doc.replace('\n', ' '))
    check('not-drawn note carries the three reason groups with their counts',
          all(s in note.replace('\n', ' ') for s in ('(26;', '(4;', '(14;')))
    check('level-1 nodes are the approved subtopics',
          tree.count('├── Arrival direction map (DoA)') == 1 and tree.count('└── Wi-Fi Sensing') == 1)

    # ---- worklist
    wl = doc.split('## 4. Next-search worklist', 1)[1].split('## 5. Paper table', 1)[0]
    wlines = [l for l in wl.split('\n') if l.strip()]
    wbullets = [l for l in wlines if l.startswith('- ')]
    check('worklist is at most 12 content lines', len(wlines) <= 12, str(len(wlines)))
    check('worklist has the four headings', all(h in wl for h in
          ('**Open work**', '**Gaps**', '**Terms to try**', '**Where to look**')))
    check('worklist states its own line and item counts',
          re.search(r'Twelve lines: four headings, seven bullets and this closing line', wl) is not None
          and len(wlines) == 12 and len(wbullets) == 7,
          '%d lines, %d bullets' % (len(wlines), len(wbullets)))
    check('worklist names no query id or exclusion clause',
          not re.search(r'Q-S[12]-|dup_of=|stage1_excluded|not_question', wl))
    designs = collections.defaultdict(set)
    for body, design in re.findall(r'\[([^\[\]\n]+?)\]\[E\]\{([^}]+)\}', tree_block):
        sid = tree_forms.get(body.strip())
        if sid:
            designs[sid].add(design)
    leaves = collections.defaultdict(set)
    for r in pl:
        if r['tier'] == 'E':
            leaves[r['level3']].add(r['study_id'])
    simonly = sorted(leaf for leaf, ids in leaves.items()
                     if ids and all(designs.get(i) == {'sim'} for i in ids))
    unnamed = [leaf for leaf in simonly if leaf not in wl]
    check('worklist gaps name every leaf whose drawn citations are all `{sim}`', not unnamed,
          '%d sim-only leaves, missing %s' % (len(simonly), unnamed))
    blob = ' '.join([m['title'] for m in meta.values()]).lower()
    for sid, d in delt.items():
        blob += ' ' + ' '.join(d['fields'].values()).lower() + ' ' + d['limitations'].lower()
    terms = [t.strip().lstrip('- ').rstrip('.') for t in
             wl.split('**Terms to try**')[1].split('**Where to look**')[0].strip().split(';') if t.strip()]
    check('worklist terms are at most 8', len(terms) <= 8, str(len(terms)))
    missing = [t for t in terms if t.rstrip('.') not in blob]
    check('every worklist term occurs in an included title or table row', not missing, str(missing))

    # ---- final check
    want = ['R-7-%d' % i for i in range(42, 72)]
    fc = doc.split('### 1.11 Final check', 1)[1]
    missing = [w for w in want if w not in fc]
    check('final check states every item R-7-42..R-7-71', not missing, str(missing))
    check('final check marks [V] and [C]', fc.count('[V]') >= 20 and fc.count('[C]') >= 3,
          'V=%d C=%d' % (fc.count('[V]'), fc.count('[C]')))

    # ---- status / scope line
    check('status is PROTOCOL_PARTIAL and never claimed as met',
          'PROTOCOL_PARTIAL' in doc and '`PROTOCOL_MET` is not claimed' in doc)
    norm = ' '.join(doc.replace('>', ' ').split())
    check('scope line is the state machine scope line, verbatim',
          ' '.join(state_['verification']['scope_line'].split()) in norm)
    check('manual scope line absent', 'No script ran.' not in doc)
    check('the quoted validator delivery line is the current one',
          'delivery: permitted -- state valid, G5 passed and the completion status agrees' in norm
          and 'delivery: blocked' not in doc)
    check('no stale gate state is reported',
          not [s for s in ('not evaluated: no tree yet', 'not evaluated: no deliverable yet',
                          'G5 delivery has not passed', 'gate G4 has not passed', 'gate G5 has not passed',
                          'structural_verification: manual') if s in norm])
    check('the C17 effort and bounded facts are quoted',
          'effort obligations=2, open bounded items=2, exceeded=0' in norm
          and '7 unique study/studies left unscreened' in norm
          and '19 unresolved study/studies within the operational limit' in norm)
    obl = sorted(set(re.findall(r'\bOBL-\d{2}\b', doc)))
    check('the obligation list carries exactly OBL-01..OBL-04',
          obl == ['OBL-01', 'OBL-02', 'OBL-03', 'OBL-04'], str(obl))
    kinds = {n: k for n, k in re.findall(r'OBL-(\d{2}) — `kind: (\w+)`', doc)}
    check('each obligation carries the kind the state records',
          kinds == {s['id'].split('-')[1]: s['kind'] for s in state_['obligations']}, str(kinds))
    r749 = [l for l in lines if l.startswith('| R-7-49 ')]
    check('the failed [C] row R-7-49 points at OBL-04 by id',
          len(r749) == 1 and 'OBL-04' in r749[0], (r749[0][-120:] if r749 else 'row missing'))
    r763 = [l for l in lines if l.startswith('| R-7-63 ')]
    unchecked_included = {s['id'] for s in state_['studies']
                          if s['disposition'] == 'included' and s['retraction'] == 'unchecked'}
    check('the R-7-63 evidence counts the drawn unchecked works correctly',
          len(r763) == 1 and '33 of those 34' in r763[0] and 'S2-015' in r763[0]
          and len(unchecked_included & drawn) == 33 and len(unchecked_included) == 34,
          '%d of %d drawn' % (len(unchecked_included & drawn), len(unchecked_included)))

    # ---- publisher families are derived and reproducible
    fam = json.load(open(os.path.join(HERE, 'stats.json'), encoding='utf-8'))['families']
    fam_para = ' '.join(doc.split('**Included studies per publisher family**', 1)[1].split(
        'Publication types of the included set')[0].split())
    doc_counts = sorted(int(n) for n in re.findall(r'(\d+) \(', fam_para))
    check('publisher-family counts match build/stats.json over bib/meta.tsv',
          doc_counts == sorted(fam.values()) and sum(fam.values()) == len(included),
          '%s vs %s' % (doc_counts, sorted(fam.values())))
    check('publisher-family derivation is stated with its grouping rule',
          'derived' in fam_para and 'DOI prefix' in fam_para and 'build/stats.json' in fam_para
          and '10.1109' in fam_para)

    # ---- accounting equations present with state values
    c = state_['counts']
    eqs = ['1,289 = 207 + 1,082', '1,082 = 7 + 1,075', '1,075 = 706 + 369',
           '369 = 4 + 19 + 346 + 0', '346 = 346 + 0']
    check('all five observed-count equations present', all(e in doc for e in eqs),
          str([e for e in eqs if e not in doc]))
    check('no count is undefined_by_environment', 'undefined_by_environment' in doc and
          'No count in this document is `undefined_by_environment`' in doc.replace('\n', ' '))

    # ---- forbidden claim vocabulary
    flat = doc.replace('\n', ' ')
    bad_claims = ['coverage guarantee', 'guarantees retrieval', 'independently screened by two',
                  'risk-of-bias score', 'formally exhaustive', 'all eligible studies were found']
    check('no forbidden claim language', not [b for b in bad_claims if b.lower() in flat.lower()])
    check('no unsupported counts from synthesis drift',
          not [n for n in ('1,032', '827 were', '337 of 346', '1,079 unresolved')
               if n in flat], 'disclosed 1,079 only as pre-audit denominator')

    print()
    print('%d checks, %d failed' % (CHECKS[0], len(fails)))
    if fails:
        print('FAILED: ' + '; '.join(fails))
        return 1
    print('ALL CHECKS PASS')
    return 0

if __name__ == '__main__':
    sys.exit(main())
