---
name: theory/g0_cycles/L11677_binomial_source_phase_quotient/_proof
desc: "Every nonidentity binomial of a primitive raw prefix carry has an exact nonzero source-phase quotient retaining the full divisor."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# theory/g0_cycles/L11677_binomial_source_phase_quotient/_proof

***

Write P_0=0 and P_i=sum_{j<i} a_j. The cyclic carry identity

\[
2^{a_i}C(\operatorname{rot}_{i+1}w)
 =m C(\operatorname{rot}_i w)+D
\]

implies the native recurrence after division by g. Since D is prime to
2m, cyclic rotation preserves the gcd with D. Every native X_i is therefore
a positive odd integer, every valuation is exactly a_i, and the cycle closes.
If two distinct phases coincided, deterministic iteration would repeat all
following valuations and contradict primitivity. Thus all X_i are distinct.

The group has unique representatives (k,a) with 0<=k<K, obtained by
subtracting multiples of (K,A). This description is valid even when the
count pair has a nontrivial gcd. Evaluation as 2^a*m^(-k) modulo |D|
is well-defined and all cleared powers remain units.

For a nonzero group expression with representative terms b_r[(k_r,a_r)]
in the rotated window, its cleared numerator means exactly

\[
\widehat N=\sum_r b_r 2^{a_r-a_*}m^{k_*-k_r},
\qquad a_*=\min_r a_r,\quad k_*=\max_r k_r.
\]

The nonvanishing argument below proves that these extrema exist for N.

Rotate to the chosen clock origin. Put q_i=2^P_i/m^i, z=2^A/m^K,
x=2^s/m^ell and l=K-ell. The literal recurrence telescopes to

\[
q_iX_i=X_0+\frac d m\sum_{j<i}q_j.
\]

Folding the shifted terms with indices i>=l into clocks 0,...,K-1
multiplies their rational values by z^(-1). The rational evaluation of N
in that window is consequently

\[
\begin{aligned}
N_{\rm rat}
&=(x-1)\sum_iq_i+x(z^{-1}-1)\sum_{i\ge l}q_i\\
&=\frac{m(z-1)}d(2^bX_l-X_0).
\end{aligned}
\]

Here sum_i q_i=m(z-1)X_0/d, the tail equals m(zX_0-q_lX_l)/d,
and xq_l/z=2^b. These equalities hold also at ell=0, with X_K=X_0.

If b!=0, oddness prevents 2^bX_l=X_0. If b=0 and ell!=0,
distinctness of the phases prevents equality. If ell=0, nonidentity
means b=s!=0. Therefore N_rat is nonzero, proving formal nonvanishing
before any surviving-term extrema are taken.

All surviving clocks lie between 0 and K-1. Unshifted exponents are
nonnegative. The minimum possible shifted exponent after folding is
b=s-(A-P_l), so every exponent is at least min(0,b). Thus alpha and
beta in the statement are nonnegative.

Multiplication of N_rat by 2^(-min(0,b))*m^(K-1) gives gV. Actual
clearing instead multiplies by 2^(-a_*)*m^k_*, hence

\[
\widehat N=g\frac V{2^\alpha m^\beta}\ne0.
\]

The left side is an integer by its explicit finite sum of powers with
nonnegative exponents. Since gcd(g,2m)=1, its denominator divides V.
For an unrotated coordinate window beginning at c, first subtract c from
clocks and P_c from exponents; factoring out [(c,P_c)] gives exactly the
same normalized formula.

For m=3 define core6(n)=|n|/(2^v2(n)*3^v3(n)) for n!=0. Taking cores
in the displayed equality gives core6(Nhat)=g*core6(V). When d>0,
the unit-stripped numerator is below D exactly when core6(V)<d.
Moreover F evaluates to m^(1-K)C modulo D, so ordinary admission
D|C implies D|Nhat; there is no inversion of the binomial.

Primitivity cannot be dropped: w=(2,2) and (ell,s)=(1,2) give N=0.
The binomial hypothesis cannot be replaced by arbitrary Q: on w=(1,3),
Q=[(0,1)]-2 leaves four formal terms but evaluates to the integer zero.
