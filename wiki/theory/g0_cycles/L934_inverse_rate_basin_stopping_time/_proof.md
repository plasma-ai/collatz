---
name: theory/g0_cycles/L934_inverse_rate_basin_stopping_time/_proof
desc: |
  Each root is a child of its forward image, so inverse rates fall
  along orbits. First arrivals at one telescope to reciprocal starting
  values, which turns a rate at one into a logarithmic stopping-time
  bound and back.
tags: []
sources: []
created: 2026-10-21T11:35:38Z
updated: 2026-10-21T11:35:38Z
---

# theory/g0_cycles/L934_inverse_rate_basin_stopping_time/_proof

***

Use the notation of
[[theory/g0_cycles/L934_inverse_rate_basin_stopping_time/_index|L934]]
and of
[[theory/g0_cycles/L933_strict_inverse_rate_ancestor_growth/_index|L933]],
and write `R_a(y)=(2^a y-1)/3`.

## (a) Rates fall along forward orbits

Let `y=U(n)` and `a=v_2(3n+1)`. Then `2^a y-1=3n`, so the exponent
`a` is admissible at `y` and `R_a(y)=n`. Every term of

\[
 T_u^{m+1}1(y)=\sum_{b}\left(\frac3{2^b}\right)^u T_u^m1(R_b(y))
\]

is nonnegative, and the term `b=a` is `(3/2^a)^u T_u^m1(n)`. This
proves (a). Iterating along `n,U(n),...,U^j(n)` gives

\[
 T_u^m1(n)\le\prod_{i<j}\left(\frac{2^{a_i}}3\right)^u
     T_u^{m+j}1(U^j(n)),\qquad a_i=v_2(3U^i(n)+1).          \tag{1}
\]

Thus a bound `Ce^(-dm)` at `U^j(n)` gives the same exponent `d` at
`n`, with the finite constant `C e^(-dj) prod_i (2^(a_i)/3)^u`.

## Weights at the root one

Since `U(1)=1` with exponent two, `Pred_m(1)` consists of one and the
`z` with `tau(z)<=m`. For such `z` with `k=tau(z)`, its word of
depth `m` is its first-arrival word followed by `m-k` exponents two, so
its weight is `(3^k/2^(A_k(z)))^u (3/4)^(u(m-k))`, where `A_k(z)` is
the exponent sum of the first `k` steps. Put

\[
 a_k=\sum_{\tau(z)=k}\left(\frac{3^k}{2^{A_k(z)}}\right)^u,
 \qquad T_u^m1(1)=\sum_{k=0}^m\left(\frac34\right)^{u(m-k)}a_k,   \tag{2}
\]

with `a_0=1` from `z=1`. For `k>=1` and `tau(z)=k`, the values
`U^i(z)`, `i<k`, are distinct and differ from one: a repetition would
make the orbit periodic before it reaches one. By the path identity
and the product bound of L933(a), applied to this first-arrival path,

\[
 e^{-u/3}(2k+1)^{-u/6}z^{-u}\le\left(\frac{3^k}{2^{A_k(z)}}\right)^u
   \le z^{-u}.                                              \tag{3}
\]

## (b) A rate at one bounds total stopping times

Let `T_u^m1(1)<=Ce^(-dm)` for every `m`. Let `z>1` reach one with
`k=tau(z)>=1`. Its term in (2) at `m=k` is at most the whole sum, so
by (3),

\[
 k\le\frac ud\left(\ln z+c_0+\tfrac16\ln(2k+1)\right),\qquad
 c_0=\frac{\ln C}u+\frac13.
\]

Let `K>u/d` and `lambda=Kd/u>1`. The function
`(u/(6d))ln(2k+1)-(1-1/lambda)k` of `k>=0` is bounded above, say by
`B_1`. Then `k/lambda<=(u/d)(ln z+c_0)+B_1`, that is
`tau(z)<=K ln z+lambda((u/d)c_0+B_1)`. Taking `B` to be the larger
of this constant and zero also covers `z=1`.

## (c) A logarithmic stopping-time bound gives a rate

Let `tau(z)<=K ln z+B` on the basin of one with `0<K<600000`, and
take `B>=0`. Fix `u>600000/(600000-K)`, so that `u>1` and
`(u-1)/K>u/600000`, and fix `d` in the stated interval; it is
nonempty because `ln(4/3)>1/600000`. Put
`rho=min((u-1)/K, u ln(4/3))>d`. For `k>=1`, every `z` with
`tau(z)=k` satisfies `z>=e^((k-B)/K)`, and distinct such `z` are
distinct odd integers. By the upper bound in (3) and the tail estimate
of L933(c),

\[
 a_k\le\sum_{z\ge\max(1,e^{(k-B)/K})\atop z\ {\rm odd}}z^{-u}
   \le\left(1+\frac1{2(u-1)}\right)e^{(u-1)B/K}e^{-(u-1)k/K},
\]

and the same bound holds for `a_0=1`. By (2),
`T_u^m1(1)<=C_1(m+1)e^(-rho m)<=C_2e^(-dm)` for finite constants
`C_1,C_2`, since `rho>d`. Finally (1), with `U^j(n)=1`, gives a
finite `C(n)` for every `n` whose orbit reaches one.

## (d) The consequence for the full-cycle premise

Assume the rate at every positive odd root, with `d>u/600000`.
At the root one, (b) applies with any `K` strictly between `u/d` and
`600000`, which is a nonempty interval. In particular the roots
outside `{1,3,...,199999}` satisfy statement (i) of L933(d), which
implies its ancestor law (ii) and hence L526.

## Remarks

Part (a) shows that, at a root whose orbit reaches one, the strict
rate is at least the rate at one, and (b) and (c) show that the rate
at one is governed by total stopping times. At a root on a nontrivial
cycle the rate is at most `u` times the cycle's mean defect
`(A ln 2-K ln 3)/K`, as in the proof of L933(d). Along a divergent
orbit, (a) makes the rate nonincreasing. The premise at the roots
outside the verified set, which is all that the repetition consumer
evaluates, is exactly L933's ancestor law there. The all-roots form
also implies the stopping-time bound of (b); no such implication is
claimed from the form outside the verified set.
