---
name: theory/g2_divergence/L1024_runwise_boundary_future_bound/_proof
title: Proof of the runwise boundary future bound
desc: A rational target fixed before each constant-depth run has controlled height and independent logarithms; a finite cover closes the three-run cutoff.
tags: []
sources:
- Y. Bugeaud and M. Laurent, Minoration effective de la distance p-adique entre puissances de nombres algébriques, J. Number Theory 61 (1996), 311-342, Theorem 3.
created: 2026-10-25T02:11:14Z
updated: 2026-10-25T02:11:14Z
---

# Proof of the runwise boundary future bound

***

All logarithms below are natural. Use the actual positive integer
family in [[theory/g2_divergence/L1023_dense_p5_boundary_family/_index|L1023]].
Fix one admissible a and retain it throughout the future.
For a prefix w with time T, odd count O and carry E, write
`2^T y=3^O Z_a+E`. For d in {2,3}, put

```text
c_d=3^d-2^(d+1),  h_d=2^d,  q_d=h_d/c_d,
F_d(y)=c_d y+h_d,
alpha_(w,d)=1-22(c_d E+h_d 2^T)/(7 c_d 3^O).
```

Thus `(c_2,h_2)=(1,4)` and `(c_3,h_3)=(11,8)`. Substituting the
formula for Z_a gives the exact identity

```text
3^k-alpha_(w,d)=22*2^T F_d(y)/(7 c_d 3^O).       (1)
```

## Sign, height and multiplicative independence

For a formal word define
`H_w(t)=E/3^O+(2^T/3^O)t`. The one-block maps are

```text
H_d(t)=(2^(d+1)t+2^d)/3^d.
```

Each maps the interval I=[8/11,4] into itself and fixes q_d.
Composition in word order gives H_w; consequently

```text
-81/7 <= alpha_(w,d)=1-(22/7)H_w(q_d) <= -9/7.  (2)
```

The numerator and denominator of alpha in reduced form are odd.
Its denominator divides `7c_d 3^O`. For rational height
`H=max(|numerator|,denominator)` we have

```text
H <=81 c_d 3^O <=891*3^O,
h(alpha)=log H < T+8.                           (3)
```

Indeed O<=3T/4, log 3<4/3 and log 891<8. This also covers the
empty prefix.

If 3 and the negative rational alpha are multiplicatively dependent,
unique prime factorization gives `alpha=-3^j` for an integer j.
But `v_2(3^k+3^j)` is one or two, including negative j after clearing
its odd denominator. At an actual D anchor y, F_d(y) is divisible
by four. Identity (1) therefore has valuation at least T+3>=3,
a contradiction. Thus 3 and alpha are multiplicatively independent.
They are rational 2-adic units, and F_d(y)>0 proves nonvanishing.

## The published bound and its specialization

The external premise is
[[../library/bugeaud_laurent_1996_padic_distance_powers/theorem_3|Theorem 3 of Bugeaud and Laurent]],
J. Number Theory 61 (1996), 311-342,
[DOI 10.1006/jnth.1996.0152](https://doi.org/10.1006/jnth.1996.0152).
For multiplicatively independent rational 2-adic units u,v and
positive integers b_1,b_2, choose
`log A_i>=max(h(alpha_i),log 2)`, where alpha_1=u and alpha_2=v.
The rational specialization, with valuation normalized by v_2(2)=1,
is

```text
v_2(u^b_1-v^b_2)
 <= 48/(log 2)^4
    * max{log b'+log log 2+0.4, 10 log 2, 10}^2
    * log A_1 log A_2,
b'=b_1/log A_2+b_2/log A_1.                     (4)
```

The field parameters of the published theorem are D=f=g=1.
Negative rational units are allowed. **Source read status:** the
primary author-copy statement on page 4, and its algebraic and
valuation setting on page 2, were checked against the page images;
its published proof is not reconstructed or independently verified
here. The finite evidence verifies the specialization algebra,
not the source theorem.

Suppose m>=1 next blocks all have depth d and end at a D anchor.
The exact linearization is

```text
F_d(f_d^m(y))=(3^d/2^(d+1))^m F_d(y).
```

The terminal form is divisible by four, so (1) implies

```text
v_2(3^k-alpha_(w,d)) >= T+(d+1)m+3.             (5)
```

In (4), take u=3, v=alpha_(w,d), b_1=k, b_2=1,
`log A_1=log 3`, and `log A_2=T+8`. Equations (2)--(3) and the
independence argument verify all hypotheses. Since log 3>1,

```text
b'=k/(T+8)+1/log 3 < k+1.
```

Every term in the maximum in (4) is less than
`S(k)=log(k+1)+10`. Also
`48 log 3/(log 2)^4<300`: the elementary inequalities
`log 2>2/3` and `log 3<10/9` give the upper bound 270.
Thus

```text
v_2(3^k-alpha_(w,d)) <=300(T+8)S(k)^2.          (6)
```

With T'=T+(d+1)m, (5)--(6) yield

```text
T'+8 <= B(k)(T+8),
B(k)=301(log(k+1)+10)^2.                       (7)
```

The added 5 is absorbed since S(k)^2(T+8)>5.
Split a finite P5 prefix into maximal constant-depth runs; its
last run may end before the orbit changes depth. Iterating (7)
from T=0 proves `T_s+8<=8B(k)^s`. The empty prefix gives equality
at s=0. This proves the quantitative assertion of
[[theory/g2_divergence/L1024_runwise_boundary_future_bound/_index|L1024]].

## Three runs cannot cross the scale

The exact endpoint formula gives
`Z_a=(63*27^a-7)/22>16^a`, and therefore
`floor(log_2 Z_a)+1>4a`.
Let A=10^19. At a=A,

```text
3A+3<2^65,
log(3A+3)+10<56,
B(3A+2)<301*56^2<10^6,
8 B(3A+2)^3 <8*10^18<4A.
```

The logarithm estimate uses log 2<7/10. The function
`(log(3a+3)+10)^6/a` is strictly decreasing for a>0: its
logarithmic derivative is

```text
6/((a+1)(log(3a+3)+10))-1/a <0.
```

Hence `8B(3a+2)^3<4a` for all a>=A. The run bound proves T<4a
there for every prefix with at most three runs.

For the remaining finite range, the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/boundary_arithmetic/finite_cover|complete parameter-cylinder cover]]
proves the stronger statement `fut(Z_a)<4a` for every admissible
a<=A, regardless of its number of runs. This finite computation is
an essential part of the all-parameter corollary. It is not replaced
by a sample or by the cached counts. Its linked executable checker
recomputes the whole interval, including every singleton exit.
The finite and analytic ranges cover all a. ∎

## What remains at a switch

Direct subtraction and the fixed-point identity give

```text
alpha_(w,2)-alpha_(w,3)=-(72/7)2^T/3^O,
alpha_(w d^m,d)=alpha_(w,d).                    (8)
```

At a maximal run ending at the other D depth, the terminal F_d has
valuation exactly two, so (5) is equality. The old target then has
precision T'+3; switching targets cancels that leading term.
The proof charges the preceding height T+8 at every switch and
therefore multiplies B(k) repeatedly. It supplies no bound that
can be summed over an unbounded number of switches. In particular,
L1024 does not assert `fut(Z_a)<4a` for every a with arbitrary
switching; that is still open.

For each fixed number of runs the bound is o(a). Any crossing must
also satisfy
`s>=log((4a+8)/8)/log B(3a+2)`. The four-run lower bound is the
uniform conclusion obtained after the finite bridge; it is not
a uniform upper bound on the number of actual runs.

## Controls and the fixed integer

For multiplier q and offset c, use `z=(q-2)x+c`. The form

```text
F_d(z)=(q^d-2^(d+1))z+c*2^d
```

has the same block linearization. For 3x-1 the positive depth-two
cycle at z=4 has F_2(4)=4-4=0. The sign and nonvanishing arguments
above fail there. For 5x+1 the base, transformed lattice, and
explicit family change. A comparable restricted run estimate,
if separately derived, would not exclude arbitrary 5x+1 orbits.

The parameter a is fixed throughout (1)--(8), and the intermediate
y are actual positive ordinary integers. L1023's ability to choose
a different a for each finite cylinder supplies none of this
fixed-parameter quantitative estimate. Conversely this restricted
estimate supplies no bound for a general H2 return with arbitrary
interior depths and gaps.
