---
name: theory/models_computation/sparse_transport/L5172_return_code_seed/_proof
title: "Exact seeds and valuations for closed return codes"
desc: "The complete 2-adic seed and both prime conditions for an infinite closed return code, with the exact valuation at a change of center."
tags: []
sources: []
created: 2026-10-27T00:29:33Z
updated: 2026-10-27T00:29:33Z
---

# Exact seeds and valuations for closed return codes

This is the author proof of [[theory/models_computation/sparse_transport/L5172_return_code_seed/_index|L5172]]. [[theory/models_computation/sparse_transport/L5169_closed_pair_return/_index|L5169 supplies the exact guarded affine return and its literal words]].

## Valuations at a change of center

Set `C=16679`, `Z=Y+8`, and

    F_k(Y) = [3^k(Y+8)+295*2^k]/2^(k+11),
    d_k = 3^k-2^(k+11),
    y*_k = -(8*3^k+295*2^k)/d_k,
    z*_k = y*_k+8 = -C*2^k/d_k.

The denominator d_k is odd. For distinct k,l>=7,

    v2(z*_k)=k,
    v2(y*_k-y*_l)=min(k,l).

Also

    F_k(Y)-y*_k = 3^k (Y-y*_k)/2^(k+11).

Because y*_k is 2-adically integral, `F_k(Y)` is in Z_2 exactly when
`v2(Y-y*_k)>=k+11`. For an ordinary integer Y, F_k(Y) has denominator
a power of two, so this is ordinary integrality and the exact L5169 guard.
For a general 2-adic Y the conclusion is membership in Z_2, not membership in
Z. The two domains are distinct; the realization criterion below uses ordinary integers.

The two guard balls are disjoint by their center separation. If Y is guarded
for k and `l=v2(F_k(Y)+8)!=k`, then

    v2(Y-y*_k) = k+11+min(k,l).

For L consecutive k returns followed by a different center l, this becomes
`L(k+11)+min(k,l)`. Use `v2(0)=infinity` if a fixed point is included.

This explains the retained increases in active-center fuel. It does not prove
that every possible binary or source-dependent potential is impossible. The
refuted claim is monotonicity of the particular active fuel, not a universal
ban on potentials involving more of the code or the original integer.

The exact other-prime condition is

    v3(2^11 Z'-C)=k+v3(Z).

It equals k when Z is a 3-unit. That is true at entry for L5170's source
family, and after the first macro for every integer execution. The qualification
must not be omitted when stating the first-step assertion for arbitrary Z.

## Seed bridge

For an infinite code `k_i>=7`, put

    K_n=sum_(i=1)^n k_i,      M_n=K_n+11n.

Inverting the actual affine map gives

    Z_(i-1) = 2^k_i (2^11 Z_i-C)/3^k_i.

Consequently its unique 2-adic seed is

    Z_0 = -(C/2^11) sum_(n>=1) 2^M_n/3^K_n.                 (B)

Uniqueness follows from the expanding binary modulus 2^M_n. Conversely the
series gives Z_i in Z_2 at every stage. The leading term of its shifted tail
has valuation k_(i+1); all later terms have strictly larger valuation. Thus
`v2(Z_i)=k_(i+1)`. If Z_0 is an ordinary positive integer, it is at least
2^k_1, hence Y_0=Z_0-8>0. The forward rational formula has only powers of two
in its denominator, so every Z_i is an integer; positivity follows from the
positive affine formula for F_k. Every actual binary guard therefore holds.

The finite numerator formula is

    Z_n = [3^K_n Z_0+C P_n]/2^M_n,
    P_n = sum_(i=1)^n 3^(K_n-K_i) 2^(M_i-11).

No identification of a real infinite sum with its 2-adic value occurs.
When every k_i>=19 the real inverse multipliers are all below one, while
F_k grows; fixed periodic codes have negative real/rational fixed points as also follows from the fixed-period affine calculation. The aperiodic case needs arithmetic, not merely the
sign of the real sum.
