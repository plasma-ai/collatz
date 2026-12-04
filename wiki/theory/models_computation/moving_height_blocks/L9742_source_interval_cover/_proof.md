---
name: theory/models_computation/moving_height_blocks/L9742_source_interval_cover/_proof
desc: |
  Exact fixed-endpoint source intervals, native height guards and a deterministic sublinear candidate bound at each source height.
tags: []
sources: []
created: 2026-10-28T06:20:00Z
updated: 2026-10-28T06:20:00Z
---

# theory/models_computation/moving_height_blocks/L9742_source_interval_cover/_proof

***

**Verification record.** Complete author-recorded argument at the stated scope; no external theorem premise or independent review.

## Signed carry and source window

Write the native endpoints n_0=x,...,n_J=z. In a local block of height H,
edge count t and prefix valuation sums s_k, every preterminal sum obeys
k<=s_k<=H-(t-1-k). The absolute carry is

\[
 |c_w|=\sum_{k=0}^{t-1}d^{t-1-k}2^{s_k}.
\]

For t>=2 its upper bound is

\[
 d^{t-1}+\frac{2^{H-t+2}}{d-2}(d^{t-1}-2^{t-1}).
\]

For q=2^H and r=t-1, division by d^t n_0, using n_0>=q+1, gives

\[
 \frac{|c_w|}{d^t n_0}
 \le\frac{1+2q(2^{-r}-d^{-r})/(d-2)}{d(q+1)}
 \le\frac{q+d}{d^2(q+1)}\le\frac{d+2}{3d^2}.
\]

The middle factor 2(2^{-r}-d^{-r})/(d-2) decreases from 1/d for r>=1.
The one-edge case has relative carry 1/(d n_0) and satisfies the same bound.
The first bound also implies |c_w|/(d^t n_0)<=1/(d n_0)+4/(d(d-2)2^t).
These formal clock bounds apply to the absolute carry for either sign.

All block starts are at least the original x>2^h. Put
delta_i=|c_i|/(d^t_i n_(i-1)); then 0<delta_i<=eta_d(h,t_i)<1 and

\[
 z=\frac{d^T x}{2^A}\prod_{i=1}^J(1+c\delta_i).
\]

The stated windows follow by bounding the product from above for c=1 and
from below for c=-1. Their strict sides follow from nonzero cumulative carry
of the indicated sign. For c=1 the integer window is
ceil(2^A z/(d^T b_+))<=x<=floor((2^A z-1)/d^T).
Intersect it with odd integers in the original binade and the cutoff x<=U<=z.
Only the boundary starts are assumed unpaid; internal odd iterates may fall
below the original x.

## A finite cover using exact height guards

Let L_d(v)=min{l:d^l>=v+2}, g_d(t)=bitlength(d^t-2), K=h+1.
The native endpoint cap and clock give

\[
 t_i\ge L_d(x),\quad t_J\ge L_d(z),\quad
 t_1\le K,\quad t_{i+1}\le g_d(t_i),\quad a_i\ge K.
\]

No block in an unpaid chain absorbs at 1. Thus A>=JK. The recursion
K_1=K, K_(i+1)=g_d(K_i) bounds t_i and T. For a positive map,
2^A z<=d^T U b_+ gives a finite upper bound on A; for a negative map
2^A z<d^T U does so. Integer bit lengths evaluate these bounds exactly.

One may enumerate all count vectors. The retained two-block cover instead
enumerates pairs t_1+t_2=T and keeps t_1<=K, t_2<=g_d(t_1), the lower
bounds above, and A>=K+max(K,t_2). An unpaid first endpoint further requires
d^t_1(1+eta_d(h,t_1))>=2^K for positive c, or d^t_1>=2^K for negative c.
Take the largest b_+ or smallest b_- over the remaining pairs. All actual
pairs remain in this set.

For general J, to bound t_i at a fixed total T, fix t_i=s. Bound earlier
counts by K_1,...,K_(i-1) and later counts successively by g_d(s),g_d^2(s),...
The resulting increasing sum upper-bounds T. Its first s reaching T is a
necessary lower bound m_i(T), also respecting L_d(2^h+1) and, at the last
position, L_d(z). Use product_i(1+c eta_d(h,m_i(T))) and
A>=K+sum_(i>=2)max(K,m_i(T)). Monotonicity of eta proves this envelope safe.
It does not assert simultaneous realizability of the separate minima.

Every candidate is replayed from its own original source through the actual
changing block heights. Its cumulative T,A and final endpoint must match the
row, and every boundary must be at least that original. This supplies native
support; the interval by itself does not.

## Candidate-count bound for one endpoint

For d=3, every unpaid count t_i is at least h/log2(3). Thus each eta is
O(2^(-h/log2(3))) and b_+-1=O_J(2^(-h/log2(3))). If a source interval
meets the height-h binade, its multiplicative width gives at most
O_J(1+2^((1-1/log2(3))*h)) integer entries. Also T=O_J(h). For each T,
successive 2^A z/3^T double; only O_J(1) such values lie between the
binade and its fixed-factor expansion. Multiplication proves the stated bound.

The endpoint z and block count J are fixed. The estimate does not count all
possible endpoints, does not bound bit-operation costs by the candidate count,
and does not prove D16. The three-map finite coverage tests verify the
implementation; the preceding proof supplies the unbounded quantifiers.
