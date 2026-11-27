---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/priced_images/joint_sources/reflection/price_repairs/nonperiodic
desc: |
  Thue determinants have genuine cyclotomic content; terminal truncation,
  canonical simultaneous rows and first-jet transport remain unpaid.
tags: []
sources: []
created: 2026-10-28T16:36:45Z
updated: 2026-10-28T18:33:26Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/priced_images/joint_sources/reflection/price_repairs/nonperiodic

Put tau(j)=s_2(j) modulo 2, d_j=6+j+tau(j), p_0=0 and
p_j=sum_(k<j)d_k. In this page p_j is the entire prefix beginning
at depth d_0. With q=2/3 define the binary source

\[
\mathcal S=\sum_{j\ge0}2^j q^{p_j},\qquad
\rho=(1-\mathcal S)/128.
\]

This is the same original bank as the complete affine prefix in the
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/priced_images/joint_sources/reflection/_index|reflection construction]].
Indeed T_j=j+p_(j+1)-6, so
-sum_j 2^T_j/3^p_(j+1)=(1-S)/128. The equality is binary-adic;
no ordinary integer realization is inferred.

## Cyclotomic content survives the twist

Use a formal variable Q, specialized to 3/2, and set

\[
w_j(Q,X)=Q^{p_j}X-\sum_{\ell\le j}2^\ell Q^{p_j-p_\ell},\qquad
Z_{n,h}(Q,X)=\det(w_{a+hb}(Q,X))_{0\le a,b<n}.
\]

The blanket assertion that no Phi_m(Q), m>=2, divides every
X-coefficient of a Thue pencil is false. Up to a nonzero rational scalar,
the exact coefficient gcds are

\[
\begin{aligned}
\operatorname{content}_X Z_{5,3}
 &=Q^{39}(Q-1)^3\Phi_2\Phi_3\Phi_6,\\
\operatorname{content}_X Z_{9,3}
 &=Q^{147}(Q-1)^7\Phi_2\Phi_3\Phi_4\Phi_6\Phi_{12}.
\end{aligned}
\]

Their degrees are 47 and 165, with no remaining factor. The evidence
computes the gcd of the n+1 values at X=0,...,n. Over Q[Q] this equals
the coefficient gcd: interpolation only divides by nonzero rational
constants, which are units in this ring.

A separate exact check in Q[Q]/Phi_m replaces each entry by its integer
regular-representation matrix. At all n+1 values of X the maximum field
rank is n-1 for

\[
(n,m)=(5,2),(5,6),(9,2),(9,4),(9,12),
(17,2),(17,8),(17,24),(33,2),(33,16).
\]

Thus those divisibilities hold for every X-coefficient, without an
inference from a singular reduction modulo a prime. Exact periodicity
is not necessary for cyclotomic content. No all-order factor or
multiplicity statement, and no such statement for strides one or two,
is proved by this finite domain.

After specialization and division by the full integer polynomial
content, the residual orders V and coefficient 1-norm bit lengths H are

| n, stride three | V | H | V-H |
|---|---:|---:|---:|
| 5 | 604 | 693 | -89 |
| 9 | 2856 | 3705 | -849 |
| 17 | 16448 | 23225 | -6777 |

These divisors do not pay the tested polynomials. At Q=-1 there is
no constant common left kernel of the two pencil coefficients for
n=5,9,17,33,65,129. There is a polynomial left kernel of degree two
at n=5; for n=9,17,33 there is none through degree four. These finite
failures permit a growing binary recurrence and do not refute it.

For a different sampling,
[[theory/g1_tower/L3326_automatic_block_divisor/_index|L3326 proves quadratic automatic-block multiplicity]]
at n=L a power of two. The full original-bank price and the failed
boundary repairs are in the
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/priced_images/joint_sources/reflection/price_repairs/automatic_blocks/_index|automatic-block analysis]]. This all-order theorem
does not follow from the finite stride-three domain above.

## Binary branching and terminal truncation

Write eps_m=(-1)^tau(m) and

\[
\Theta(Q,z)=\sum_{m\ge0}Q^{m^2}z^m,\qquad
F(Q,z)=\sum_{m\ge0}\epsilon_m Q^{m^2}z^m.
\]

For L=2^R the exact formal identity is

\[
F(Q,z)=\sum_{r=0}^{L-1}\epsilon_r Q^{r^2}z^r
 F(Q^{L^2},Q^{2Lr}z^L).
\]

It follows by writing m=La+r and expanding its square; tau(La+r)
is tau(a) xor tau(r). An infinite set of one-variable scales alone
therefore does not exclude a multivariate auxiliary.

Replacing each terminal branch by its constant term gives the ordinary
prefix truncation. For L=2^R, R>=1, put

\[
D=3^{p_{L-1}},\quad
N=\sum_{j<L}2^{j+p_j}3^{p_{L-1}-p_j},\quad
(u,v)=(D,(N-D)/128).
\]

Here v is a positive integer: the j=0 term is D and every remaining
term is divisible by 128. The pair is primitive because the last
summand of N is a unit modulo three, and u has no other prime factors.
Its exact residual is D(S_L-S)/128. The omitted source terms have
strictly increasing binary valuations, so

\[
V=p_L+L-7=L^2/2+7L-7,\qquad
p_{L-1}=L^2/2+5L-5-(R\bmod2).
\]

The identities for p follow from balanced binary blocks. Since u=D,

\[
V-\log_2(u+v)\le (1-\log_2 3)L^2/2+O(L)\longrightarrow-\infty.
\]

Thus this terminal repair cannot pay. The exact bit-length margins
at L=2,4,8,16,32,64 are -1,-8,-24,-89,-327,-1257. A nonconstant
terminal auxiliary remains possible; it must overcome this full
denominator cost, not merely extend the formal contact.

## Canonical simultaneous approximation

The parity identities are
p_(2m)=2m^2+12m and p_(2m+1)=2m^2+14m+6+tau(m). With Q=q^2
and z=4q^12 they give

\[
\mathcal S=\Theta(Q,z)+q^6(1+q)\Theta(Q,Qz)
                    +q^6(1-q)F(Q,Qz).
\]

The canonical type-II test uses one polynomial B of degree 3k and
three numerator polynomials of degree n, matching each series through
degree n+k. Every rational denominator is cleared before the original
bank pullback; the evaluated integer gcd, including its even part, is
then divided. The resulting exact margins are

| k | n=3k | n=6k |
|---|---:|---:|
| 1 | -18 | -32 |
| 2 | -84 | -184 |
| 3 | -239 | -437 |
| 4 | -501 | -880 |
| 6 | -1543 | -2225 |
| 8 | -3395 | -4807 |

Every row in the table has same-sign coordinates and is unpaid. The n=k
test degenerates to monomial solutions with opposite-sign evaluated
coordinates; their residual order is zero and norm bit length eight
after full primitive normalization. These are failures of the specified
returned forms, not an optimality theorem about simultaneous auxiliaries.

## Periodic transport needs all Hasse derivatives

Replace tau(j) by tau(j modulo P), P=2^R, and call the resulting source
S_P. The first changed depth is j=P, so the first changed source term
is j=P+1. The periodic exponent there is one smaller, and q-1 is
a binary unit. Later terms have larger valuations. Consequently

\[
E=v_2(\mathcal S-\mathcal S_P)=P^2/2+8P+7.
\]

For a primitive integer determinant polynomial D_n the exact transport is

\[
D_n(\mathcal S)=\sum_{k=0}^{\deg D_n}
 D_n^{[k]}(\mathcal S_P)(\mathcal S-\mathcal S_P)^k,
\]

where the bracketed derivative is the Hasse derivative. Complete
evaluations at stride h=P give:

| P | n | E | periodic V | true V | norm bits H | minimizing k |
|---|---|---:|---:|---:|---:|---:|
| 2 | 3 | 25 | 145 | 57 | 107 | 2 |
| 4 | 4 | 47 | 520 | 148 | 494 | 3 |
| 4 | 8 | 47 | 3504 | 336 | 3413 | 7 |
| 8 | 6 | 103 | 3680 | 522 | 4349 | 5 |

At (P,n)=(2,3), the Hasse valuations are (145,61,7,0), so the
transported term orders are (145,86,57,75). The unique minimum 57
proves the actual loss. At (4,8), the valuations are
(3504,2422,1580,955,520,238,76,7,0), again with a unique minimum
after adding kE. Every row in the table has a unique minimum; no
no-cancellation heuristic is used.

This refutes a transfer based only on a high value and first derivative
for these polynomials. It does not contradict L3001's different
hypotheses. A repair needs simultaneous higher-jet control at the paid
height. The observed formula true V=(n-1)E+7 is not asserted cofinally.

All finite statements above are reproduced by the
[evidence driver](evidence/_index.md). Formal source identities, their
real values and their binary values remain distinct from a positive
integer realization.
