---
name: theory/models_computation/sparse_transport/L5174_thue_morse_return_codes/_proof
title: "Irrational seeds for Thue-Morse return codes"
desc: "Pair balance reduces bounded aperiodic return codes to a Thue-Morse product; an explicit finite Pad\u00e9 identity excludes rational seeds."
tags: []
sources: []
created: 2026-10-27T00:29:33Z
updated: 2026-10-27T00:29:33Z
---

# Irrational seeds for Thue-Morse return codes

This is the author proof of [[theory/models_computation/sparse_transport/L5174_thue_morse_return_codes/_index|L5174]]. [[theory/models_computation/sparse_transport/L5172_return_code_seed/_index|L5172 supplies the seed series and the positive-integer realization criterion]].

**Theorem TM.** For distinct integers a,b>=19, let
`k_i=a+(b-a)t_(i-1)`, where `t_n` is the parity of the number of ones in the
binary expansion of n. The L5172 macro seed is irrational in Q_2. The same is
true after a finite code prefix and for every shifted tail of this code.

Put `x=2/3`, `u=2^11 x^a`, `h=x^(b-a)`, and

    z=2^22 x^(a+b).

Pair balance `t_(2n)+t_(2n+1)=1` gives exactly

    K_(2n)=(a+b)n,
    K_(2n+1)=(a+b)n+a+(b-a)t_n.

Let `T(z)=sum_(n>=0)t_n z^n` and
`H=sum_(n>=0)2^(11n)x^K_n`, with K_0=0. Splitting even and odd n gives

    H=(1+u)/(1-z)+u(h-1)T(z),
    Z_0=-(C/2^11)(H-1).                                  (TM1)

Both sums converge 2-adically. The coefficient of T(z) is nonzero. Write

    P(z)=product_(j>=0)(1-z^(2^j))=sum_(n>=0)(-1)^t_n z^n.

Unique binary expansion proves the product identity coefficient by
coefficient, and `2T(z)=1/(1-z)-P(z)`. It suffices to prove P(z) irrational.
Here `z=A/B`, `A=2^(a+b+22)`, `B=3^(a+b)`, and `0<z<1`, because
`3^19>2^30`. Its binary valuation is e=a+b+22.

The needed short Padé identity is

    (1+X)P(X)-(1-2X^2)=2X^6+O(X^8),                      (TM2)

where every remainder coefficient is an even integer of absolute value at
most two. This follows either from the product or from
`P(X)=(1-X)P(X^2)`. In particular, at any nonzero 2-adically small X, the
remainder has exact valuation `1+6v2(X)`.

For D=2^j set `D_j(z)=product_(i<j)(1-z^(2^i))`. Iteration gives
`P(z)=D_j(z)P(z^D)`. If P(z)=p/q were rational, then

    E_j=(1+z^D)(p/q)-D_j(z)(1-2z^(2D))

has exact binary valuation `1+6eD`, because D_j(z) is a 2-adic unit.
The number

    I_j=q B^(3D-1) E_j

is a nonzero integer. The degree `3D-1` clears both finite expressions.
For the real finite evaluations, `0<D_j(z)<=1`, `1+z^D<=2`, and
`|1-2z^(2D)|<=1`. Thus

    2^(1+6eD) <= |I_j| <= (2|p|+|q|) B^(3D-1).

A factor `2^v2(q)` only strengthens the lower bound. This is impossible as
j grows because `2^(2e)>B`. It proves irrationality. The real infinite value
of P is never substituted for p/q: only finite products bound |I_j|.

(TM1) now proves the theorem. Finite macro prefixes have nonzero rational
affine slopes; a rational tail or a rational prefixed seed would give a
rational full seed, proving the tail/prefix statements.

For a=19,b=20 the evaluation point is `z=2^61/3^39`. Its centers are bounded,
so all fixed macro-cluster ratios tend to one. This lies outside the fixed-cluster lacunary exclusion. L781's no-finite-Mahler theorem does not apply: its growing
support-gap hypothesis fails here, and (TM2) is an explicit surviving relation.
This is an elementary specialization of standard Mahler/Padé practice, not a
claim of a new general transcendence theorem or a whole-C argument.
