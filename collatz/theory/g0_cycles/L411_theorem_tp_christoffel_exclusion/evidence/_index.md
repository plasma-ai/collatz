---
name: theory/g0_cycles/L411_theorem_tp_christoffel_exclusion/evidence
desc: |
  Machine evidence for L411: the TP gcd bound
  gcd(rho_c(u^m v^n), D) <= |D|/2 checked over the exhaustive
  small-slope Farey grid (p <= 13, q <= 8, m, n <= 3 quick; p <= 21,
  q <= 13, m, n <= 4 full), both signs, exact integers -- base-case
  coverage of an open statement, not a proof; verify/ holds the graded
  review at 4b32b39b7.
tags: []
sources: []
created: 2026-07-24T12:16:04Z
updated: 2026-09-18T22:10:39Z
---

# theory/g0_cycles/L411_theorem_tp_christoffel_exclusion/evidence

[[theory/g0_cycles/L411_theorem_tp_christoffel_exclusion/_index|..]]

[[theory/g0_cycles/L411_theorem_tp_christoffel_exclusion/evidence/main.py|main.py]]: ...

[[theory/g0_cycles/L411_theorem_tp_christoffel_exclusion/evidence/verify/_index|verify/]]: Independent verification records for L411: refutation_review_4b32b39b7/
holds the graded fresh-context refutation-charge whole-claim review at
subject revision 4b32b39b7 -- the reviewer's report (verdict
refuted-as-stated: the escape sentence false by the T_{-1} 17-cycle,
THEOREM TP without a proof; TP itself proof absent, not disproved) with
its runnable legs and run log, and the grade (PASS; no tier asserted)
with the grader's spot-check -- the record behind the card's open
status.

***

`main.py` (deterministic, exact integers, exit 0 = green;
seconds quick, under a minute full) regenerates the lower
Christoffel words, selects every same-sign Farey-adjacent pair
with |D(u) D(v)| >= 2, and checks the gcd bound on every
concatenation u^m v^n in range (4176 cases quick, 20480 full).

The grid is base-case coverage of the statement, which quantifies
over infinitely many pairs and all m, n >= 1: it is not a proof, and
no proof is recorded. Its 4176 quick cases are 856 distinct rotation
classes (1900 distinct words), the tested quantity being rotation-
and sign-invariant; the |du dv| < 2 branch never fires on the grid;
and the grid omits the trivial words 0 and 1 (slopes 0/1 and 1/0),
which the statement's formula admits. The legs of
[[theory/g0_cycles/L411_theorem_tp_christoffel_exclusion/evidence/verify/refutation_review_4b32b39b7/_index|the graded review under verify/]]
check the same bound by two routes disjoint from `main.py`'s rho
summation, far beyond the grid and with the trivial words included.
Extending `main.py` to the trivial words is owed on the card's
Roadmap.
