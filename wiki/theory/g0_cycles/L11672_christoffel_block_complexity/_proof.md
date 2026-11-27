---
name: theory/g0_cycles/L11672_christoffel_block_complexity/_proof
desc: "An explicit logarithmic input forces one singleton multiplicity in every coprime two-block presentation of a long ordinary cycle."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g0_cycles/L11672_christoffel_block_complexity/_proof

***

## 1. Exact transfer and a sharper complexity constraint

For a positive exponent word W of length K, sum A, and prefix sums P_i, put

    C(W) = sum_(i=0)^(K-1) 3^(K-1-i) 2^P_i,
    D(W) = 2^A - 3^K.

For two blocks B_0,B_1 with counts (k_b,a_b), write C_b=C(B_b),
D_b=2^a_b-3^k_b and Delta=C_1 D_0-C_0 D_1. For an arbitrary arrangement,
the weighted block sums T_b satisfy

    D_0 T_0 + D_1 T_1 = D,
    C(W) = C_0 T_0 + C_1 T_1,
    D_0 C(W) = C_0 D + Delta T_1.

This is an integer identity, obtained by telescoping the first equation.
It supplies no target orbit or decrease on its own.

For coprime positive multiplicities n_0,n_1, the Christoffel arrangement is
sigma(j)=0 when j*n_1 mod (n_0+n_1) < n_0 and is 1 otherwise. The full-conductor transfer in [[theory/g0_cycles/L11671_christoffel_conductor_transfer/_index|L11671]] gives

    gcd(D,C(W)) | Delta.

Its proof is valid modulo the full D, including every prime power. In
particular, an ordinary word has D|Delta. The case Delta=0 cannot represent
an original primitive nontrivial source: both blocks then have the same
rational fixed point, so their literal periodic itineraries repeat a common
primitive word. This uses uniqueness of the positive-exponent itinerary on
rationals of odd denominator.

A carry-spread estimate bounds the commutator explicitly. Let
h=k_0+k_1 and b=a_0+a_1. Concatenation gives the exact commutator identity

    Delta = C(B_0 B_1) - C(B_1 B_0).

Among all positive words of counts (h,b), the smallest carry is
3^h-2^h (put all excess exponent in the last letter). The largest is

    3^(h-1) + 2^(b-h+1) (3^(h-1)-2^(h-1))

(put all excess in the first letter). This follows directly from
i <= P_i <= b-h+i for 1<=i<h. Their difference is

    2 (2^(b-h)-1) (3^(h-1)-2^(h-1))
      < (2/3) 2^(b-h) 3^h.

The bound is on the spread of carries, not on the largest carry by itself.
Removing all but one occurrence of each block removes A-b exponent units
and K-h letters; every removed letter has exponent at least one. Thus
b-h <= A-K. Ordinary admission, with Delta nonzero, implies

    D <= |Delta| < (2/3) 2^(A-K) 3^h.                         (1)

Equivalently,

    2^K (1-exp(-Lambda)) < (2/3) 3^h.                       (2)

For 0<Lambda<=1 use 1-exp(-Lambda)>=Lambda/2. For Lambda>1,
use 1-exp(-Lambda)>1/2>=A^(-13.3)/2. The stated logarithmic
input therefore gives in both cases

    2^K < (4/3) A^13.3 3^h,
    h > K log_3 2 - 13.3 log_3 A - log_3(4/3).             (3)

Consequently, for a least nontrivial ordinary source, **every coprime
two-block Christoffel presentation has one multiplicity equal to one**.
Indeed, if n_0,n_1>=2, then h<=K/2. Also A<2K. Equation (3), with
13.3<14, would give

    9*4^K < 16*(2K)^28*3^K.                                (4)

The reverse inequality holds exactly at K=1636. The ratio
(4/3)^K/(2K)^28 increases thereafter, since its successive ratio is
(4/3)*(K/(K+1))^28 >= (4/3)*(1-28/(K+1)) > 1. This contradicts (4).

The K here is the original primitive period. The result cannot be applied
to a repeated presentation by replacing that K with its displayed length.
It does not supply any two-block presentation with both multiplicities
at least two. A trivial split of an arbitrary word has n_0=n_1=1 and
escapes it. The lower bound on h/K tends to log_3 2. It is a restriction on
presentations, not a theorem that a useful presentation exists.

## Explicit inputs and verification

Every logarithmic exclusion on this page is conditional on
Lambda=A log 2-K log 3>=A^(-13.3) when Lambda>0, A>=K>=2.
This is the specialization (u_0,u_1,u_2)=(0,A,-K) of
[[../library/rhin_1987_pade_effective_measures/proposition|Rhin's published Proposition, display (7) on p. 160]].
Its statement was checked against the print; its proof is not reproduced
or independently verified here. The separate estimate with exponent
7.616 and an unspecified threshold is not used.

The [[research/g0_cycles/nonaffine_words/residue_lag_transport/supplier_limits|retained finite source floor]]
supplies minimum at least 330750 and original primitive odd period
K>=1636 for a nontrivial positive ordinary cycle. These are named
inputs, not consequences of a word census.

Ordinary admission uses the whole D|C. Changed forcing d supplies only
D|dC. Positive 3x-1 and negative unit cycles have the opposite conductor
sign; 5x+1 changes the multiplier, carries and logarithmic slope. None
of the exclusions transfers unchanged to those controls. This page
records an author argument, not an independent verification.
