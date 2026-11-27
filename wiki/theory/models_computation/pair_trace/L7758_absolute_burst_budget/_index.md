---
name: theory/models_computation/pair_trace/L7758_absolute_burst_budget
desc: "The absolute-value run-burst factorial envelope fails on the ordinary source 63728127 at horizon 327."
tags: []
sources: []
id: L7758
statement: |
  For shortcut Collatz on a positive integer m, put x_u=T^u(m), let o_u
  count odd inputs before u, and put
  k_u=v_2(x_u+1), r_u=1_{x_u even}(k_{u+1}-1), c=log(3)/2,
  d=log(2)-c, and sigma=min{u>=1:3^o_u<2^u}, or infinity.
  The proposed absolute-burst envelope is, for every 1<=H<=sigma,
  H*c*k_0-d*H*(H-1)/2+c*sum_{u=0}^{H-2}(H-1-u)*abs(r_u)
    -c*sum_{u=0}^{H-1}k_u <= H*log(m+1)+log(H!).
status: refuted
tier: 0
depends_on: []
created: 2026-10-27T11:25:00Z
updated: 2026-10-27T11:35:28Z
---

# theory/models_computation/pair_trace/L7758_absolute_burst_budget

[[theory/models_computation/pair_trace/_index|..]]

***

At $m=63728127,H=327$, the stopping time is 376 and the left side is
$40413\log3-53301\log2$. The exact integer inequality

$$
3^{80826}>2^{106602}63728128^{654}(327!)^2
$$

refutes the statement. Keeping the signs instead gives
$35287\log3-53301\log2$, which satisfies even the stronger AREA bound.
The [[research/spine_potential/fixed_source_phase_discrepancy/valuation_corrector|exact mod-four payment]]
subtracts $5126\log3$ at this witness. This is a refutation of the displayed
absolute envelope, not of the signed FACT input, arbitrary source constants,
or every possible norm estimate.

## Verification

Author-recorded refutation, tier 0. The
[[research/spine_potential/fixed_source_phase_discrepancy/evidence/_index|exact evidence]]
reconstructs the ordinary orbit, its stopping time, both sides, and the
weighted mod-four count. All verdicts use integers.

## Roadmap

The displayed envelope is refuted. The
[[theory/models_computation/pair_trace/L7757_factorial_area_budget/_index|signed factorial budget]]
remains open.
