---
name: theory/g2_divergence/L4862_half_source_reset_depth_obstruction/_proof
title: Unbounded output depth after an originally paid unit reset — proof
desc: Complete argument, hypotheses and limitations of the claim.
tags: []
sources: []
created: 2026-10-27T14:20:00Z
updated: 2026-10-27T14:20:00Z
---

# Unbounded output depth after an originally paid unit reset — proof

***

For a word w of length m and weight s, write
T_w(z)=(3^s z+C(w))/2^m. The ordinary inputs with literal word w
form the residue -C(w)3^(-s) modulo 2^m. Put

    P=11111011000, C(P)=2219, s(P)=7,
    W_q=(110)^q, C_q=C(W_q),
    R=2219*2^(-11) modulo 3^7 = 991.

Since C_q is a ternary unit, so is C_q+3^(2q)R. Powers of two
generate every unit modulo 3^m: their order is 2 modulo three and
v3(2^(2*3^(m-1))-1)=m, proved inductively by expanding a cube.
Thus there are arbitrarily large L with

    2^L=C_q+3^(2q)R modulo 3^(2q+7).

Choose L>3q large enough for positivity, and set

    x=(2^L-C_q)/3^(2q),
    n=(2^11 x-2219)/3^7,
    h=(n-1)/2.

These are positive ordinary integers, with n odd. The branch formula
and inverse-branch integrality show that n has full literal tape

    P W_q 0^(L-3q) (10)^infinity.

In particular n converges. The exact full-prefix identity gives the
same original half-source h the word 1111001101 and endpoint x+1
at time ten. It is positive and below n; the reset difference is the
ordinary anchor one. This identity follows either by direct affine
composition or the original reset in L4859, with r=5 and c=1/9.

The periodic negative shadow -5 has word (110)^infinity, so the
actual x satisfies x=-5 modulo 2^(3q). Hence x+1=-4 modulo
2^(3q), which forces prefix 00 followed by at least 3q-3 ones.
Equivalently this follows by two halvings and the odd-run formula.
At original output time twelve,

    D_h(0) >= 3(3q-3)-24=9q-33.

This uses a negative value only to compute a binary cylinder; all
constructed originals are positive ordinary integers.

The first run of P has length five. Every later run in P W_q and
the terminal cycle has length at most two. Consequently the complete
future envelope is exactly D_n(0)=15; the zero tail cannot add a
larger score. Every homogeneous prefix multiplier of P is at least
one, with endpoint 2187/2048. Every partial multiplier of 110 is
at least one, with endpoint 9/8. All additive carries are nonnegative.
Thus every actual input value through time 11+3q stays at least n.

The full input D is fixed while the displayed lower bound for the
same h grows with q. It refutes the proposed uniform same-cut bound.
The originals vary with q and are convergent; they are not least bad
originals. An eventual source-dependent theorem, or a theorem using
the full minimality among common-future originals, remains open.
