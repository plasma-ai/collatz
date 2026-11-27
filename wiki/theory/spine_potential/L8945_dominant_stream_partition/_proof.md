---
name: theory/spine_potential/L8945_dominant_stream_partition/_proof
desc: "The transported maximum has attained owners, an exact owned-segment partition, and explicit descent and coefficient consequences. Proof scope and boundary accounting."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/spine_potential/L8945_dominant_stream_partition/_proof

***

Put c=sqrt(32/27), S_a=sum_(j=0)^a c^j, and

```text
u(n)=1_(3 does not divide n+1)(n+1)^(-5/4)S_(v_2(n+1)),
val(n,t)=u(n)lambda_t(n)^(1/4).
```

L8943 gives u(n)<13(n+1)^(-9/8). Positive carry gives
lambda_t(n)<=y/n at y=T^t(n), hence

```text
val(n,t)<13 y^(1/4)(n+1)^(-9/8)n^(-1/4).                (1)
```

Every endpoint has a positive competitor: write y+1=3^r b with 3 not
dividing b. Its actual all-odd predecessor n=2^r b-1 has a c^r term in
u(n), whose value after r steps is exactly

```text
(2^r b)^(-5/4)c^r(3/2)^(r/4)=2^r(y+1)^(-5/4)=v(y).    (2)
```

Thus K>=v>0. For fixed y and epsilon>0, (1) excludes all but finitely
many sources above epsilon. Each remaining source visits y once or on
an actual positive cycle. A cycle has affine return x=lambda*x+b with
b>0, so lambda<1. Repeated visits give a decreasing geometric sequence.
There are only finitely many pairs above epsilon. Therefore K(y) is
attained by finitely many pairs and K(y)<=13y^(1/4).

Choose the least source, then the least time among the maximizers. A
losing pair and its winner acquire the same next edge multiplier. Strict
value comparison, or the tie order, persists. Nonownership propagates,
so owned times of source n are [0,sigma*(n)), possibly empty or infinite.
A later repeat cannot be owned because its earlier occurrence has larger
value. Every endpoint has exactly one owner. Nonnegative rearrangement gives

```text
sum_y K(y)^2 = sum_n u(n)^2 sum_(t<sigma*(n))lambda_t(n)^(1/2). (3)
```

This is an extended equality. Restricting to any finite set of owner
pairs gives exactly its endpoint payments; there is no omitted outgoing
payment in a claim of finiteness. In particular (3) does not assert it.

Let sigma_0(n) be the first time val(n,t)<(T^t(n)+1)^(-5/4), allowing
infinity. Equation (2) gives sigma*<=sigma_0; the first-repeat time rho
also bounds sigma*. With y=T^t(n), (1) gives

```text
val(n,t)^4(y+1)^5 < 13^4(n+1)^(-9/2)(y+1)^6/n.
```

Since n>=(n+1)/2, the descent threshold in the statement makes this
less than one. Thus sigma_0<=delta and sigma*<=min(delta,rho). Positive
carry and u^2<169(n+1)^(-9/4) now show sum K^2<=DESC.
If DESC is finite, every inner sum is finite: all its terms are at
least n^(-1/2). Hence every source repeats or reaches a strictly smaller
positive integer at delta. Strong induction on n proves eventual
periodicity, with the smallest cases forced to repeat if their descent
threshold is empty. No hypothesis about only large n is substituted.

Finally L8943 pays the original m at every horizon:
v(m)lambda_t(m)^(1/4)<=K(T^t(m)). If S=sum K^2<infinity, the right
side is at most sqrt(S). Taking fourth powers gives the stated
polynomial coefficient bound. This is conditional; necessity of S<infinity
for L529, and strict weakness or equivalence of DESC to L529, are unknown.

Positive integer sources, actual merging endpoints, and positive carry
are used throughout. Native minus has multiplier 9/8 on 5,7,10 and
cannot satisfy the positive-cycle argument. The source transport is
specific to the ternary positive map; no native-five norm follows.
