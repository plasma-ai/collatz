---
name: theory/spine_potential/L691_keyhole_ladder_optimum/evidence
desc: |
  Dispatcher running the Question-3 certificates of the rigidity lead: the
  sharp optimum on L* at exhaustive moduli, the closed-form fiber prediction
  for the anchor-free ladder, and the impossibility census.
tags: []
sources: []
created: 2026-07-31T16:55:23Z
updated: 2026-09-05T00:54:50Z
---

# theory/spine_potential/L691_keyhole_ladder_optimum/evidence

[[theory/spine_potential/L691_keyhole_ladder_optimum/_index|..]]

[[theory/spine_potential/L691_keyhole_ladder_optimum/evidence/main.py|main.py]]: ...

***

`main.py` is a stdlib-only dispatcher: it resolves the repository root by
walking up to `collatz/lemmas.md` and runs, in place with real exit codes, the
rigidity lead's `question3_sharp.py` and `question3_impossibility.py`. The
claim's machine checks live with the lead; this row cites and executes
them, never duplicates them.
