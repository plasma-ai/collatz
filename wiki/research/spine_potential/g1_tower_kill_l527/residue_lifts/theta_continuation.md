---
name: research/spine_potential/g1_tower_kill_l527/residue_lifts/theta_continuation
title: "The strict Thue\u2013Morse theta continuation"
desc: "Exact two-variable identities for a strict aperiodic ramp, their finite-closure obstructions, and the unresolved 2-adic value statement."
tags: []
sources: []
created: 2026-10-26T11:02:09Z
updated: 2026-10-26T11:02:09Z
---

# The strict Thue–Morse theta continuation

***

Let tau(j) be binary digit parity, d_0=2,
d_(j+1)=d_j+1+tau(j), and g_j=1. This is an explicit formal H1 word;
it is not known here to have a positive integer realizer. Write
S_j=sum_(i<j)d_i. Pairing tau(2i)+tau(2i+1)=1 gives

    S_(4n)=12n^2+5n,
    S_(4n+1)=12n^2+11n+2,
    S_(4n+2)=12n^2+17n+5+tau(n),
    S_(4n+3)=12n^2+23n+10+tau(n).

Define Theta(X,Y)=sum X^(n^2)Y^n and
Psi(X,Y)=sum (-1)^tau(n)X^(n^2)Y^n. Splitting even and odd indices gives

    Theta(X,Y)=Theta(X^4,Y^2)+XY Theta(X^4,X^4Y^2),
    Psi(X,Y)=Psi(X^4,Y^2)-XY Psi(X^4,X^4Y^2).

Put Q_e=Theta(x^12,16x^e), R_e=Psi(x^12,16x^e), and
K(x)=sum_(j>=0)2^j x^S_j. The four phases give exactly

    K=Q_5+2x^2 Q_11
       +2x^5[(1+x)Q_17+(1-x)R_17]
       +4x^10[(1+x)Q_23+(1-x)R_23].

At x=2/3 these series converge in both R and Q_2, separately. The original
bank in Q_2 is rho=(1-K(2/3))/8: for g=1,
T_j=S_(j+1)+j-2, so each bank-series term is
-2^(j-2)(2/3)^S_(j+1). Finite truncations retain the corresponding last
term exactly. The open arithmetic assertion is

    K(2/3) != 1-8M in Q_2 for every positive integer M.

Irrationality would suffice, but it is not proved. Positivity of the real
sum cannot be transferred to the Q_2 value. Even a family exclusion would
not cover arbitrary H1, which supplies no automatic grammar.

## Scalar and shifted functional interfaces

The support argument of
[[theory/g1_tower/L781_tower_mahler_linear_obstruction/_index|L781 obstructs ordinary scalar Mahler equations]]
for these tower series. In the needed generalization, increasing exponents
U_j have tending gaps and U_(j+R)/U_j tends to 1 along a cofinal sequence
for each fixed R; the integer coefficient valuations increase by at least
one per index. Then H(x)=sum w_j x^U_j satisfies no nontrivial finite
linear relation sum_a P_a(x)H(x^(b^a))=Q(x), b>=2.

To see this, clear denominators and take one coefficient of the largest
nonzero dilation J. At degree b^J U_j plus its polynomial shift it is the
only contribution of dilation J for large j. Any lower dilation requires
an index h with U_h>=2U_j-O(1), hence h>j+R for arbitrary fixed R along
the cofinal sequence. Choose R above all coefficient valuation differences.
The chosen term then has uniquely least 2-adic valuation and cannot cancel.
For reset series w_j=(2^g_j-1)2^sum_(i<j)g_i and U_j=S_(j+1), these
hypotheses hold for the strict TM and irregular test words. This is a
functional obstruction, not irrationality at a rational argument.

The two-variable repair uses two exponent matrices
A_0=((4,0),(0,2)) and A_1=((4,0),(4,2)). Their products have lower-left
entries 8 and 16. It is not already a finite single-substitution system.
The finite-vector format in Definition 3.1 of the final main paper on
[[../library/adamczewski_faverjon_2020_multivariate_mahler/_index|multivariate Mahler theory]]
is a comparison of hypotheses only; no complex or p-adic value theorem
from that source is consumed.

[[theory/g1_tower/residue_lifts/L3234_shifted_theta_independence/_index|L3234 proves that the natural shifted-state repair needs unbounded rational-linear rank]].
At binary level h it needs 2^h shifts in distinct classes modulo 2Z.
[[theory/g1_tower/residue_lifts/L3233_finite_alphabet_qshift_periodicity/_index|L3233 rules out a finite linear q-shift equation for the signed component]],
even with X fixed at (2/3)^12: such an equation would force the finite
alphabet of signs to be eventually periodic. The unsigned component
passes that test. No nonlinear functional representation is ruled out.

## Operator product and bilateral first tests

Define (Uf)(Y)=XY f(X^2Y). Then U^n 1=X^(n^2)Y^n, so

    product_(h<H)(1-U^(2^h))1
      =sum_(n<2^H)(-1)^tau(n)X^(n^2)Y^n.

This is an exact operator product. It is not the numerical product
product_h(1-X^(4^h)Y^(2^h)). At H=2 the correct cubic term is X^9Y^3,
whereas the numerical product gives X^5Y^3. Acting on a nonconstant tail
requires the very shifted values whose finite closure is missing.

The unsigned bilateral completion requires Y and Y^(-1), since it is
Theta(X,Y)+Theta(X,Y^(-1))-1. The available phases are
Y_e=16x^e, e in {5,11,17,23}, X=x^12, x=2/3.
Pairing inverse phases even after integer q-shifts would require
256 x^(e+f)=x^(24k). The 3-adic valuation forces e+f=24k; the 2-adic
valuation then differs by 8. Thus none of the sixteen phase pairs closes
this simplest nonlinear-theta input. A different identity with extra values
is not excluded, but no elimination of those values is available.

## Binary hierarchy and arithmetic height

For L=2^h the full split is

    Psi(X,Y)=sum_(j<L)(-1)^tau(j) X^(j^2)Y^j
                Psi(X^(L^2),X^(2Lj)Y^L).

Replacing all new functions by their constant term is exactly the original
L-term truncation. This does not create a better rational approximation.
In the original reset coordinates,

    d_n=(3/2)n+O(1), S_n=(3/4)n^2+O(n),
    T_n=S_n+d_n+n-2,
    N_n=3^S_n M+E_n,  2^T_n divides N_n.

The coefficient pair is primitive since E_n=2^T_(n-1) modulo 3.
The real sum E_n/3^S_n=sum_(j<n)2^T_j/3^S_(j+1) converges by quadratic
decay. For positive fixed M, therefore,

    log2(N_n)=(log2 3)S_n+O_M(1),
    T_n-log2(N_n)=-(log2 3-1)S_n+O_M(n) -> -infinity.

Raw prefix divisibility falls below the elementary height threshold, with
no coefficient gcd to remove and no cancellation in the positive N_n.
The first tests use exact integer comparisons at n=4,8,16,32,64,128,256;
the negative sign is already present at n=8. No numerical trend proves
the asymptotic statement, which follows from the displayed formulas.

**Exact gap and reopening.** The isolated Q_2 value exclusion remains open.
A new nonlinear identity or arithmetic construction could lie outside the
proved linear obstructions, but it must eliminate the added shifted values
and achieve sufficient order relative to primitive height. The tested
operator product, finite closures, bilateral phase pairing, and constant-term
truncation do not do this. The complete-chain L527 gap remains separate.
