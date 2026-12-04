---
name: theory/models_computation/unit_return_trace/L8145_phase_height_separation/_proof
title: "Phase separation and dyadic spread — proof"
desc: "Exact argument, hypotheses, and limitations."
created: "2026-10-28T02:56:41Z"
updated: 2026-10-28T02:56:41Z
---

# Phase separation and dyadic spread — proof

***

Put T(x_i)=(3x_i+1)/2^a_i=x_(i+1), with cyclic indices. Two phases
following the same length-l word satisfy, by subtracting the affine maps,

    2^E (x_(i+l)-x_(j+l)) = 3^l (x_i-x_j).

The endpoint difference is even. Since 3 is odd, 2^(E+1) divides the
initial integer difference. The latter is nonzero because primitive cycle
phases are distinct. Hence the endpoint difference is a nonzero multiple
of 2*3^l, and M-h>=2*3^l. This also proves the backward-factor version.
If the first subsequent exponents differ, their endpoint difference has
exact 2-adic valuation min(a,a'), by subtracting 3x+1=2^a times an odd
integer. Rational phase differences do not have the same real spacing.

At l=l*, equality of two factors would contradict M-h<2*3^l*. Each
factor has walk

    W_t = log_2(x_(i+t)/x_i) - sum_(j<t) log_2(1+1/(3x_(i+j))).

The first term has range at most Delta, while the second is monotone with
range at most delta. Thus each factor is counted by N(l*,Delta+delta).
This is a combinatorial count, not the trace of a constructed unit map.

For the spread assertion, take z_j=3^j/2^floor(js), 0<=j<=n, and let
R_n be the largest ratio between consecutive sorted z_j, including the
wraparound ratio 2*z_first/z_last. Their logarithms are fixed points on
the unit circle. Every set of real lifts has range at least
1-log_2(R_n): a shorter range would leave a larger empty circular gap.
The walk W_t is such a lift. Its range is at most
log_2(M/h)+n*log_2(1+1/(3h)), even on a positive rational cycle. Therefore

    M/h >= 2/(R_n*(1+1/(3h))^n).

Exact rational sorting at n=52 gives R_52=3^12/2^19, and integer
exponentiation verifies

    (2^20/3^12)*(3075/3076)^52 > 97/50.

The evidence reconstructs the 53 mantissas and this strict comparison.
The bound is a ratio, not a logarithmic width. It does not exceed two
uniformly and does not exclude wide cycles. Production-five controls use
log_2(5) and their own drift; minus-sign controls use the corresponding
negative drift bound. A threshold ten edge is outside the dyadic hypothesis.
