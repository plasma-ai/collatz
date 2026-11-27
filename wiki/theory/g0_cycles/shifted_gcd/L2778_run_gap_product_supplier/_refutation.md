---
name: theory/g0_cycles/shifted_gcd/L2778_run_gap_product_supplier/_refutation
title: "Refutation of every fixed run-gap product supplier"
desc: "Primitive positive rational controls carry geometric cancellation beyond all constant-run gaps."
tags: []
sources: []
created: 2026-10-28T03:26:10Z
updated: 2026-10-28T03:26:10Z
---

# Refutation of every fixed run-gap product supplier

***

## A geometric common factor in primitive words

Use F=B composed with A and H=A composed with B from L2779, where
A=R_13, B=R_14, P=3^27, Q=2^43 and D0=Q-P. For n>=1 put

    W_n=(13,14)^n(14,13)^n,
    S_n=(Q^n-P^n)/(Q-P).

Geometric composition gives the exact unreduced quantities

    D(W_n)=D0*S_n*(Q^n+P^n),
    N(W_n)=S_n*(P^n*N_F+Q^n*N_H).

In particular S_n divides the raw closing gcd. This gcd is not the
physical shifted gcd G. The latter is computed after reducing a common
denominator along the entire literal cycle.

## No fixed multiplier repairs the product supplier

Let C0 be any fixed nonzero integer. Put a=3^13/2^21 and b=3^14/2^22.
Choose a prime p outside the finite set dividing 6*C0 and the numerators
of a^2-1, b^2-1 and P/Q-1. All these are nonzero rational numbers.
Let n be the multiplicative order of P/Q modulo p. Then n>=2, Q-P is
nonzero modulo p, and p divides S_n. Hence p divides both D(W_n) and
N(W_n).

The maximal constant cyclic runs of W_n have lengths only one or two.
Their gaps are powers of two times a^j-1 or b^j-1, j=1 or 2. By the
choice of p none is divisible by p; neither is C0. Thus the proposed
divisibility fails for this C0. Since C0 was arbitrary, no fixed nonzero
constant repairs it, even for the alphabet {13,14} alone.

## Physical hypotheses for every witness

The pair interval and physical affine estimates in L2779 prove that the
literal positive rational cycle associated to W_n has minimum greater
than one. L2760 gives exact valuations and a common reduced odd
denominator q prime to six. The physical exponent word is X^n Y^n,
where X consists of the low-thirteen and high-fourteen paths and Y of
the low-fourteen and high-thirteen paths. Each has length 27 and exactly
one exponent-seven row. Their cyclic exponent-seven spacings are one 26,
one 28 and 2n-2 copies of 27. A proper period would repeat the unique
26 spacing, which is impossible. Thus the physical period is 54n.

Writing U_i=p_i/q, the exact exponent-three row gives
8p_(i+1)=3p_i+q. Therefore the gcd of all p_i divides q and is one,
because each fraction is reduced. The physical shifted gcd is
G=gcd_i(6p_i)=6. Since ordinary closure is excluded by L2779, q>1;
being prime to six it is at least five. Thus every control satisfies
G<=2q. The refutation concerns a raw common-factor supplier only.

## Explicit first test and separate termwise failure

For p=17, the slopes of A and B reduce to eleven and eight. Their pair
multiplier is three, of order sixteen. Taking n=16 makes seventeen
divide the raw gcd, whereas the four possible gap residues for
(t,j)=(13,1),(13,2),(14,1),(14,2) are 3,13,11,12, all nonzero.
`evidence/util/product_gap_control_checks.py` directly replays all 864
distinct physical phases, exact valuations, closure, reduced denominator
and minimum. The raw gcd has 648 bits, q has 729 bits and G=6.

An even smaller control defeats the attempted termwise extension of the
two-run cancellation identity. The word

    (13,13,13,14,13,14,14,14,14,14,14)

has gcd(D,N)=5 while its four run gaps have residues 1,0,4,0 modulo
five. `evidence/util/run_gap_control_checks.py` replays its primitive
300-phase positive literal cycle, with G=6 and

    q=14344656231893821894224718546806596954079574765836353143043429004281339.

The full run-boundary sum can cancel without termwise or product
divisibility. A stronger theorem using one shared ordinary cyclic
sequence remains outside this refutation. The checks and proofs are
author-recorded; no independent review is asserted.
