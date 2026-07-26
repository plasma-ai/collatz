---
name: g2_divergence/div/L338_two_sided_cylinder_calculus/evidence
desc: |
  Machine evidence for L338: the repaired M closed form, Theorem F
  exhaustively on small Terras orbits, the all-odd pinning, the
  L**/L* tables, the E_dyn strictness set, the in-run pin +
  uniqueness + sharpened law on exhaustive block censuses, Lemma
  R's forcing per block, and the corrected census distribution's
  internal arithmetic. Exact integers; exit 0 = green.
tags: []
sources: []
created: 2026-07-24T00:44:26Z
updated: 2026-07-24T04:56:17Z
---

# g2_divergence/div/L338_two_sided_cylinder_calculus/evidence

[[g2_divergence/div/L338_two_sided_cylinder_calculus/_index|..]]

[[g2_divergence/div/L338_two_sided_cylinder_calculus/evidence/main.py|main.py]]:
Exact-integer verifier (exit 0 = green, ~0.4 s --quick, ~3 s full): the
repaired M closed form against its recurrence (s <= 40), the kernel
constant 3^5 < 2^8, the all-odd pinning iff 2^n | x+1, Theorem F and its
threshold corollary exhaustively on small Terras orbits, the L**/L*
tables for j = 2..64, and the E_dyn strictness set on L = 2..400. Then
exhaustive block sweeps (j <= 12) check the in-run pin, same-word
congruence and uniqueness past L**, the sharpened law with its geometric
envelope, and Lemma R's dwell forcing per block, closing with the
corrected census distribution's internal arithmetic. No floats.

[[g2_divergence/div/L338_two_sided_cylinder_calculus/evidence/verify/_index|verify/]]:
Second-route check for L338 from the fresh-context adversarial round, five legs:
Theorem F on 144,936 slip-region instances (adversarial 2^a d - 1 forms + random
60-bit odds), Lemma R re-run at mechanism level (the proof's own arc
construction at j = 10..22), the Lemma T congruence on every non-trivial
same-word group, the L** grouping, and the j = 46 first-exceedance witness
independently confirmed. Exit 0 = all attacks survived.

***

Run `python3 main.py --quick` (or full) from this folder; both
modes cover every check.
