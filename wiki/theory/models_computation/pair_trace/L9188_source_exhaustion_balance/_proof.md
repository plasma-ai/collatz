---
name: theory/models_computation/pair_trace/L9188_source_exhaustion_balance/_proof
desc: "Complete argument and scope for L9188."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/models_computation/pair_trace/L9188_source_exhaustion_balance/_proof

***

Use the notation of the statement and put a_i=v2(3x_i+1). Positive carry gives

    L_k(y)=y*product_(i<k)(1+1/(3x_i))>=y.

The complete guard for a word with sum A is one odd residue modulo
2^(A+1). Its positive sources are y_w+2^(A+1)j, j>=0, with unique
1<=y_w<2^(A+1). The final oddness bit is essential. Along this class
the affine carry is fixed and L_k(y_w+2^(A+1)j)=L_k(y_w)+2^(A+1)j.
Exhaustion means that y is this least source. It persists as the full
modulus increases, and every y is exhausted by floor(log2 y).

A nonexhausted source exceeds 2^(k+1), since A_k>=k. Hence

    H_k-P_k <= sum_(odd y>2^(k+1))y^(-p)
            <= 2^(-(p-1)(k+1))/(2(p-1)).

For the second inequality, integrate the convex function t^(-p) over
each interval [y-1,y+1]. These intervals partition [2^(k+1),infinity).
At p=2 the bound is 2^(-k-2), with no factor k.

Let Loss_k be the trace decrease from sources already exhausted at k;
Entry_k is the mass at k+1 of the newly exhausted sources. Then

    P_(k+1)=P_k-Loss_k+Entry_k,
    theta_k^P=Loss_k/P_k.

Each source enters at most once, and an entry after K was nonexhausted
at K. Its entry weight is at most its original y^(-p). Summing these
distinct prices proves the stated bound on all future entries together.
In particular P_k and H_k have the same limit.

For the full trace the exact loss fraction is the trace-weighted mean of

    1-(1+1/(3x_k))^(-p).

For 0<u<=1/3 the mean value theorem bounds this between
p*(3/4)^(p+1)*u and p*u. Both theta sequences lie between zero and
1-(3/4)^p<1. The product H_k/H_0=product_(i<k)(1-theta_i) tends to zero
exactly when sum theta_i diverges. For P, if sum theta_i^P is finite,
the positive product and P_(k+1)>=(1-theta_k^P)P_k give a positive lower
limit. If that sum diverges, iterate the exact balance. Each fixed initial
or entry contribution vanishes; the tail of all entries is arbitrarily
small by its summability. Thus P_k tends to zero.

[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 bounds the reciprocal sum of distinct prefixes]],
so a divergent fixed source has finite positive L(y). A bounded orbit is
eventually periodic; positive carry makes L_k tend to infinity on it.
Dominated convergence with y^(-p) therefore gives

    lim H_k=sum_(odd divergent y)L(y)^(-p).

This is the same original-source boundary mechanism as
[[theory/models_computation/pair_trace/L7552_normalized_source_trace/_index|L7552, whose squared trace retains the full source prices]].
Even initial sources first halve to an odd source, so absence of odd
divergence is precisely L529. The equivalences inherit these premises'
recorded scope, without a tier promotion.

## What finite-source approximation does not say

For any M, the omitted original-source mass is uniformly bounded by
sum_(odd y>M)y^(-p). This permits freezing finitely many labels to any
absolute accuracy. It does not imply that an aggregate proof must first
prove a separate per-label estimate. For example the array
h_k(y)=y^(-p)/(k+1) has the same summable domination and finite-source
approximation, and its aggregate decay has a direct formula. This is a
logical counterexample to the proposed inference, not a Collatz model.

## Controls and integrality

The modulus, final oddness guard and least positive representative refer
to one fixed positive integer. A general 2-adic source need not ever be
its least positive representative. The minus map lacks L_k>=y. The five
map has positive carry but no finite-divergent-completion conclusion is
imported from L6000. The affine ray 2x+1 has L_k=y+1-2^(-k) and positive
surviving mass; strict loss does not prove vanishing. No cycle is excluded
by the unproved killing criterion alone.
