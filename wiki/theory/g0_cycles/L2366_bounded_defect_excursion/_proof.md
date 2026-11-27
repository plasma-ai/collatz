---
name: theory/g0_cycles/L2366_bounded_defect_excursion/_proof
desc: "Exact argument and scope for L2366."
tags: []
sources: []
created: 2026-10-27T20:45:00Z
updated: 2026-10-27T20:45:00Z
---

# theory/g0_cycles/L2366_bounded_defect_excursion/_proof

***

Put Y=-z and Z=Y+d. Initially 2d/3<Z_0=d-v<d; after the
first step Y is positive. Every Z is a positive even integer. At a macro
start write Z=2^r o, with r>=1 and o a positive odd integer. The next
r-1 letters are ones, sending Z to 2*3^(r-1)*o. The next letter is
delta+1>=2, where delta=v2(3^r o-d), and

    Z_next = [3^r o+(2^delta-1)d]/2^delta.

Indeed 3Y+d=3Z-2d, so its valuation is one exactly when 4 divides Z.
The positive numerator 3^r o-d follows already from Z_0>2d/3 and
r>=1; after the crossing it follows from Z>d.

Let lambda=log2(3). Since o is an ordinary integer at least one,

    3^r o <= Z^lambda,
    Z_next < Z^lambda/2+d.

The first bound would not follow for arbitrary 2-adic data. Since
d>=5 implies d^lambda>2d, induction gives Z_j<d^(lambda^j) after
j nonunit letters. For a nonunit event following n such letters, its
odd output magnitude satisfies

    s=(3^r o-d)/2^(ell-1) >= 1.

Thus 2^(ell-1)<d^(lambda^(n+1)); if 3s>=d, divide the same numerator
by s to obtain the stronger bound 2^(ell-1)<3*d^(lambda^(n+1)-1).
An event ell=1 satisfies both inequalities directly.

For d<2^H, the zero-defect terminal bound gives ell-1<lambda H<2H+1.
For an eligible event it gives ell-1<lambda+(lambda-1)H. The elementary
inequality 3^5<2^8 gives lambda<8/5, and for H>=4 the last expression
is strictly smaller than or equal to H. Hence ell>H is impossible.

For odd multiplier p>2 the natural shift is Z=(p-2)Y+d. With crossing
0<pv<d, the same argument gives, for lambda_p=log2(p),

    2^(ell-1) < d^(lambda_p^(n+1))/(p-2),
    2^(ell-1) < p*d^(lambda_p^(n+1)-1)/(p-2) if ps>=d.

These do not supply the multiplier-three height exclusions for p=5.
Negative forcing changes the crossing orientation; negative cycles do
not satisfy source positivity. The proof neither excludes their cycles
nor supplies the missing ordinary sum of a difference-only walk.
