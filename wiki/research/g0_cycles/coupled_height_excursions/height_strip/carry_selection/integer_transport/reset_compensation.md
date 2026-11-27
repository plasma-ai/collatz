---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/reset_compensation
desc: "Joint prime-to-six center equations retain ordinary cyclic reset constraints after product and fixed-weight local potentials fail."
tags: []
sources: []
created: 2026-10-27T09:28:50Z
updated: 2026-10-27T12:20:09Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/reset_compensation

***

Put p=3^12, q=2^17, s=3^10, r=2^16 and consider

```text
A(Y)=(pY+607537)/q, B(Y)=(sY+70025)/r,
eta=p-q=400369, kappa=r-s=6487,
W=(kappa*Y-70025)/288, Z=(eta*Y+607537)/288.
```

Then kappa*Z-eta*W=K=111031013, and the centered equations are

```text
A: Z'=pZ/q, W'=(pW+K)/q;
B: W'=sW/r, Z'=(sZ+K)/r.
```

The actual paired physical words are stated with
[[theory/g0_cycles/L2682_fixed_active_core_weights/_refutation|the ordinary reset witnesses]].
Each pair exchanges (8Y+1,Y) to (Y',8Y'+1). Affine integer endpoints
alone are not a substitute for all physical valuations.

For positive rational z define core(z)=z/(2^v_2(z)*3^v_3(z)). It is a
positive integer coprime to six when z is an ordinary positive integer.
Under A, core(Z) is invariant; under B, core(W) is invariant. Using both
small-prime clocks therefore removes the isolated dyadic-run drift.
Nevertheless core(W)core(Z) falls and then rises on the exact ordinary
BA path of L2682. Fixed weights on the active center cannot fix both switch
types: [[theory/g0_cycles/L2682_fixed_active_core_weights/_index|the refutation of L2682 gives incompatible switch ratios]].
These counterexamples defeat local descent, not a globally coupled cyclic
estimate with more context.

## The surviving ordinary cyclic equations

On a hypothetical ordinary mixed A/B cycle, let m_i be an A-run length and
n_i the following B-run length. At the A-run entrance write
Z=2^(17m_i)*z_i and W=3^(10n_(i-1))*w_(i-1); at the following B-run
entrance write Z=3^(12m_i)*z_i and W=2^(16n_i)*w_i. The run coefficients
give the exact equations

```text
kappa*2^(17m_i)*z_i-eta*3^(10n_(i-1))*w_(i-1)=K,
kappa*3^(12m_i)*z_i-eta*2^(16n_i)*w_i=K.
```

The z_i,w_i are positive integers coprime to six. To see the integrality
of centers on a closed ordinary cycle, either preceding return gives Y=2
modulo 9, while either literal input cylinder gives Y=-1 modulo 32.
For A the first five exponents on Y are one. For B the first four are one
and the fifth is two: writing Y=16z-1, that fifth step requires z even.
These congruences remove the denominator 288. At a switch, the coordinate
whose next run requires a dyadic division is even, so the other is odd by
the relation with odd K. The additive reset is a unit at three. Thus the
dyadic and triadic run valuations displayed above are exact, not optional
truncations. A pure A cycle has negative affine fixed point; a pure B
cycle has nonintegral fixed point 70025/6487.

These coupled integer equations are the live alternative. An estimate on
independent local resets forgets their shared z_i,w_i and is insufficient.
No contradiction from the full simultaneous equations is proved here.
Moreover a reduction from an arbitrary admitted changing-height source
to this A/B alphabet remains an additional gap.

## Rational closing controls

Let lambda=p/q, mu=s/r, a0=607537/eta and b0=70025/kappa. A fixed point
of the word A^k followed by B^ell, with lambda^k*mu^ell<1, is

```text
Y=(a0+b0)*(1-mu^ell)/(1-lambda^k*mu^ell)-a0.
```

For (k,ell)=(1,14),(1,16),(3,42), the evidence replays every positive
rational physical phase with its exact valuation and verifies the final
return. The pairs have unit difference at the small seed, but S=16Y+1
is nonordinary. The product of all core-product ratios is one and both
signs of change occur. Thus positivity and rational global closure cannot
be the missing integer cyclic estimate. These controls do not refute a
theorem using all ordinary phases and both conductors.

This is a different potential attempt from
[[theory/g0_cycles/L2908_exact_three_split_barrier/_index|L2908's all-splits certificate obstruction]].
The existing [[theory/g0_cycles/L2906_unequal_seed_regrouping_nonintegrality/_index|fixed-pair regrouping theorem]]
already supplies a restricted arithmetic consumer; re-proving a two-run
case would not establish arbitrary-source coverage.


The [joint return and character tests](joint_returns.md) retain an ordinary
local return of length 13 outside this alphabet and ordinary BA paths in
the exceptional simultaneous-center residue class. Thus local return
coverage and exclusion of that exceptional class are false. A closed
ordinary-source coverage theorem and a cyclic argument on the joint
centers remain open; the local examples are not closed-source refutations.
