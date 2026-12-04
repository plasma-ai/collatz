---
name: theory/g2_divergence/L4588_squared_argument_prefix_obstruction
title: "Squared-argument valuation and the complete prefix-square repair"
desc: "An omitted cross term fixes the naive lift at bounded precision; its exact source-preserving repair is the ordinary prefix square."
tags: []
sources: []
id: L4588
statement: |
  Let p>q=2^a, with p odd and a>=1 an integer. Put D=p-q.
  For an integer history q y_(i+1)=p y_i-Ds_i, s_i in {0,1}, set
  B_N=D sum_(i<N)s_i p^(N-1-i)q^i, L_N(Y)=p^N Y-B_N,
  B2_N=(p^2-q^2)sum_(i<N)s_i p^(2(N-1-i))q^(2i),
  R_N(Y)=p^(2N)Y^2-B2_N, and
  C_N(Y)=sum_(i<N)s_i(p^iY-B_i-q^i)p^(2(N-1-i))q^i.
  Then R_N(Y)-2pD C_N(Y)=L_N(Y)^2 as integer polynomials.
  If the digit prefix begins 0^j 1^ell 0 with ell>=1, then
  v2(R_N(y0))=2aj+a ell+1 for N>=j+ell+1 within that history.
  For p=243,q=128 and integers y0,z0 with y0=(115z0+172)/36, the polynomial
  36^2 R_N((115Z+172)/36) has odd content and its primitive
  evaluation at z0 has valuation 14j+7ell+5.
  For any nonzero integer linear form with coefficient content g,
  its square has content g^2. If H1,H2 are their primitive maximum
  coefficient heights, H1^2<=H2<=2H1^2. At nonzero evaluations,
  actual precision doubles and the squared primitive surplus lies
  between twice the linear surplus minus one and twice that surplus.
  These statements concern this lift and prefix powers, not every
  nonlinear auxiliary construction or exclusion of the binary class.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T17:42:27Z
updated: 2026-10-28T17:44:48Z
---

# Squared-argument valuation and the complete prefix-square repair

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4588_squared_argument_prefix_obstruction/_proof|_proof]]: An omitted cross term fixes the naive lift at bounded precision; its exact source-preserving repair is the ordinary prefix square.

***

**Standing.** Author-recorded proof, tier 0. No independent review or
Lean warrant is asserted. The [proof](_proof.md) has exactly the stated scope.

**Scope.** The proof uses the displayed binary recurrence and elementary
integer arithmetic. The original-source substitution is stated explicitly.
The extra digit-series value at (q/p)^2 is not known to be the square of
the original integer. Keeping it as an independent value leaves a relation
to prove; paying the displayed cross term gives precisely a prefix square.
No nonvanishing supplier for the whole target is inferred.

**How to verify.** Read the proof and run from the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/quantitative_banks/coherent_occupancy/actual_carriers/evidence/main.py
```

The exact finite checks and their limits are described in
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/quantitative_banks/coherent_occupancy/actual_carriers/_index|the evidence account]].
The universal statement is the written argument, not extrapolation from these tests.

## Roadmap

The displayed statement is proved at author standing; nothing in it is open. The selected-source supplier and auxiliary-polynomial nonvanishing remain open in [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/integer_defects/auxiliary_methods|the auxiliary-method account]].
