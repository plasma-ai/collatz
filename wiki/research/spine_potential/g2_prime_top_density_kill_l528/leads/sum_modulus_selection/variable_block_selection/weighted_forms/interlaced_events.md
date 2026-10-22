---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/interlaced_events
title: Interlaced events and the common-product dimension limit
desc: |
  Two interlaced quadratic event streams have an explicit simultaneous
  weighted exclusion. Repeating the same common product at four or
  more streams loses its quadratic valuation-height margin; this
  does not obstruct other simultaneous constructions.
tags: []
sources: []
created: 2026-10-20T22:02:05Z
updated: 2026-10-20T22:02:05Z
---

# Interlaced events and the common-product dimension limit

***

The complete two-stream construction is proved at author tier 0 in
[[theory/g2_divergence/L776_interlaced_weighted_exclusion/_index|L776]].
Its event positions are

```text
A_k=h+m binom(k,2)+pk,
B_k=h+b+m binom(k,2)+(p+delta)k,
```

with integer parameters `m>=2`, `p>=m`, `h>=0`,
`1<=delta<m`, and `1<=b<p`.
The exclusive event counts are `2k` and `2k+1`. Dropping the
other stream's events replaces `t^2` by `t` in the series
arguments and is already false on a finite sorted union.

The common product in L776 kills the same coefficient window
for both series. Its denominator `3^(4n)729^D_n`, with
`D_n=3mn^2+(2p+delta)n`, is exact for its top coefficient.
The first component's remainder has strictly smaller valuation
than every term of the other component and every later term.
This proves nonvanishing of the sum, which would not follow
from irrationality of the summands separately.

For `m=p=2`, `delta=b=1`, `h=0`, `n=1`, the exact witness is

```text
Q_1(Z)=1-t^2 x^6(1+x)Z+t^4 x^11 Z^2,
D_1=11,       Lambda_1=3^4*729^11,       V_1=161.
```

The event union begins `0,1,2,4,6,9,12,16`. This class is
aperiodic, genuinely varies symbol compositions, and has finite
equal-factor collision excess. L776 proves those placement
statements without using an SM jump or collision assumption.

## Why this product cannot simply be repeated indefinitely

Consider `D` components with common `q=x^m` and arguments
`u_i=t^D x^(p+i)`, `0<=i<D`, where `m>=D`, `p>=m`.
Use the same construction with `Dn` roots and the common
window `Dn+1,...,(D+1)n`. The top denominator coefficient is

```text
(-1)^(Dn) (product_i u_i)^n q^[D(D+1)n^2/2].          (1)
```

Its reduced denominator alone has logarithm

```text
(m/2)D(D+1)log_2(729)n^2+O(n).                       (2)
```

The exact product coefficient identity, at the first unannihilated
degree `(D+1)n+1`, gives valuation in the lowest-offset component

```text
(9m/2)(D^2+D+1)n^2+O(n).                             (3)
```

To check these exponents directly, sum the root exponents:
`D sum_(s=Dn+1..(D+1)n)s`, and subtract
`Dn(Dn+1)/2` for (1). For (3), the negative-power factors give

```text
9m[binom(ell,2)-Dn*ell
       +D((2D+1)n^2+n)/2]
 +(D+9p)ell+9n sum_(i=0..D-1)i,
```

with `ell=(D+1)n+1`. The resulting quadratic margin is

```text
(m/2)[9-(log_2(729)-9)D(D+1)]n^2.                   (4)
```

It is positive at `D=3` and negative at `D=4`, hence negative
for every `D>=4`. Exact comparisons `3^72<2^117` and
`3^120>2^189` establish the two signs. This is a failure of the
coefficient-height consumer for this fixed denominator polynomial. Its constant coefficient is one, so any
rational scalar making it integral must be an integer. The reduced
denominator of (1) divides that integer; its absolute value is
therefore a lower bound on the constant coefficient after clearing.
Dividing common content cannot avoid this constraint while retaining
the same rational polynomial up to scale. An extra power of two
in the scalar increases height and remainder valuation equally.
Thus merely changing its scalar normalization does not repair the
negative quadratic margin. Different denominator polynomials or a
sharper bound on the evaluated integer require separate analysis;
(2) is not a lower bound on every possible integral order pair.

The attempted route to uniformity was to increase the number of
components while retaining this same product and clearing estimate.
That route loses its sufficient margin at four components. It
does not prove that four-stream values are rational or that all
simultaneous approaches fail. The appropriate continuation is
the source-uniform selection problem in the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/_index|weighted-form
sketch]], or a different denominator construction with a proved
integral height gain. Further finite-stream subclasses do not establish
the arbitrary-source implication.

## Source comparison

The held
[[../library/vaananen_wallisser_1991_jnt/theorem_1|Väänänen–Wallisser
Theorem 1]] is consistent with the two-point conclusion. Its
parameter is `gamma=1-9/log_2(729)<1/10`, while at `D=2`
the published threshold is `(5-sqrt(17))/4>1/5`.
Both rational arguments are nonzero, and their ratio
`x^delta` is not an integer power of `q=x^m` because
`0<delta<m`. This is a comparison with the printed statement;
its later proof and quantitative constants are not consumed.
The elementary construction supplies the actual integral height
and valuation estimates used here. No literature novelty is claimed.
