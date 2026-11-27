---
name: theory/models_computation/burst_compression/L9959_bounded_run_macro_sourceful_prices/_proof
title: "Proof: Complete sourceful prices for two bounded-run grammars"
desc: "The exact argument, its arithmetic costs and its stated scope."
tags: []
sources: []
created: 2026-10-28T20:00:00Z
updated: 2026-10-28T20:00:00Z
---

# Proof: Complete sourceful prices for two bounded-run grammars

***

## Exact maps and the relation to bounded depth

For T(x)=x/2 at even x and (3x+1)/2 at odd x, literal composition gives

\[
 8T^3(x)=9x+5\ \hbox{or}\ 9x+7,
 \qquad 2048T^{11}(x)=2187x+2363\ \hbox{or}\ 2187x+2491.
\]

For zeta=x+1 these are the recurrences in the statement. Positive
boundary states increase by more than P/Q>1. Any intervening state
is at least its preceding boundary divided by Q, so the full orbit
would diverge. GE3 concatenations have odd runs of length at most
three, including block boundaries. GE11 has odd runs of length at
most four and a run of four in every block.

For a positive ternary odd state, v2(x+1) is the number of consecutive
odd steps remaining: each such step sends x+1 to 3(x+1)/2 until the
next state is even. At an even state the depth is zero. Thus these
grammars have bounded depth. In any infinite bounded-depth sequence,
choose the largest depth occurring infinitely often and discard the
finitely many larger depths. Every later occurrence is present-dominated:
for u>0, 3d(t+u)-2u<3d(t). This directly shows why both exclusions
are necessary for L528; it does not realize an infinite word by an
ordinary integer.

## The complete affine pair

The following argument applies to positive deposits e_i=e0+Delta s_i,
P>Q=2^h, odd P, D0=P-Q, and C=D0+2e_max. For an integral polynomial
gamma of degree T satisfying sum_i gamma_i s_(i+r)=t for 0<=r<L,
put H_gamma=sum_i |gamma_i|(P/Q)^i, kappa=e0 sum_i gamma_i+Delta t,
E_0=0 and E_(i+1)=P E_i+e_i Q^i. Define

\[
 A=D_0\sum_i\gamma_iP^iQ^{T-i},\qquad
 B=D_0\sum_i\gamma_iE_iQ^{T-i}+\kappa Q^T.
\]

The full prefix identity Q^i zeta_i=P^i zeta+E_i shows that
A zeta+B=Q^T S_0, where S_r=D0 sum_i gamma_i zeta_(i+r)+kappa.
If X_r=sum_i gamma_i s_(i+r)-t, direct subtraction gives

\[
 Q S_{r+1}=P S_r+D_0\Delta X_r.
\]

The first L defects vanish. Since gcd(P,Q)=1 and all states are
integral, Q^L divides S_0. Also kappa=sum_i gamma_i e_i at r=0,
and D0|E_i|<=e_max(P^i-Q^i). These give

\[
 |A|+|B|\le C Q^T H_\gamma,\qquad
 v_2(A\zeta+B)\ge h(T+L).
\]

If A!=0, the full gcd g is positive and the primitive pair is nonzero.
Its finite guaranteed precision M=h(T+L)-v2(g) obeys

\[
 M-\log_2(|A/g|+|B/g|)\ge hL-\log_2 H_\gamma-\log_2 C.
\]

The improvement from content is log2(g)-v2(g)>=0. Its dyadic
part is explicitly charged. These inequalities hold even when the
affine evaluation itself vanishes.

## Source-factor descent with its threshold

Let N0=2m+1. The m-1 rows s_(i+r)-s_i, 1<=r<m, on N0
coordinates have entries in {-1,0,1}. Each row takes at most
N0^2+1 values on {0,...,N0}^N0. Since
(N0+1)^N0>(N0^2+1)^(m-1), two vectors have the same row values.
Their difference gives a nonzero integral gamma of degree at most
2m, |gamma_i|<=N0, and

\[
 H_\gamma< (2m+1)\frac{P}{D_0}(P/Q)^{2m}.
\]

If gamma(P/Q)=0, the primitive factor QY-P divides gamma in Z[Y].
For its quotient beta the coefficient formula is

\[
 \beta_j=-P^{-1}\sum_{i\le j}\gamma_i(Q/P)^{j-i},
 \qquad\|\beta\|_1\le\|\gamma\|_1/D_0.
\]

Writing u_r=sum beta_i s_(i+r), the original relation gives
Q u_(r+1)-P u_r=t. Differences obey Qd_(r+1)=P d_r, so
Q^(L-1) divides d_0. If H_gamma<(D0/2)Q^(L-1), then
|d_0|<=2||beta||_1<Q^(L-1), forcing all these differences to vanish.
The quotient has one more constant window and one less degree.

After j divisions, repeated cumulative sums in the coefficient formula
give the weighted bound binom(2m,j)P^(-j)H_gamma. This is at most

\[
 Q^j C_m H_\gamma,\qquad C_m=(1+1/(PQ))^{2m},
\]

because binom(2m,j)(PQ)^(-j) is one term of that binomial expansion.
It suffices that C_m H_gamma<(D0/2)Q^(m-1). The displayed initial
height bound makes this follow from the exact inequality

\[
 2(2m+1)PQ(PQ+1)^{2m}<D_0^2Q^{5m}.
\]

For GE3 it holds at m=4; for GE11 it holds at m=3. In both cases
7Q^5>9(PQ+1)^2, and (2m+3)/(2m+1)<=9/7 for m>=3, so it
persists thereafter. Degree descent must end with A!=0. After j
divisions T<=2m-j,L=m+j; all accessed macro indices are less than
3m, so no initial prefix is silently removed.

The primitive surplus is strictly greater than

\[
 \bigl(5\log_2Q-2\log_2(PQ+1)\bigr)m
 -\log_2(2m+1)-\log_2(CP/D_0).
\]

## Prices, controls and the open nonvanishing step

| Grammar | P | Q | Deposits | C | Exact alpha |
| --- | --- | --- | --- | --- | --- |
| GE3 | 9 | 8 | 4,6 | 13 | 15-2log2(73) |
| GE11 | 2187 | 2048 | 2224,2352 | 4843 | 55-2log2(4478977) |

For GE3 the constant term is log2(117); for GE11 it is
log2(4843*2187/139). The alpha values are approximately 2.6203508822
and 10.8105243456. The original supports comprise 9m and 33m
shortcut steps, respectively.

For literal quinary blocks use zeta=3x+1. The exact maps and deposits are

| Grammar | P | Q | Literal constants c | Deposits | C |
| --- | --- | --- | --- | --- | --- |
| GE3 | 25 | 8 | 7,9 | 4,10 | 37 |
| GE11 | 78125 | 2048 | 26623,26751 | 3792,4176 | 84429 |

Here alpha is negative for GE3 and positive for GE11, as the exact
comparison Q^5 versus (PQ+1)^2 verifies. Thus a positive support
budget is not the ternary/quinary distinction for GE11. Any claimed
nonvanishing supplier must provide that arithmetic distinction.

The remaining input for each ternary grammar is a selection at
unbounded orders of these paid forms with a zeta+b nonzero at the
same hypothetical fixed positive source. A!=0 alone does not imply
this; the form may be the source's zero line. Finite positive sources
reconstructed for parity prefixes only test the formulas and cannot
replace the fixed infinite source. No actual-H2 extraction, Z-number
bridge, or identification of real and two-adic infinite sums is used.
