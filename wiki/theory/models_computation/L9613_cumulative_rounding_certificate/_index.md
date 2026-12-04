---
name: theory/models_computation/L9613_cumulative_rounding_certificate
title: "L9613: finite cumulative rounding and exact joint divisor-height constraints"
desc: "finite cumulative rounding and exact joint divisor-height constraints."
tags: []
sources: []
id: L9613
statement: "For an ordinary positive shortcut 3x+d source cycle with odd d>0, gap vector a of length k and sum p, maximum M and D=2^p-3^k>0, fix a cyclic gap rotation. Let s_i,v_i be its two cumulative position vectors. For theta in [0,1], choose t_i from floor/ceil of (1-theta)s_i+theta*v_i, with 0=t_0<...<t_k=p. This entire family is represented by one midpoint in each interval cut by integer crossings of the cumulative positions, together with the source endpoints; interior breakpoint choices occur in neighboring cells. There are at most 2+sum_(i=1)^(k-1)|v_i-s_i| breakpoints. In one cell write t_i=f_i+xi_i, where xi_i is binary at nonintegral coordinates and zero otherwise. Then S=S_base+sum_i 3^(k-1-i)2^f_i xi_i. The target is an ordinary integer cycle exactly when D divides dS. With u_i=2^f_i(1+xi_i) and L_i=2^p sum_(j<i)3^(i-1-j)u_j+sum_(j>=i)3^(k+i-1-j)u_j, all its shortcut phases are positive and below M exactly when 3dL_i<(2M-d)Du_i for every i. These are joint binary congruence, ordering and linear height constraints; no accepted choice is asserted to exist. For a nonterminal unit source, p<2k, so any accepted unchanged-signature output is nonterminal."
status: proved
tier: 0
depends_on: [L9606]
created: 2026-10-29T04:57:34Z
updated: 2026-10-29T05:03:26Z
---

# L9613: finite cumulative rounding and exact joint divisor-height constraints

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9613_cumulative_rounding_certificate/_proof|_proof]]: finite cumulative rounding and exact joint divisor-height constraints.

***

**Standing.** Author-recorded, tier 0. No independent verification or solution of L526 is asserted.

The [argument](_proof.md) states the complete scope and qualifications.

**Dependency roles.** [[theory/models_computation/L9606_signed_splice_normal_form/_index|L9606 supplies native denominator persistence and the exact terminal word test]].

[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_rounding/_index|Source cumulative rounding]] places this result in the source-dependent selection argument, whose ordinary unit forcing step remains open.

## Verification

Read the argument and run the [[research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_rounding/evidence/_index|exact local evidence]] from the repository root:

    uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_rounding/evidence/main.py

## Roadmap

The stated conditional or bounded result is closed at author standing. Its application does not discharge the full unit-source selector.
