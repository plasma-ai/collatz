---
name: theory/g0_cycles/L8594_growing_fixed_point_projection
desc: "Growing local-word fixed points admit one surviving-state probability bound."
tags: []
sources: []
id: "L8594"
statement: "Fix C0>0. On the mixed source law, with probability 1-o(1), there are no f and nonempty nonclosing word [a,b] of length r<=J/1000, where J=h_f and h_a,h_b<=C0*(J+1), for which N(x_f-phi)<1; here phi=B/(2^F-3^r) is the fixed point of that actual local word. Hence an original form equal to a nonzero dyadic scalar times x_f-phi is paid once per surviving state and local word, independently of remote presentations. The all-height bound is summable; it does not classify all possible projections."
status: "proved"
tier: 0
depends_on: ["L8581", "L8589", "L8591"]
created: "2026-10-28T07:09:56Z"
updated: 2026-10-28T07:11:11Z
---

# theory/g0_cycles/L8594_growing_fixed_point_projection

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8594_growing_fixed_point_projection/_proof|_proof]]: Growing local-word fixed points admit one surviving-state probability bound.

***

Fix C0>0. On the mixed source law, with probability 1-o(1), there are no f and nonempty nonclosing word [a,b] of length r<=J/1000, where J=h_f and h_a,h_b<=C0*(J+1), for which N(x_f-phi)<1; here phi=B/(2^F-3^r) is the fixed point of that actual local word. Hence an original form equal to a nonzero dyadic scalar times x_f-phi is paid once per surviving state and local word, independently of remote presentations. The all-height bound is summable; it does not classify all possible projections.

[[theory/g0_cycles/L8594_growing_fixed_point_projection/_proof|The full argument]] retains every constant and exception.
Standing: author-recorded, tier 0. No independent verification or integer-cycle
exclusion is asserted.

## Roadmap

[[theory/g0_cycles/L8581_mixed_one_drop_sources/_index|L8581 supplies the literal source law and deterministic height geometry]]; [[theory/g0_cycles/L8589_bounded_cluster_norm_projection/_index|L8589 supplies the exact common-fixed-point projection]]; [[theory/g0_cycles/L8591_single_gap_decoding/_index|L8591 supplies the fixed-recipe affine decoder and type average]].

[[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/single_gap/_index|The supplier sketch]] states the unproved coverage and close-gap
inputs. [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/single_gap/evidence/_index|The exact replay]] checks finite algebra and
witnesses, not probability limits or uniform onsets.
