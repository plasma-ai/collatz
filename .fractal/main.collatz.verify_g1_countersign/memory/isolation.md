---
name: isolation
desc: PREPARE isolation checks, recorded from command output rather than recollection.
tags: []
sources: []
created: 2026-07-31T04:47:52Z
updated: 2026-07-31T04:47:52Z
---

# isolation

Isolation baseline:

- `git merge-base HEAD main.collatz` and `git rev-parse HEAD` both print
  `e6870cdc2986eeecde8f1314de3e7c2674313b85`.
- `git status --porcelain=v1` prints only this node's own untracked tree;
  `MERGE_HEAD` is absent, `git diff --check` is empty, and
  `git log --merges main.collatz..HEAD` is empty.
- The docket pin
  `e6870cdc2986eeecde8f1314de3e7c2674313b85` and steward freeze
  `751891a6a4575e086cbe9e7ea2bed24015b5cf2f` both resolve as commits.
- All subject and report reads use path-scoped `git archive` extraction.
- The subscription table is empty.

Commissioner message UUID `808A3970` resolves the stale seed literal: the
docket pin above governs, and `363fde...` is void where it conflicts.  It
was the sole inbox message opened; the seal's letter names KILL/STOP only,
so the read is disclosed in the report as a deviation with its mitigation
(commissioner-authored voiding of its own defective pin literal, resolution
already independently derived at PLAN before any read, no verdict-bearing
content) for the commissioner to grade.

The steward report's own isolation record names its freeze, no merges, an
unchanged merge-base, path-scoped pinned reads, empty subscriptions, and
unopened inbox UUID `7069B892`; the record is internally consistent.

Budget readback: total cap 120, iteration cap 60, reserve 12, step timeout
90 minutes.
