---
name: state
desc: Current verification state for the frozen corridor-package docket.
tags: [verification, corridor]
sources: []
created: 2026-07-31T14:58:11Z
updated: 2026-07-31T14:58:11Z
---

# state

Lots 1 and 2 of the frozen `full_entropy_corridor` page have complete
contract sections in `REPORT.md`; both verdicts are `refuted-as-stated` on
artifact/claim surfaces.  Their mathematical construction, pd/H1, DIV*,
factor, height, cap, and conditional integer-exclusion fragments survived.

The decisive Lot-1 defects are false executable-documentation and proof-file
pointers.  Lot 2 additionally has a float-decided and under-toothed density
gate plus an overbroad factor-statistics consequence.  Independent exact
harnesses live under `harness/lot1/` and `harness/lot2/`.

Wind-down polish item: the harness READMEs and REPORT.md rerun commands
invoke `tmp/venv/bin/python`, which is git-excluded scratch; the scripts are
stdlib-only, so switch the documented commands to plain `python3` before the
report closes (keeps the legs runnable after merge-up).

Corpus-gate red pre-existing on the pinned freeze (parked, outside this
node's pen): `wiki update --path=math --check` reports 2 pending files and
`wiki lint --path=math` 3 issues (L528 `hecke_diagonal_path_rigidity`
`probe_output/` missing index); `tools reflint` reports one dangling
wikilink (L528 `escape_time_complexity_floor` `evidence/main.out`).
`git status` shows `math/` byte-identical to HEAD, so none of it is ours.

The open docket is Lots 3–5 in dependency order, followed by the two-page
cross-lot citation/strata check and the Lot-5 fidelity seam.  The frozen pin and
merge-base invariant remain
`009a3af42b189bd38eb6cf0a99a102c5c69b9313`; the inbox and subscription table
remain sealed.
