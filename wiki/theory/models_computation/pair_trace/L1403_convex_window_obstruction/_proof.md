---
name: theory/models_computation/pair_trace/L1403_convex_window_obstruction/_proof
desc: "An explicit post-horizon record defeats bounded convex slopes; shifting a maximizing future point defeats unbounded slopes."
tags: []
sources: []
created: 2026-10-24T19:10:00Z
updated: 2026-10-24T19:10:00Z
---

# theory/models_computation/pair_trace/L1403_convex_window_obstruction/_proof

***

This is the author proof of
[[theory/models_computation/pair_trace/L1403_convex_window_obstruction/_index|L1403]].
All data used below are finite exact cycle and congruence certificates.

For n=2^K-18 and 0<=t<=K, parity transfer from (-18,-17) gives
d_t=t/33+O(1), with the error bounded independently of K and t. To
verify this, iterate the negative pair through time 6. Thereafter its
endpoints have periods 3 and 11, with respectively 22 and 21 odd entries
per joint period 33. Thus d_(t+33)=d_t+1 for t>=6. The positive and
negative starts differ by 2^K, which preserves their first K parities.

In particular h_0=K and h_1=K-1 for K>=6: the minimum at time 1 is
2^(K-1)-9. A future point at time j in the initial window is still in
the next window, at lag j-1, whenever j>=1.

## Exact new-record family

Take K=67+1056m and D=1+32m, with m>=0. At time 67 the negative
pair is (-10,-25), with odd counts 44 and 43. Its discrepancies on
times 35,...,67 are

~~~text
-1,-1,-1,-1,-1,-1,-2,-1,0,0,0,0,-1,-1,0,-1,-1,
-1,-1,0,1,0,0,0,-1,0,0,-1,-1,0,0,1,1.
~~~

The initial prefix through 67 has maximum 1 and minimum -3. Translation
by the 33-step cycle proves, for every m, maximum D and minimum -3
through time K. The affine prefix formulas give

~~~text
T^K(2^K-18)=3^(44+704m)-10,
T^K(2^K-17)=3^(43+672m)-25,
d_K=D.
~~~

Since 3^32=1 modulo 128 and both exponent increments are multiples of
32, the next seven parity pairs are independent of m. Iteration modulo
128 gives exactly

~~~text
(d_(K+j)-D)_(j=0..7)=(0,1,1,2,1,2,3,4).
~~~

This proves the post-horizon record for the entire infinite family. Also
the first seven steps give

~~~text
X_7=81*2^(K-7)-10, Y_7=729*2^(K-7)-91.
~~~

For K>=67 the smaller endpoint is X_7 and 2^(K-1)<=X_7<2^K, so
h_7=K. The time-7 window includes the new record at K+7.

## Bounded penalty increments

Assume 0<=psi(j+1)-psi(j)<=L for a finite L. Once d_j is large,
advancing 33 steps inside the prefix increases its score by at least

~~~text
(d_j+1)^2-d_j^2-33L=2d_j+1-33L>0.
~~~

The indices before this happens lie in a fixed finite set. The score at
K is at least D^2-LK, which tends to infinity, so none of that fixed
set maximizes for large K. Every later index not among the last 33 has
a strictly better successor 33 steps later. Hence a maximizing index
lies in K-32,...,K. On this interval, d_j is nonnegative for large m
and is at most D. Monotonicity of psi gives

~~~text
V_0<=D^2-psi(K-32),
V_7>=(D+4)^2-psi(K),
V_7-V_0>=8D+16-32L -> infinity.
~~~

A uniform one-step upper bound would imply V_7-V_0<=7C, a
contradiction. This includes zero and every linear penalty.

## Unbounded penalty increments

Suppose instead that the nondecreasing increments tend to infinity, and
assume the upper drift holds. Coercivity at time K and summed drift force

~~~text
V_0>=d_K^2-CK=K^2/1089+O(K).
~~~

Let j_K maximize the initial window. Because psi>=0 and
d_j=j/33+O(1) throughout that prefix, the last inequality implies
j_K is of order K; in particular j_K tends to infinity. The same
future point belongs to the next window with lag j_K-1. Therefore

~~~text
V_1-V_0>=psi(j_K)-psi(j_K-1) -> infinity,
~~~

again contradicting a uniform C. The two cases exhaust the stipulated
convex penalties. Finiteness is immediate from a finite maximum and
coercivity from its j=0 term.

## Boundary of the failure

No fixed positive orbit is asserted to have these records forever:
K changes the start. The theorem disproves a bound quantified uniformly
over all starts. It does not alter the fixed-annulus energy target or its
explicit cyclic controls. The failure concerns the named bit-length
window; a longer adaptive window needs its own tail payment and is not
ruled out by this proof.
