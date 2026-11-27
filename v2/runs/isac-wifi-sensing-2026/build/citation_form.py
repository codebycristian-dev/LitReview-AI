"""Author-year short forms for every citation in the deliverable (one source of truth).

The delivered short form is built from `bib/meta.tsv`, so the tree, the narrative and the
BibTeX block cannot drift apart. The rules, which the delivered tree note states verbatim:

1. The form is the first author's family name plus the bibliography year, e.g. `[Liu 2024]`.
2. Where two included studies would share that form, the next author's family name is added
   (`[Liu & Li 2024]`, then three names, and so on) until the form is unique over the 346
   included studies.
3. Where two included studies carry an identical author list and year, the year takes a
   lower-case letter in ascending study-id order (e.g. `[Chaudhari & Pise & Fukate & Gawande
   2026a]`), and the delivered tree note maps every letter to its study id.
4. Two studies are cited by study id instead: S2-609 has no retrieved author list, and S2-300's
   first author is a single unparseable token (`于慧潇`) with no family/given split.
"""
import collections
import re

from extract import meta_rows, state

#: Studies cited by study id rather than by author (see rule 4 above).
ID_FALLBACK = {
    'S2-609': 'no author list was retrieved',
    'S2-300': 'the first author is a single unparseable token with no family/given split',
}

_cache = {}


def _family_names(row):
    """Family name of each author, in the order `bib/meta.tsv` records them."""
    raw = row['authors'].strip()
    if not raw:
        return []
    names = []
    for part in raw.split(';'):
        part = part.strip()
        if not part:
            continue
        names.append(part.split(',')[0].strip() if ',' in part else part)
    return names


def _year(row):
    return row['year'].strip()


def build():
    """Return {study_id: (short_form_without_year, year)} for every included study."""
    if _cache:
        return _cache
    meta = meta_rows()
    included = [s['id'] for s in state()['studies'] if s['disposition'] == 'included']
    names = {sid: _family_names(meta[sid]) for sid in included}
    years = {sid: _year(meta[sid]) for sid in included}
    forms = {}
    for sid in ID_FALLBACK:
        forms[sid] = (sid, years.get(sid, ''))
    pending = [sid for sid in included if sid not in ID_FALLBACK]
    max_depth = max([len(names[sid]) for sid in pending] + [1])
    for depth in range(1, max_depth + 1):
        groups = collections.defaultdict(list)
        for sid in pending:
            groups[(' & '.join(names[sid][:depth]), years[sid])].append(sid)
        remaining = []
        for (name, year), ids in groups.items():
            if len(ids) == 1:
                forms[ids[0]] = (name, year)
            else:
                remaining.extend(ids)
        pending = remaining
        if not pending:
            break
    # identical author lists and year: letters in ascending study-id order
    for (name, year), ids in _groups(pending, names, years, max_depth).items():
        for i, sid in enumerate(sorted(ids)):
            forms[sid] = (name, year + chr(ord('a') + i))
    missing = [sid for sid in included if sid not in forms]
    if missing:
        raise SystemExit('no citation form for ' + ', '.join(missing))
    values = [v for v in forms.values()]
    if len(set(values)) != len(values):
        raise SystemExit('citation forms are not one-to-one')
    _cache.update(forms)
    return _cache


def _groups(pending, names, years, depth):
    groups = collections.defaultdict(list)
    for sid in pending:
        groups[(' & '.join(names[sid][:depth]), years[sid])].append(sid)
    return groups


def cite(study_id, comma=False):
    """Delivered citation for a study, e.g. `[Liu & Li 2024]` or with `comma=True` `[Liu & Li, 2024]`."""
    name, year = build()[study_id]
    return '[%s%s %s]' % (name, ',' if comma else '', year)


def tree_cite(study_id):
    return cite(study_id, comma=False)


def narrative_cite(study_id):
    return cite(study_id, comma=True)


def resolve(short_form, comma=False):
    """Map a rendered citation body (without brackets) back to its study id, or None."""
    want = short_form.strip()
    if not comma:
        pass
    for sid, (name, year) in build().items():
        rendered = '%s%s %s' % (name, ',' if comma else '', year)
        if rendered == want:
            return sid
    return None


def lettered():
    """Studies whose short form carries a disambiguating letter, ascending by form."""
    out = []
    for sid, (name, year) in build().items():
        if year and not year.isdigit() and re.match(r'^\d{4}[a-z]$', year):
            out.append((sid, name, year))
    return sorted(out, key=lambda r: (r[1], r[2]))


if __name__ == '__main__':
    forms = build()
    for sid in sorted(forms):
        print(sid, cite(sid), cite(sid, comma=True))
    print()
    print('id fallbacks:', {sid: ID_FALLBACK[sid] for sid in ID_FALLBACK})
    print('lettered:', lettered())
    print('distinct forms:', len(forms))
