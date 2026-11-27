---
name: theory/g0_cycles/nonlinear_supported_generation/L9131_free_isolated_one_supplier/_proof
desc: "Free closed transfer, exact substitution and minimum dip for L9131."
tags: []
sources: []
created: 2026-10-29T09:52:27Z
updated: 2026-10-29T09:52:27Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9131_free_isolated_one_supplier/_proof

***

Use the word conventions and free closed transfer proved in
[[theory/g0_cycles/nonlinear_supported_generation/L9130_free_minimum_run_supplier/_index|L9130]].
Set $H(x)=(11x-13)/18$. Direct calculation gives
$T_{12}H=HT_{21}$. For all longer two-runs, put

$$
M=T_{11}HT_2^{-2}=\frac{22x-13}{9}.
$$

Both $M$ and $T_2$ fix 1, so they commute. Also $T_3M=HT_1$.
For every $a\ge2$, with composition understood as composition of functions,

$$
T_{11\,2^{a-2}\,3}H
=T_3T_2^{a-2}MT_2^2
=HT_1T_2^a
=HT_{2^a1}.
$$

Both words have clocks $(a+1,2a+1)$. The single common map gives all cyclic
joins, and its coefficients belong to $\mathbb Z[1/6]$. L9130 therefore
gives an ordinary positive nontrivial target.

The source minimum $m$ occurs at the end of some two-run. Its next source
boundary is $T_1(m)$; the corresponding target boundary satisfies

$$
H(T_1(m))=\frac{11m-5}{12}
=m-\frac{m+5}{12}<m.
$$

The globally least-minimum conclusion follows by well-ordering, without
requiring the target to have isolated ones.

## Verification record and controls

Author-recorded, tier 0. The evidence checks the commuting affine maps,
the $a=1$ identity, the dip formula and supplemental lengths through 100.
The commutation argument, not that finite sample, proves every $a$.
For offset $d$ the dip is $(m+5d)/12$. On native $3x-1$ through 5 this
margin is zero, so the strict conclusion correctly fails. The cycle
through 17 has a letter 4 and is outside the binary language. Positive 1
has no isolated 1; multiplier-five cycles do not use these multiplier-three
identities. No independent whole-statement review is asserted.
