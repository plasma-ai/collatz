---
name: theory/g1_tower/L3732_complete_return_phase_reversal/_proof
desc: Exact colored circuits and a Chebyshev-to-Haar interval certificate prove negative full payments, despite an even first relation on source 7.
tags: []
sources: []
created: 2026-10-28T00:07:05Z
updated: 2026-10-28T00:20:35Z
---

# theory/g1_tower/L3732_complete_return_phase_reversal/_proof

Write T(x)=x/2 for even x and (3x+1)/2 for odd x. All graphs below
are prefixes of the stated single positive integer. Use L3731's complete
payment S, scaled payment S(lambda), heat contrast K and colored moments
Delta_k. Every integral is normalized Haar measure.

## The first charged relation at source 7

The five states are 7,11,17,26,13. The first three are the full odd
run; the last two are its even exit and next odd endpoint. A relation
z=(z_0,...,z_4) between equal-cardinality, equal-time, equal-spatial-sum
multisets satisfies three integer equations. Eliminating them gives
exactly

    z=(8q-3r,8r-14q,5q-7r,2r,q),  r,q integers.          (1)

Indeed the spatial equation after eliminating cardinality and time is
2z_2+7z_3-10z_4=0, which forces z_3 even and gives (1).
Its order is sum_i max(z_i,0). For fixed real q this convex
piecewise-linear function is at least 29|q|/4, with minimum at
r=7q/4; the assertion follows directly by splitting at the zeros of
the five displayed linear forms. At q=0 the order is 10|r|.
Order at most eight therefore forces q=1 or -1. For q=1, convexity
and the adjacent integer values r=1,2 give orders eight and nine;
all other integers give larger orders. Negating gives the other case.
Thus the only nonzero relations of order at most eight are

    z=+-(5,-6,-2,2,1).                                (2)

The two time multisets have respectively five zeros, two threes and
one four, or six ones and two twos. They both have total time ten,
spatial sum 100 and cardinality eight. Their coefficients in the
eighth power of the graph are 168 and 28. Their B counts are three
and zero. Combining these colors before squaring adds
2*168*28=9408. No smaller or additional degree-eight relation exists
by (1)--(2), so Delta_1 through Delta_7 vanish and Delta_8=9408.

This relation depends on the ordinary source. Throughout the parity
cylinder 1110, direct affine substitution gives

    6x_1+2x_2-(5x_0+2x_3+x_4)=(n-7)/16.

All n=7+32k, k>=0, have a depth-three run and one halving before the
next odd endpoint. Only n=7 closes this circuit. A shared parity word
or a changing finite realizer does not supply the same relation.

At source 10 the first six states are 10,5,8,4,2,1. Exact expansion
gives Delta_1=Delta_2=0 and Delta_3=72. The three charged unordered
relations are the time multisets

    (0,0,5) versus (1,2,2),   contribution 18;
    (0,4,4) versus (1,2,5),   contribution 36;
    (0,5,5) versus (2,4,4),   contribution 18.

The evidence independently forms colored convolution coefficients
through order eight and verifies these sums and (2).

## A finite grid certificate for the full Haar payment

For w in [1,B0], set q=(sqrt(B0)-1)/(sqrt(B0)+1). Under the
affine change w=(B0+1)/2+(B0-1)z/2, the degree-J Chebyshev
expansion of log w has uniform error at most

    e_J=2q^(J+1)/((J+1)(1-q)).                         (3)

To derive it, write w=c(1+2q cos theta+q^2), expand both logarithms
in powers of q, and use |T_j(z)|<=1 on [-1,1]. A degree-J
polynomial in 1+|F_M|^2 has time frequency at most J(M-1) and
spatial frequency at most J(max x-min x). Root grids whose orders
strictly exceed these frequencies integrate the polynomial exactly.
Its logarithmic grid/Haar error is thus at most 2e_J.

For the return payment use W_w=1+|F+wB|^2=D|1+wr|^2 and
B0=1+M^2. The phase mean of log W_w is log D. A phase grid of
P>J roots also integrates the Chebyshev polynomial exactly. Moreover,
the exact finite product gives

    average_(w^P=1)log W_w
      =log D+(2/P)log|1-(-r)^P|.

Its difference from log D is at most
2rho_m^P/[P(1-rho_m^P)], where m=min(N,M-N). Comparing the
three-dimensional grid with Haar measure, then comparing the ordinary
two-dimensional logarithmic grid, proves that the two-dimensional
grid mean of log D-log W_1 differs from S by at most

    4e_J+2rho_m^P/[P(1-rho_m^P)].                    (4)

Every evaluation, sum and error in the retained checker is an Arb
interval at precision 96 bits. The exact inputs are as follows.

| Source | Cuts | J | Time grid | Spatial grid | P | Bound from (4) |
| --- | --- | --- | --- | --- | --- | --- |
| 10 | 1,6 | 24 | 128 | 256 | 32 | less than 0.000282977 |
| 7 | 3,5 | 40 | 256 | 1024 | 64 | less than 4.997522e-8 |

These grids meet every strict frequency inequality above. The checker
proves the outward enclosures

    -0.023684 < S_(1,6) < -0.023117   at source 10,
    -2.853e-6 < S_(3,5) < -2.752e-6  at source 7.       (5)

It rejects nonfinite intervals or undecided inequalities. The stated
upper bounds -0.02 and -2e-6 follow with slack. The result uses
certified total Haar integrals, not signs of sampled integrands.

L3731's convergent small-coupling series now gives, at source 7,

    S(lambda)=1176lambda^8+O(lambda^9),
    K(t)=(7/30)t^8+O(t^9).

The first expression is positive near zero while (5) makes S(1)
negative. The heat contrast is positive near zero but must be negative
somewhere, since its integral with strictly positive weight exp(-t)/t
is S(1)<0. This proves both reversals without extending the logarithm
power series outside its disk of convergence.

## Source 9: zero payment and positive full return cost

At cuts 1,3 the states are 9,14,7. Divide both graphs by u^9;
then F=1 and B=z+w with z=s u^5 and w=s^2 u^(-2). The two
characters have determinant -12, hence their joint law is Haar on
the two-torus. B has rotation-invariant law, and D depends only on
y=|B|^2. The relative angular logarithmic mean is zero, so S=0.
Also

    D=(2+y+sqrt(4+y^2))/2>=2+y/2,
    Q>=integral log(1+y/4)>=(log 2) integral y/4=(log 2)/2.

Here 0<=y<=4, the middle inequality is the chord bound for the
concave logarithm, and integral y=2. Thus even the complete phase
series cannot make every return pay its own baseline.

At cuts 11,14 of this same source, the continuation includes all of
8,4,2,1. The checker applies (3) separately to both masses with
J=20, time grid 512 and spatial grid 1024. The enclosed grid means
are approximately 2.0584349696751947 and 2.2508714585469563;
their respective Haar errors are below 0.025333245 and 0.071475198.
The certified lower bound for M_14-M_11 exceeds 0.0956, proving
the stated weaker bound 0.08. Initial rows and terminals are retained.

These local failures do not contradict an eventual allowance depending
on the source, nor L3731's exact energy-14 control at source 10.
