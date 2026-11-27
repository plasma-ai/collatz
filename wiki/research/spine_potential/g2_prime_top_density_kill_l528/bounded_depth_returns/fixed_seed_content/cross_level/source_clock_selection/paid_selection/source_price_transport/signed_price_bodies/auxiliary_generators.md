---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/source_clock_selection/paid_selection/source_price_transport/signed_price_bodies/auxiliary_generators
title: Two generators for all later primitive odd targets
desc: |
  A complete feasible odd-scalar construction and its relation to the sharper earliest-bank image.
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Two generators for all later primitive odd targets

Fix a positive-depth anchor T with `z_T=2^e q`, q odd, and put
`b=3^e`, `K=v2(bq-1)`, `N=T+e+K`. Let
[[theory/g2_divergence/L10263_ordinary_first_return_price/_index|L10263 supply the literal root row R with output F_1(R)=lambda(1,2^N-z)]],
lambda odd, including its complete original prefix and actual row.
There is also a row S with both evaluations F_0(S)(z) and F_1(S)(z)
zero, while `F_1(S)=D(1,-z)` with D odd.

Using relative indices from T, choose

```
K=1:  s0=1+bq, s_(e+1)=-q, D=3a_T;
K>=2: s0=1-bq, s_e=-2bq^2, s_(e+1)=q(2bq-1),
      D=a_T(3-4bq).
```

All unlisted coefficients vanish. Direct substitution into the literal
E^e C^K prefixes proves both zero evaluations and the stated output.
In each case the source-root leading coefficient is odd. This output
is not eligible as a nonzero evaluation by itself.

For `f=(p,-2^nu d-zp)`, p odd, d positive odd, gcd(p,d)=1 and
nu>=N, set

```
sigma=lambda |D|,
r=-|D| d 2^(nu-N),
s=lambda sign(D)(p+d 2^(nu-N)),
c=rR+sS.
```

Then F_0(c)(z)=0 and `F_1(c)=sigma f`. The leading coefficient
of F_0 is odd, since it is congruent to the odd leading output
sigma p modulo2. The complete output gcd is sigma, because f is
primitive. The coefficient-row gcd is retained separately and divides
sigma. The actual last nonzero coefficient determines the full endpoint
cost; no unused final column is charged or omitted by convention.

This proves availability with one feasible odd scalar. It does not
prove a minimum scalar or price. In particular
[[theory/g2_divergence/L10268_earliest_odd_root_image/_index|the earliest three-column image lowers the precision floor to T+e and gives exact minimum scalars]],
while [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/source_clock_selection/paid_selection/source_price_transport/signed_price_bodies/finite_witnesses|the same two local directions exhibit how much an exact finite embedding can improve the feasible price]].
The evidence reconstructs both generator families and their whole outputs
on the declared domains. Neither construction forces cofinal gain from
DIV+H2; the representation algebra also has signed and native-map controls.
