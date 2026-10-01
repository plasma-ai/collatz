---
name: theory/g0_cycles/L587_single_seam_shell_all_magnitudes/evidence/verify/repaired_dossier_harness/README
title: Subject 2 — L587 repaired-dossier regrade
desc: |
  Runbook for the subject-2 harness: run.sh extracts frozen commit
  5204a79c itself, reruns the complete author aggregate with all 14
  committed outputs byte-preserved, then runs surface_audit.py (two
  dossier surfaces remain contradictory), history_scope.py (the
  repair touched only the licensed surfaces), and
  direct_reproduction.py (a disjoint integer-only route over all
  466,572 configurations and 922 wrap rows). Every leg has a
  demonstrated failing input. Expected verdict: refuted-as-stated.
tags: []
sources: []
created: 2026-08-05T21:00:58Z
updated: 2026-09-05T00:54:50Z
---

# Subject 2 — L587 repaired-dossier regrade

***

Run from anywhere inside the repository:

```sh
bash collatz/theory/g0_cycles/L587_single_seam_shell_all_magnitudes/evidence/verify/repaired_dossier_harness/run.sh
```

The runner extracts commit
`5204a79cc259b282121763f233f2bc7486dde708` itself, reruns the complete author
aggregate, and checks that all 14 committed output files (especially
`mag2_census/output/_index.md`) are byte-preserved. It then runs:

- `surface_audit.py`: page-coupled checks of the earlier batch's repair surfaces. The
  output-index and Decimal-docstring repairs pass, but two current dossier
  surfaces remain contradictory: the claim calls the 922-row wrap scan
  “corroboration, not the warrant” while the keeper index calls it the “current
  warrant”; and the claim says the cover was checked through \(j=22\), while
  the named driver constructs only 14 convergents, checks imports through
  \(j=10\), and runs certificates at \(j=5,7,8\).
- `history_scope.py`: verifies from frozen Git history that the repair changed
  only the three licensed surfaces plus roadmap bookkeeping, never the
  exclusion proof or algorithms.
- `direct_reproduction.py`: a standard-library, integer-only reproduction using
  upper mechanical words, direct cyclic seam edits, and direct modular
  numerator differences. It uses neither the author’s standard-word recursion,
  Wronskian collapse, nor two-shift certificates. It checks all 466,572 claimed
  configurations at \(j=5,7,8\), all 922 wrap rows (including the 464 odd-wrap
  rows against the exact W0/W1 bound), and the \(j=3,4,6,\mu=2\) counts.

Every leg has a demonstrated failing input. The runner mutates page bytes to
remove each residual contradiction, regresses each of the two successful
repairs, injects a forbidden proof-file history change, and replaces
\(D_4=7153\) by \(1\) in the disjoint census. Each must print
`CONTROL_FLIP ... observed`.

The expected dossier verdict is **refuted-as-stated**. All three expressly
licensed earlier batch's code/body repairs landed, the author evidence is green and
index-preserving, and the mathematical exclusion survived; the verdict is on
the incomplete keeper-currentness claim and the still-unreproducible \(j=22\)
sentence.
