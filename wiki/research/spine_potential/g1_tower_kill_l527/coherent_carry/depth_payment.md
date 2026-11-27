---
name: research/spine_potential/g1_tower_kill_l527/coherent_carry/depth_payment
desc: Complete-word accumulated-depth payment through a finite actual-orbit potential, with exact endpoint prices and an open original-source bound.
tags: []
sources: []
created: 2026-10-29T19:37:44Z
updated: 2026-10-29T21:40:10Z
---

# research/spine_potential/g1_tower_kill_l527/coherent_carry/depth_payment

***

The target is
[[theory/spine_potential/L527_g1_tower_kill/_index|L527's exclusion of divergent positive integer H1 orbits]].
The [native carry sketch](_index.md) retains one original positive odd
integer $M<2^B$, every shallow letter, and
$2^N x_N=3^{S_N}M+T_N$. Source lifts stabilize after the original
height. This reduction does not prohibit a useful potential: an
equivalent description can still expose strict inequalities using
positivity and integrality. No general impossibility theorem for
potentials follows from zero-lift stabilization.

## Whole argument

Write $d_n=v_2(x_n+1)$ and $D(N)=\sum_{n<N}d_n$.
[[theory/g1_tower/coherent_carry/L12610_h1_depth_average/_index|L12610 proves that H1 forces unbounded average accumulated depth]]
along the ends of complete pd odd runs. It pays the full intervening
gaps using their positive first-zero envelopes; an arbitrary unfinished
gap need not have the same lower bound.

For the actual complete continuation from any positive integer $x$, set

$$
W(x)=\max_{h\ge0}\bigl(D_x(h)-2h-S_x(h)^2\bigr). \tag{1}
$$

[[theory/g1_tower/coherent_carry/L12612_actual_word_phase/_index|L12612 proves finiteness, a height bound, and exact changed-cell identities]]:
if $x<2^b$, then

$$
0\le W(x)\le\frac38\max(b-7/3,0)^2\le\frac38b^2. \tag{2}
$$

Testing through $2b$ odd letters is exhaustive. A nonzero earliest
maximizing horizon $\ell$ actually satisfies $\ell\le2b-5$.
These are evaluation bounds for the one fixed functional, not a license
to charge a new source height at each endpoint. At the original source,
$W(M)\le3B^2/8$ is paid once.

For the earliest maximizing continuation of $Tx_n$, let its horizon,
odd count and depth sum be $h_n,s_n,F_n$. Define

$$
\sigma_n=d_n+F_n-2(h_n+1)-(s_n+w_n)^2-W(x_n)\le0.
$$

For odd $x_n$ put $q_n=s_n+1$. The exact changes are

$$
W(x_{n+1})-W(x_n)=2-d_n+2q_n-1+\sigma_n
\quad(x_n\text{ odd}), \tag{3}
$$

$$
W(x_{n+1})-W(x_n)=2+\sigma_n,\qquad
W(x_n)=\max(0,W(x_{n+1})-2)
\quad(x_n\text{ even}). \tag{4}
$$

Thus the even addition defect of [virtual phase energies](phase_repairs.md)
is removed exactly. What remains is the signed odd bill, including all
changed-cell losses:

$$
\mathcal B(N)=
\sum_{\substack{n<N\\w_n=1}}(2q_n-1+\sigma_n)
+\sum_{\substack{n<N\\w_n=0}}\sigma_n
=W(x_N)-W(M)+D(N)-2N. \tag{5}
$$

**[GAP 1]** Prove $\mathcal B(N)\le G(B)+C_0N$ with fixed finite
$C_0$ and a finite function $G$, on all prefixes of one unchanged
source, or on sufficient H1 prefixes. The universal formulation is
[[theory/g1_tower/coherent_carry/L12613_original_height_odd_bill/_index|L12613]].
Equations (2) and (5) would imply a bounded depth average, contradicting
L12610 and proving L527. The particularly concrete test uses
$C_0=0$, $G(B)=B(B+1)/2$. It remains open. Its truth is not inferred
from finite passing samples. The sufficient estimate may be stronger
than L527; no strict weakening or independent keystone confirmation is
claimed.

## Complete pd cells require a boundary reserve

These exact countercells use the same original $M=5673$, $B=13$ and
start at clock 28, after source stabilization. Their endpoints are pd
run heads, separated by one, two and three consecutive pd blocks.
Here $K$ is complete length, $S$ odd count and $A$ complete carry.

| Blocks | Clocks | States | K | S | A | Change in W | Depth sum | Excess over 2K |
|---|---|---|---:|---:|---:|---:|---:|---:|
| 1 | 28 to 44 | 8191 to 597871 | 16 | 14 | 4774777 | -21 | 92 | 39 |
| 2 | 28 to 49 | 8191 to 1513363 | 21 | 18 | 391016777 | -22 | 102 | 38 |
| 3 | 28 to 53 | 8191 to 851267 | 25 | 20 | 3529636753 | -22 | 105 | 33 |

Their words are respectively

```text
1111111111111010
111111111111101011110
1111111111111010111101100
```

Each satisfies $2^Kx_{\rm end}=3^Sx_{\rm start}+A$ exactly. They
refute an unpaid local rate-two estimate, including two or three pd
blocks of quotient memory. They do not refute the cumulative bound
with an original-source reserve or an eventual large-depth restriction.

There is also a symbolic obstruction to every constant local rate over
a complete initial odd run. Start at $x=2^d-1$. Its first $d$ steps
contribute $d(d+1)/2$. From (2) and nonnegativity,

$$
W(T^dx)-W(x)+\frac{d(d+1)}2-Cd
\ge\frac{d^2}8+(1/2-C)d.
$$

For each fixed $C$ this is positive for large $d$. The even endpoint
is not being called pd, and this family does not assert source-lift
stabilization at its initial clock. The table provides the separate
stabilized pd examples. A fixed original-height boundary is essential.

## Endpoint geometry and the exact unpaid term

On one original orbit put $A(n)=D(n)-2n$. Let $P_n$ be the absolute
earliest maximizing endpoint of (1) started at $x_n$, and put
$Q_n=S(P_n)-S(n)$. Then

$$
W(x_n)=A(P_n)-A(n)-Q_n^2,\qquad P_{n+1}\ge P_n, \tag{6}
$$

$$
\mathcal B(N)=A(P_N)-A(P_0)+Q_0^2-Q_N^2. \tag{7}
$$

Monotonicity follows from a monotone tilt of the endpoint score when
the odd-count center advances. It does not pay the endpoint refresh.
The initial maximum only gives

$$
A(P_N)\le W(M)+(S(N)+Q_N)^2,
\qquad \mathcal B(N)\le S(N)^2+2S(N)Q_N. \tag{8}
$$

Both terms in the last bound can grow. Repeatedly charging them to
the current height would abandon the one original $B$.

If $P_n>n$, let $t=P_n-1$ be its last odd clock and let $a$ be the
number of even letters since the previous odd letter in that
continuation. Marginal optimality forces
$h=d_t\ge2Q_n+2a+1$. Its **complete original-source cell** is

$$
2^{t+h}\mid3^{S_t}M+T_t+2^t. \tag{9}
$$

All these contacts use the same $M$ and the complete carries $T_t$.
A single contact's archimedean bound recovers only current height,
or an expression involving the unbounded $\log\mu_n$ on a divergent
orbit. The [source-payment analysis](source_payment.md) proves
that the universal bill is equivalent to bounded accumulated depth
and a fresh-depth second-moment estimate, with changed constants.
It also separates source-eliminating word identities from genuine
source-height divisibility tests.

The [periodic-defect repair](periodic_defects.md) pays two regular
H1 test words, but its changed-block potential has quadratic local
switches. These can occur at genuine pd heads after the original
height. The [odd-quotient repair](quotient_payment.md) retains the
normalization denominator and primitive content; its separate
height floors still admit a formal H1 ramp with arbitrary block
memory. None supplies the cumulative joint estimate in (7).
The exact unknown input is a signed switching bound using the
same actual integer $M$, with a single $G(B)$ and constant clock
cost. No actual integer counterexample to that input is known here.

## A tested relaxation that does fail

[[theory/g1_tower/coherent_carry/L12614_relaxed_depth_payment/_index|L12614 refutes closing (5) from the state-eliminated height bounds alone]].
The formal word $\prod_{j\ge1}1^{\lceil\log_2(j+1)\rceil}0$ is H1,
has finite tail potentials, obeys both odd expansion and even
contraction bounds with a fixed formal $B=3$, and has $W_0=0$.
Its depth average diverges, so no finite linear payment holds.
Already at $N=103$, its rate-two excess is $7>6$.

It is not an integer example: its prefix 1011 has least source residue
9 modulo 16, outside the claimed source interval $1\le M<8$.
The repeated-defect argument excludes this particular formal word
as an integer itinerary. A different formal H1 ramp passes the
stronger separate defect floors, including primitive normalization.
These scoped obstructions do not exclude all refinements of the
actual-word potential or all source-aware certificates.

## Controls and evidence

The [native controls](_index.md#controls) retain the $3x-1$ and $5x+1$
cycles, the rational $-1/11$ source, and the source-seven zero. The
finite maximum argument here uses positive integer $x+1\ge2^d$ and
the specific odd multiplier $3/2$. For $5x+1$ this multiplier bound
fails. A different quadratic penalty can still make an analogous
potential finite; finiteness alone excludes no orbit. Both control
cycles have bounded native depths and fail H1. The rational source
has a depth-two unit $3/11<1$ and lacks the integer height inequality.

The source-seven coordinate remains the unchanged original $M$:
the four unit forms in the native sketch have signed combination
$9(M-7)/4096$. No argument divides by this expression at seven.

The [[research/spine_potential/g1_tower_kill_l527/coherent_carry/evidence/_index|retained exact checker]]
evaluates finite maxima with proved cutoffs, reconstructs complete
affine words and full-future pd flags for the named countercells,
and tests endpoint/contact accounting. It does not prove GAP 1.
