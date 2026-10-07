---
name: research/g2_divergence/cyc
desc: |
  The cyc family, the cycle face B_cyc of the bad-set split B = B_div
  union B_cyc: the repaired best-approximation pin (Theorem BA) and its
  exact firing map over the number m of cycle minima, the both-signs
  block duty and the corner reduction theorem at the m = 92 corner
  cell, and the one-bit window form, which conditionally cuts the
  corner's analytic slack to a single bit. It complements g0_cycles,
  which owns the cycle equation itself. Every recorded door is dormant
  or walled; open is the cycle question itself from m = 92, the least
  open minima count, on, since none of these results removes a wedge
  cell.
tags: []
sources: []
created: 2026-09-04T00:00:00Z
updated: 2026-10-07T21:32:31Z
---

# research/g2_divergence/cyc

[[research/g2_divergence/_index|..]]

[[research/g2_divergence/cyc/corner_both_signs_duty_l236/_index|corner_both_signs_duty_l236/]]: Probes of L236's hypotheses at the m = 92 corner cell
(K, A) = (q_43, p_43): whether the m >= 2 fence is genuinely
necessary and whether the l_b >= 0 composition domain is sound for
cycle words. Both are answered on the recorded door -- the m = 1
single all-upper block realizes the failure, and l_b >= 0 covers the
cycle-word case l_b >= 1 a fortiori -- so no question stays open; the
door records where a hostile reading of the fence would push.

[[research/g2_divergence/cyc/corner_reduction_theorem_l239/_index|corner_reduction_theorem_l239/]]: How L239's corner reduction generalizes beyond m = 92: the form-(c)
bit-80 fence is sharp at m = 107 (certified 107 < 2^80 Lambda < 108),
so a reading that runs form (c) at bit 80 for every m fails for
108 <= m <= 127, and any general-m family of these reductions must
carry the fence boundary and the ceil(log2 m) threshold jump at
powers of two in its statement. One recorded door, dormant; the
m = 92 instance sits well inside the fence.

[[research/g2_divergence/cyc/exact_firing_map_l237/_index|exact_firing_map_l237/]]: Questions around L237's firing map X_fire(m) for the all-upper
exclusion: whether the closed form and the direct mechanism can
disagree at any (X, m) (checked on both sides of all 50 tabulated
thresholds by two independent code paths; no hole found), and
whether replacing the printed band constant 1.4784 by Simons-de
Weger's per-m ceiling would lower every firing floor (weakly, for
m > 91; the structure lemma survives). Both dormant; the second
matters only if a consumer needs the lower floors.

[[research/g2_divergence/cyc/one_bit_window_form_l240/_index|one_bit_window_form_l240/]]: L240's single external-constant exposure: the window endpoint
X* = 17233559145553948757361 is consumed exactly and never
re-derived, so a source-side change to X* by even one digit would
require rerunning the Lambda * X* in (1, 2) certification (one named
constant in evidence/main.py). X* is pinned by a 23-digit agreement
between two independent computations, so no move is expected; the
door is dormant.

[[research/g2_divergence/cyc/theorem_ba_repaired_pin_l235/_index|theorem_ba_repaired_pin_l235/]]: Two questions around L235's all-upper-block exclusion: whether the
strong best-approximation step (Theorem BA) that repairs the
per-block chaining can be refuted or weakened to q <= q_n (the gap is
real, since the chaining applies the inequality at k_b anywhere in
[q_n, q_{n+1}); dormant), and whether the chaining extends to
sign-mixed block words (walled by prose judgment: blocks with
Lambda_1 ~ -Lambda_2 can share the approximation depth while each
k_b stays small, so no per-block bound follows from the sum).

***

The cyc family treats the cycle face of the bad-set split: the repaired
best-approximation pin and its firing map, which exclude only the all-upper word
class; the both-signs block duty and the corner reduction theorem at the m = 92
corner cell; and the one-bit window form, which, conditional on C2 + C7 + C8 +
Theorem 21', cuts the corner's analytic slack to a single bit. It complements
g0_cycles, which owns the cycle equation itself. Every door recorded here is
dormant or walled. What stays open is the cycle question itself from m = 92,
the least open minima count, on: the corner cell remains open as L239's
word-realization statement, and the firing map prices the all-upper word class
row by row without removing a wedge cell.
