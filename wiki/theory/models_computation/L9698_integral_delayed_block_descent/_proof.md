---
name: theory/models_computation/L9698_integral_delayed_block_descent/_proof
title: "Proof of L9698"
desc: "Three affine identities induct over arbitrary short-gap chains, and exact production bounds certify an ordinary same-type descent."
tags: []
sources: []
created: 2026-10-28T13:45:00Z
updated: 2026-10-28T13:45:00Z
---

# Proof of L9698

Words are read left to right. For a positive exponent word $w$ write

$$
F_w(x)=\frac{3^{|w|}x+N_w}{2^{E(w)}},\qquad
N_w=\sum_{j=0}^{|w|-1}3^{|w|-1-j}2^{A_j},\qquad
A_j=\sum_{i=1}^j a_i.
$$

Thus $F_{uv}=F_v\circ F_u$. Throughout this proof
$A=(1,2)$ and $B=(1,2,4)$.

## Integral cut values

By [[theory/models_computation/L9697_neighbor_predecessor_obstruction/_index|L9697's ordinary cut calculation]],
every A/B cut is $x=48w-5$, where $w$ is a positive integer.
An A input has $8\mid w$; a B input has $w\equiv47\pmod{128}$.
Consequently

$$
H(x)=\frac{23x-5}{24}=46w-5
$$

is positive odd at every cut. This is the step that uses an actual
ordinary source, rather than a rational word or a congruence cylinder alone.

We use the following elementary endpoint fact. If a positive word sends
a positive odd integer to a positive odd integer as an affine map, its
intermediate phases are positive odd integers with exactly its prescribed
native valuations. A prefix expression has denominator supported on two.
Solving backward from the final integer gives a denominator supported on
three. Hence every intermediate phase is an integer. The next equation
$3x_j+1=2^{a_{j+1}}x_{j+1}$ makes $x_j$ odd, and the odd final phase
then gives the exact valuations. Positivity follows from forward composition.

## The unbounded dictionary

Put

$$
P=(3,2,1,1,1),\quad R=(5,2,1,1,1),\quad T=(3,2),\quad
L=BA,\quad G_0=BA^2.
$$

Direct composition gives

$$
I=F_P\circ H=\frac{1863x+6835}{2048},\qquad
F_AH=HF_A,\qquad F_RI=IF_L,\qquad F_TI=HF_{G_0}.
$$

Therefore, for every integer $k\geq0$,

$$
F_TF_R^kF_PH=HF_{G_0}F_L^k=HF_{G_k},
\qquad G_k=(BA)^kBA^2.
$$

For the additional compatible block

$$
C=BBAB,\qquad V=(3,2,1,1,2,1,1,3,4,1,5),
$$

direct composition gives $F_VH=HF_C$. Both types are $(11,24)$.
Each G row also preserves length and exponent sum:
both are $(5k+7,10k+13)$. The A row preserves $(2,3)$.
All these identities use the same H at both cuts, so they glue around
every cyclic partition specified in the statement. The endpoint fact
proves ordinary positive native realization of every output block.

## Complete height bounds

At a cut $x=48w-5$, the complete A-block source and target production
maxima are respectively

$$
216w-20,\qquad207w-20.
$$

Every G block begins with B, whose second production is $216w-20$.
For the target P block the complete maximum is $138w-14$ for $w\geq1$,
and its endpoint is

$$
I(x)=\frac{5589w-155}{128}.
$$

The map $F_R(z)=(243z+3377)/1024$ has fixed point
$f=3377/781=307/71$. For $w\geq1$, $I(x)>f$.
Every subsequent R input stays above f and decreases. Each production
of R or T at input $z\geq f$ is at most $3z+1$.
These are affine inequalities: comparison of their slopes and their
values at f checks the entire half-line. Thus the full target G maximum
is bounded by

$$
\max\left(138w-14,\frac{16767w-337}{128}\right).
$$

The first expression dominates for $w\geq2$. At an ordinary B input
$w\geq47$, so the target maximum is exactly $138w-14$, strictly below
the displayed source production $216w-20$. The estimate is uniform
in k, including arbitrarily many R blocks.

For C, all eleven target productions are bounded by

$$
\frac{150903w+679}{1024}\qquad(w\geq1).
$$

The bound is attained by one target production. It is strictly below
the source's first B peak because

$$
216w-20-\frac{150903w+679}{1024}
=\frac{70281w-21159}{1024}>0.
$$

Every halving lies below its positive unhalved production. Every target
block therefore has complete maximum strictly below an actual source
production in that block. Taking the finite maximum proves strict descent
for the whole cycle, with no discarded intermediate phases.

## Nonterminality and the no-adjacency corollary

The type is unchanged. A terminal repetition has $E=2n$, whereas the
constructed target has $E<2n$, so it is nonterminal.

For an A/B word with u copies of A and v copies of B,
$n=2u+3v$ and $E=3u+7v$. Hence $E<2n$ gives $u>v$.
If $v=0$, the A rows suffice (a positive closed source of this form
is in fact impossible). If $v>0$ and there is no BB, every cyclic
gap between consecutive B blocks contains at least one A, and some
gap contains at least two. Group each chain of one-A gaps up to the
next longer gap into $(BA)^kBA^2$, leaving the extra A blocks alone.
This gives the required cyclic partition.

A globally least-whole-height hypothetical nonterminal ordinary cycle
cannot have such a partition, since the constructed smaller cycle is
ordinary and nonterminal. Descent alone does not assert that an arbitrary
cycle in this language could not descend to a cycle in another language.
