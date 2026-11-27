---
name: theory/g0_cycles/nonlinear_supported_generation/L9132_free_double_one_supplier/_proof
desc: "Free closed transfer, exact substitution and minimum dip for L9132."
tags: []
sources: []
created: 2026-10-29T09:52:27Z
updated: 2026-10-29T09:52:27Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9132_free_double_one_supplier/_proof

***

Use the word conventions and free closed transfer from
[[theory/g0_cycles/nonlinear_supported_generation/L9130_free_minimum_run_supplier/_index|L9130]].
Set $H(x)=(73x-161)/216$ and calculate

$$
M=T_{111}HT_2^{-3}=\frac{73x-46}{27},\qquad M(1)=1,
\qquad T_{14}M=HT_{11}.
$$

Since $T_2$ also fixes 1, it commutes with $M$. Thus for every $a\ge3$,

$$
T_{111\,2^{a-3}\,14}H
=T_{14}T_2^{a-3}MT_2^3
=HT_{11}T_2^a
=HT_{2^a11}.
$$

The source and target clocks both equal $(a+2,2a+2)$. The common map
closes all joins and is free, so L9130 supplies ordinary integrality,
positive odd phases, exact exponents and nontriviality.

At the minimum $m$ at the end of a source two-run, the next boundary is
$T_{11}(m)$. Its image is

$$
H(T_{11}(m))=\frac{73m-31}{96}
=m-\frac{23m+31}{96}<m.
$$

This proves the claimed smaller-minimum target and the globally least-minimum
exclusion. It is not a descent within the source language.

## Verification record and scope

Author-recorded, tier 0. Exact checks verify the two affine identities,
the common fixed point and margin; lengths through 100 are supplemental.
Commutation proves the unbounded statement. The native $3x-1$ controls
through 5 and 17, the multiplier-five controls and positive 1 are outside
this source language. A source containing short two-runs is not covered:
the research account gives explicit failed short-excursion extensions.
No independent whole-statement review is asserted.
