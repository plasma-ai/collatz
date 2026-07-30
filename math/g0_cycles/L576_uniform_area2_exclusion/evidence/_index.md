---
name: g0_cycles/L576_uniform_area2_exclusion/evidence
desc: |
  Machine evidence for L576, exact integer arithmetic: exhaustive
  two-defect census with per-configuration soundness at j = 5, 6
  (j = 6 through the D''-collapse), full staircase closure with the
  analytic cover tree at j = 7, 8, the one-step and two-step
  Wronskian identities exact per level, the Cond2/Cond2'' integer
  table at j = 4..13 with its expected-pattern verdict threaded
  into the driver, the branch-analysis closures at j = 14, 15, 16,
  the corrected four-application EIM tail boundary instance at
  q_14, and the definition-first exhaustive finite base scan at
  j = 3, 4, 5.
tags: []
sources: []
created: 2026-07-29T16:45:00Z
updated: 2026-07-30T09:47:37Z
---

# g0_cycles/L576_uniform_area2_exclusion/evidence

[[g0_cycles/L576_uniform_area2_exclusion/_index|..]]

[[g0_cycles/L576_uniform_area2_exclusion/evidence/main.py|main.py]]:
entry point; exit 0 = green. Runtime ~5 min, standard library only;
runs the four legs of util/ in order.

[[g0_cycles/L576_uniform_area2_exclusion/evidence/verify/_index|verify/]]: The keeper harness and graded report of the pool #2 independent
verification (refutation-failed: the repaired dossier survived a
four-leg disjoint attack -- finite ground truth, W2S surface, margin
splice, tail interlocks -- with three non-load-bearing findings
disclosed); every leg carries a planted flipping control.

***

Run `python3 main.py`; exit 0 = green (all four legs must pass).

- **Leg 1** (`util/uniform_check.py`): the per-level census — for
  every two-defect configuration the staircase certificate (Lemma N
  normalization, size predicate, witness residue mod 2/3/4) and, per
  level, the exact Wronskian identity checks (one-step against
  L372's (4), two-step against Lemma W2S); per-configuration
  soundness re-derives rho of the directly rebuilt perturbed word
  and confirms D|C <-> D|rho and 0 < |C'| < |D|. Exhaustive with
  full soundness at j = 5 (3280 configurations) and j = 6 (5512,
  D''-collapse); full closure with the analytic SZ/CV cover tree
  (uncovered = 0, mispredicted = 0) and sampled soundness at j = 7
  (186660) and j = 8 (883120).
- **Leg 2** (`cond_check`): Cond2/Cond2'' as exact integer power
  inequalities (3^m >= q_{j+1}^3) at 4 <= j <= 13 from exactly
  extracted convergents of log2 3, with its expected-pattern verdict
  (False at j = 4, 5 — the finite-scan levels — True at 6..13)
  threaded into the driver verdict.
- **Leg 3** (`util/tail_closure.py`): the closure of every level
  j >= 14 — branch analysis at j = 14, 15, 16 over the unknown
  partial quotients (consuming q_13 = 190537, q_14 = 10590737
  exact, the certified bound log3 q_14 <= 14.724, and L328 iterated
  once, twice, three times), and the four-application EIM tail's
  boundary instance at q_14 with its monotonicity margin — every
  comparison an exact integer comparison.
- **Leg 4** (`util/uniform_check.finite_scan`): the direct
  definition-first exhaustive scan of the theorem's finite base at
  j = 3, 4, 5 (40/264/3280 configurations; rotation coverage by
  Lemma C1(B) transport): rebuild the perturbed letters, compute
  rho raw, test D | rho. Expected and checked: exactly the four
  recorded hits at j = 3, none letter-valid; zero hits at j = 4, 5.
