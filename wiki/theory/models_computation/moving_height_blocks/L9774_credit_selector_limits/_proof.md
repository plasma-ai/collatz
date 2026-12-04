---
name: theory/models_computation/moving_height_blocks/L9774_credit_selector_limits/_proof
desc: |
  Finite forward closures and an unbounded charge counterexample separate credit selection from ordinary price.
tags: []
sources: []
created: 2026-10-28T21:00:00Z
updated: 2026-10-28T21:00:00Z
---

# theory/models_computation/moving_height_blocks/L9774_credit_selector_limits/_proof

***

## An all-depth exclusion for five actual boundaries

Phi(161)=25921/81=320+1/81. If Phi(p)<Phi(161), properness
forces p<321+1/81, so positive odd p<=321. The complete strict
sublevel set is

\[
H_0=\{1,3,5,7,9,11,13,15,17,23,29,35,53\}.
\]

This finite list can be checked without an orbit search. For credit
r=0 the sources are 1,3,7,9,13,15; for r=1 they are
5,11,23,29; for r=2 they are 17,35; for r=3 it is 53.
At r=4 the strict inequality needs p<161 while the least positive
odd p of that credit is 161. At r>=5 the least possible odd
p is at least 485, outside the properness bound.

The set H_0 is forward-closed under S, with 1 absorbing. Its images
in the displayed increasing order are
1,5,1,11,7,17,5,23,13,35,11,53,5. The actual boundaries of
161, with cumulative original count and valuation, are

| j | Endpoint | T_j | A_j |
| --- | --- | --- | --- |
| 1 | 155 | 5 | 8 |
| 2 | 445 | 11 | 16 |
| 3 | 319 | 17 | 26 |
| 4 | 1367 | 24 | 35 |
| 5 | 61 | 30 | 49 |
| 6 | 5 | 34 | 59 |

The first five endpoints are outside H_0. Closure excludes every
smaller-Phi ancestor at every depth, with no depth or search cap.
The sixth endpoint itself pays. Source 161 is in the residual set
of L9772, so this refutes its analogous selector for every horizon
at most five and every incoming reserve. It leaves horizons 16 and
32 open. Its first successor 121 already pays ordinary size.

## Credit payment does not imply an ordinary-price ancestor

Source 27 has first-block word (1,2,1,1), T=4, A=5 and
B(27)=71. Although Phi(71)=5041/9<729=Phi(27), the set

\[
H_1=\{1,3,5,7,9,11,13,15,17,19,21,23,25,29,35,53\}
\]

contains every positive odd source below 27, is forward-closed, and
does not contain 71. Its images, in increasing order, are
1,5,1,11,7,17,5,23,13,29,1,35,19,11,53,5.
Thus no smaller ordinary source reaches 71 at any depth.

More generally, at an actual endpoint z with r=v3(z+1), every
0<=s<=r gives the positive odd native incoming source

\[
p_s=\frac{2^s(z+1)}{3^s}-1,
\]

which reaches z in s valuation-one edges. With the original depth
budget, choose s=min(r,T_j+q(x)); this minimizes this particular
branch. It pays ordinary size exactly when

\[
2^s(z+1)<3^s(x+1),
\]

or, in L9771's full shifted-carry coordinates,

\[
(2^s3^T-2^A3^s)(x+1)+2^sD_T<0.
\]

For z=71 the cheapest such source is 31>27. The guard, rather
than a Phi comparison, is necessary for this ordinary-price branch.
It does not justify dropping other partial inverse paths.

## A local expanding-pair charge fails on incoming phases

For r(n)=1 and n=5 modulo 12, n+7 is divisible by 4, so k_n
is nonnegative. The condition v2(n+7)>=3k_n+1 makes all k_n
pairs (2,1) native. Their endpoints remain of credit one and increase
under f; hence the specified H>=Phi is proper.

For odd k>=1 set p_k=4*8^k-5. Then r(p_k)=0, its first
valuation is one, and its successor is n_k=6*8^k-7 with r=1
and k_n=k. Therefore

\[
\frac{H(S(p_k))}{H(p_k)}
=\frac{(6\,9^k-7)^2}{3(4\,8^k-5)^2}.
\]

At k=1 this is 2209/2187>1, for the edge 27 to 41.
For k>=3 the unsquared quotient exceeds
(47/36)(9/8)^k>sqrt(3), so the ratio is greater than one and
unbounded. A bounded rescaling restricted to the charged region cannot
restore all easy-region edges. This refutes that specific extension,
not every phase-dependent potential. A repair must also account for
the incoming phases while preserving the original threshold.
