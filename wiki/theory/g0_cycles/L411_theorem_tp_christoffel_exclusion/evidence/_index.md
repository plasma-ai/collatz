---
name: theory/g0_cycles/L411_theorem_tp_christoffel_exclusion/evidence
desc: |
  Machine evidence for L411: the TP gcd bound gcd(rho_c(u^m v^n), D)
  <= |D|/2 checked over the exhaustive small-slope Farey grid (p <=
  21, q <= 13, m, n <= 4 by default; p <= 13, q <= 8, m, n <= 3 with
  --quick), both signs, exact integers -- finite support for a
  statement whose proof is reviewed, not the proof; verify/ holds the
  tier-1 review and grade of 2026-10-21 and the earlier review of
  2026-09-18.
tags: []
sources: []
created: 2026-07-24T12:16:04Z
updated: 2026-10-22T05:32:47Z
---

# theory/g0_cycles/L411_theorem_tp_christoffel_exclusion/evidence

[[theory/g0_cycles/L411_theorem_tp_christoffel_exclusion/_index|..]]

[[theory/g0_cycles/L411_theorem_tp_christoffel_exclusion/evidence/main.py|main.py]]: ...

[[theory/g0_cycles/L411_theorem_tp_christoffel_exclusion/evidence/verify/_index|verify/]]: Independent verification records for L411: fixed_proof_review/ holds
the whole-statement refutation-charge review of 2026-10-21 of the
current statement and its supplied proof (refutation-failed) and its
PASS grade, the tier-1 acceptance; refutation_review/ holds the
earlier review of 2026-09-18 of an earlier text (refuted-as-stated;
grade PASS, no tier asserted).

***

`main.py` (deterministic, exact integers, exit 0 = green; under a
minute for the default full grid, seconds with `--quick`)
regenerates the lower Christoffel words, selects every same-sign
Farey-adjacent pair with |D(u) D(v)| >= 2, and checks the gcd bound
on every concatenation u^m v^n in range (20480 cases by default,
4176 with `--quick`, which it reports as reduced coverage).

The grid is finite support for the statement, which quantifies over
infinitely many pairs and all m, n >= 1: it is not the proof. The
proof of record is the one the review of 2026-10-21 examined, on
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/positive_block_cones/_index|the
positive_block_cones route]]; that review ran this program over the
full grid. Its 4176 quick cases are 856 distinct rotation classes
(1900 distinct words), the tested quantity being rotation- and
sign-invariant; the |du dv| < 2 branch never fires on the grid; and
the grid omits the trivial words 0 and 1 (slopes 0/1 and 1/0), which
the statement's formula admits. The reviewer's independent finite
leg, retained with the exact subject under
`assets/verification_2026_10_21/`, and the legs of
[[theory/g0_cycles/L411_theorem_tp_christoffel_exclusion/evidence/verify/refutation_review/_index|the
earlier review under verify/]] check the same bound by routes
disjoint from `main.py`'s rho summation, beyond the grid and with
the trivial words included. Extending `main.py` to the trivial words
is owed on the card's Roadmap.
