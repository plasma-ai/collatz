---
name: research/spine_potential/schema_v1_reduction_l26/doors/threshold_slack
desc: |
  Refutation approach to L26: find slack at the obligation
  threshold boundary -- a class member below N_c satisfying the
  obligation, or one at/above N_c violating it. Walled by the
  two-directional (C4) equivalence.
tags: []
sources: []
status: walled
created: 2026-07-23T12:20:00Z
updated: 2026-10-07T21:11:42Z
---

# research/spine_potential/schema_v1_reduction_l26/doors/threshold_slack

[[research/spine_potential/schema_v1_reduction_l26/doors/_index|..]]

***

**The approach.** The reduction leans on the thresholds N_c being exact:
the proof needs the obligation Syr^{L_c}(n) * g_end <= q * n * g_start to
hold at *every* class member at or above N_c (a single exception above the
base cases breaks the descent at that point), and a checker computing N_c
from the affine data must not overstate coverage. A refutation would find
slack at the boundary in either direction -- a violating class member at or
above N_c, or (as a soundness probe of the threshold derivation) a
satisfying member strictly below the exact rational bound. Degenerate
inputs are part of the same approach: margins at the open boundary q = 1,
zero-length windows (self-defeating: start and end residues coincide, so
the coefficient is q * g * 2^0 - 3^0 * g = (q - 1) * g < 0, never
positive -- and the certificate's data demand L_c >= 1 anyway), and
incomplete partitions slipped past (C1).

The wall is the equivalence recorded in (C4): by (B2)
and cross-multiplication, the obligation at n is *equivalent* to
n * K_c >= rho_c * g_end(c), a linear inequality in n with positive
leading coefficient -- so it holds at exactly the class members at or
above the rational bound rho_c * g_end / K_c, with no slack in either
direction. There is nothing to search: the boundary is an identity, not an
estimate. The equivalence is a two-line cross-multiplication on the proof
page, so the judgment is prose, not a separate walling theorem.

**Machine leg.** `evidence/main.py` (threshold-exactness leg) checks both
directions on a deterministic grid of class/gauge/margin combinations --
obligation holds at sampled members at and above N_c, fails at every
member below the exact bound -- and the mutation leg (each threshold
lowered to the class member just below it) must and does produce
violations. The checker leg rejects the degenerate inputs q = 1 and
q = 3/2, a non-positive gauge and an incomplete partition; an
undetermined window is refused by the checker's window-length test, but
no leg probes that refusal.
