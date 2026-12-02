# History rewrite — purging the acquired fulltext PDFs (2026-12-02)

Feature: make the repository's pack match its intent. F1.5 removed 33 publisher PDFs from the index without
touching history, which left 97 MB of blobs reachable from every commit and made a cold clone take eight minutes. This
record documents the rewrite that removed them from history, because a rewrite that nobody can audit is just data
loss with good manners.

## What was rewritten

`git filter-repo --invert-paths --path-glob 'v2/runs/*/fulltext/auto/*.pdf'` over all 16 commits and the tag.

| Metric | Before | After |
|---|---|---|
| `.git` size | 91 MB | 4.8 MB |
| Objects under `fulltext/auto` reachable from any ref | 34 | 0 |
| Commits | 16 | 16 |
| Cold clone | 204 MB / 8 min | 23 MB / 2.4 s |

## Recovery before the rewrite

A full bundle of the pre-rewrite history was written **outside the repository** before anything ran:

```
~/Documentos/github/_backups/litreview-ai-gcpds-pre-rewrite-20261202-0733.bundle   (90 MB, --all)
~/Documentos/github/_backups/commit-map-20261202-*.txt                              (old -> new map)
```

The bundle is deliberately local-only: pushing it as a backup branch would have kept the blobs on the server and
defeated the purpose of the rewrite.

## Consequences, stated rather than discovered later

- **Every commit SHA changed.** The table below is the mapping; the feature documents `f1-litreview-cli.md` and
  `f1.5-repo-hygiene.md` cite the *old* SHAs as evidence, which is why this record exists and they are not edited:
  rewriting the citations would hide that a rewrite happened.
- **The tag `v2.1.0` moved** from `e84a4b1` to `728268b`, and the GitHub Release was deleted and recreated against the
  new tag object so it does not point at a commit that no longer exists.
- **Pull requests #1–#3** still display their titles and discussion, but their head and merge commits are no longer
  reachable; the diffs GitHub renders for them come from its own stored copies. Nothing in them is needed to build or
  validate the current tree.
- **The 97 MB are gone from the server pack**, not merely from `HEAD`. GitHub garbage-collects unreachable objects on
  its own schedule; the 23 MB cold clone is the proof that no reachable path still carries them.

## Old to new commit map

| New | Old | Subject |
|---|---|---|
| `8e88ad1` | `234fa51` | Merge pull request #2 from codebycristian-dev/chore/repo-hygiene |
| `f895a3f` | `3b94266` | chore(repo): declare binary and line-ending policy |
| `a97ae97` | `3da4ba3` | docs(f1.5): correct T1 and record the untracking defect |
| `619358e` | `5d4a605` | build(pkg): package the enforcer as litreview with a console script |
| `929e9c4` | `8dc2391` | Merge pull request #1 from codebycristian-dev/feat/f1-litreview-cli |
| `aaa37bf` | `90660c6` | docs(f1.5): record the repository hygiene decisions |
| `23a6246` | `a743f32` | ci: gate the CLI, the corpus and an install smoke test |
| `dc531a8` | `a75a97a` | docs: add README describing the method, the v2 architecture and the version history |
| `573d91c` | `a89f77b` | Merge pull request #3 from codebycristian-dev/chore/untrack-fulltext-pdfs |
| `c8b5de0` | `bac2af0` | chore(repo): untrack the 33 acquired fulltext PDFs |
| `40a5635` | `d3a4b8a` | test(cli): lock the validate contract at exit 0/1/2 |
| `8e35983` | `e31cf44` | fix(repo): actually untrack the 33 acquired fulltext PDFs |
| `6d137d4` | `e3ae76e` | docs(f1): record the commit identities and the release evidence |
| `728268b` | `e84a4b1` | docs: document the install path and the packaged layout |
| `254fe94` | `ebfe05f` | docs(legal): license under Apache-2.0 and ship it in the wheel |
| `d03a2d8` | `fcefdcb` | docs: rename to litreview-ai-gcpds and credit the GCPDS origin |

Source of truth for the full map, including commits merged away: `.git/filter-repo/commit-map` at rewrite time,
copied to the backup directory above.
