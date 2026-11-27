---
name: theory/models_computation/sparse_transport/L5167_logarithmic_cost_transport/_proof
title: "Proof: logarithmic-cost original-record transport"
desc: "Record telescoping, a finite log-square source moment and the full-vector occupation comparison."
tags: []
sources: []
created: 2026-10-26T21:30:00Z
updated: 2026-10-26T21:30:00Z
---

# Proof: logarithmic-cost original-record transport

***

Put delta=ln(9/8)>0. Every admitted reset decreases its positive integer
record. For one original label with record R0, the type A guards give
sum_A g<=8 ln(R0)/delta even with intervening type B decreases.
The number of type B resets is at most ln(R0)/delta, because each
costs at least delta in the logarithm of the record. Since every old
record is at most R0, their total correction norm is at most

\[
\frac{c(\ln R_0)^2+d\ln R_0}{\delta}.
\tag{1}
\]

These bounds also prove finitely many resets for each label. The
label keeps its original weight a throughout, including after physical
mergers; actual Q steps do not increase its stored record.

For R0=2^jv, j>=1, v>=1, one has

\[
1+\ln R_0=1+j\ln2+\ln v\le(1+j)(1+\ln v).
\]

The exact power-series sum is sum_(j>=1)2^(-j)(1+j)^2=11.
The function (1+ln x)^2/x^2 is nonincreasing on x>=1, and its
integral there is 5 by x=e^t. Therefore

\[
J_2\le11\sum_{v\ge1}\frac{(1+\ln v)^2}{v^2}
\le11(1+5)=66.
\tag{2}
\]

Dropping the primitive-unit restriction and including the absorber only
increase this upper bound. Similarly J<=4ln2+2 as in L5157, using
sum j2^(-j)=2, sum v^(-2)<=2 and sum_(v>=2)ln(v)/v^2<=2.
The numerator in (1) is at most (c+d)(1+ln R0)^2. Multiplying the
per-label bounds by its unchanged weight and summing gives the claimed
absolute total correction bound

\[
K\le\frac{8J+(c+d)J_2}{\delta}<\infty.
\tag{3}
\]

The signed corrections can consequently be grouped by their actual
transport times. If k_(-1) collects initial corrections and k_t those
after the step to time t+1, the positive distributions obey
f0=a-(I-L)k_(-1) and f_(t+1)=Lf_t-(I-L)k_t. The full-vector identity is

\[
w_N-\sum_{t<N}f_t
=(I-L^N)k_{-1}
 +\sum_{s=0}^{N-2}(I-L^{N-1-s})k_s.
\tag{4}
\]

The killed deterministic pushforward contracts the signed ell1 norm.
Thus (4) has ell1 norm at most 2K, and its ell2 norm is no larger.
This proves the stated estimate without discarding synchronous terms
or unequal-time mergers.

Nothing bounds the positive vector sum f_t by (3). A nonterminating
source still retains its weight on an actual tail after its last reset.
A control-map cycle has quadratic occupation energy; a simple ray has
linear energy. The bookkeeping theorem applies to any map admitting
its hypotheses, and therefore cannot by itself exclude these controls.
The needed arithmetic remains the production and efficacy of literal
3,+1 rules, together with the residual occupation estimate.
