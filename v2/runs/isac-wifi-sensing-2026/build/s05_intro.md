## 5. Paper table

One row per included study — one per DELTA record, 346 rows — with the DELTA fields, the appraisal vector and
the access status (§5.1.1-15, R-7-07). Column semantics:

- **D, E, L, T, Key finding (A), Limitations** are the DELTA record's own values, unedited apart from
  formatting. `Not reported`, `Not accessed` and `Not applicable` are used with their §5.1 meaning, so a value
  that the access status did not let the model read reads `Not accessed`, never a guess.
- **E–T–A appraisal** carries three labels and, for each, the first sentence of the DELTA record's
  source-grounded rationale; the full rationale and its evidence locator stay in the DELTA record under
  `delta/`. Labels are `Adequate`, `Limited`, `Inadequate`, `Not reported`, `Not accessed` or `Not applicable`
  and describe methodological adequacy for each paper's own claim type — never risk of bias, never a score,
  never a reason to exclude (R-5.1.1-03, R-5.1.1-08, R-5.1.1-09). `T` reads `Not accessed` for all 346 records
  because no full text was read; that is an access fact, not a finding about the field.
- **Publication type** is the bibliographic type of the record. **Peer-review status** is a separate field
  (I4, R-7-66) derived from that type: journal and proceedings articles are recorded as refereed at their
  venue, preprints as not refereed at the accessed version. A refereed venue does not upgrade the extraction
  above abstract level.
- **Access** is the I5 access status of the record: `ABSTRACT_ONLY` (332 records) or `METADATA_ONLY` (14).
- **Identifier** is the DOI or arXiv id of the record, and it is the locator for every extracted value in that
  row. `Not retrieved` appears where no identifier was recovered.

