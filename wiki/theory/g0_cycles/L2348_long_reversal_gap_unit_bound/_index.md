---
name: theory/g0_cycles/L2348_long_reversal_gap_unit_bound
desc: "A long gap between reversals forces a strict small unit, including h at most two when g is at most 2^H minus one."
tags: []
sources: []
id: L2348
statement: |
  Let a positive rational forcing-one constant-height paired return of
  L2339 have H>=1, odd reversal count r, normalized sum beta=gamma^k,
  gamma primitive of length n and total b, and h>=1 high letters.
  Set c=2^H-1, X=2^b, g=g_D*g_M and v_i=K_i/Q as in L2339.
  If a reversal-to-reversal block contains at least n letters, then
  v_i<g/c at its initial cut. If it contains at least 2n letters,
  then v_i<1. Consequently, when g<=c and h<=2, some v_i<1.
  On the actual integral-W subdomain, J_i=q_D*v_i is integral and
  each such strict bound proves J_i<q_D. The radius bound consumes
  L328 through L2346 with its published-source qualification.
status: proved
tier: 0
depends_on: [L2339, L2346]
created: 2026-10-27T08:25:00Z
updated: 2026-10-27T08:28:23Z
---

# theory/g0_cycles/L2348_long_reversal_gap_unit_bound

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2348_long_reversal_gap_unit_bound/_proof|_proof]]: Same-source unit formula, full-period gap bounds and the two-high-letter consequence.

***

**Significance.** This proves a limited part of the difference-conditioned unit ceiling. It applies on a broader rational domain for the real bound; its integer $J_i$ interpretation requires actual complete difference cancellation.

**Dependency roles.** [[theory/g0_cycles/L2339_full_ordinary_kernel_conductor/_index|L2339 supplies the complete unit and conductor identities]]. [[theory/g0_cycles/L2346_outgoing_sum_repetition_bound/_index|L2346's closed-sum radius lemma supplies $cz<X$ even for a rational sum]], with its L328/Rhin qualification.

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is complete on this domain. It does not prove the unbounded SC supplier or exclude the generic primitive-sum residual.

**How to verify.** Run
`uv run --no-sync python -O wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/evidence/main.py`.
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/evidence/_index|The evidence contract]] specifies the same-source identity checks and changed-forcing controls.

## Roadmap

The subcase is proved at author standing. [[theory/g0_cycles/L2342_difference_conditioned_unit_ceiling/_index|SC remains open]] for densely spaced reversals with many high letters and actual complete difference cancellation.
