---
name: theory/models_computation/tao_power_rate/L14134_first_visits_in_growing_residue_classes
desc: |
  Count first visits in a prescribed time window and starting
  interval, with a strict lower bound at every earlier step.
  The class modulus can grow almost as fast as the ratio X/y
  subject to fixed odd prime support and a parity condition.
tags: []
sources:
  - "J.-H. Evertse and R. G. Ferretti, A further improvement of the Quantitative Subspace Theorem (2013), equation (1.1)"
id: L14134
statement: |
  Use T(x)=x/2 on even positive integers and (3x+1)/2 on odd
  ones. Write J_j(x) for the number of odd T^i x with 0<=i<j
  and gamma=1-(log_2 3)/2. Assume the finite-place rational
  Subspace Theorem for the general class estimate. Fix
  0<alpha,epsilon<1, real u_1<u_2, K>=0 and a finite set S of
  odd primes. There are c_0>0 and R_0>1 depending only on these
  data. For every positive integer y prime to 3 and real X with
  R=X/y>=R_0 put L=log_2 R. Take any integers j>=0, q>=1 with
  all prime factors of q in S and m=2^j q<=R^(1-epsilon).
  For every class a mod m with |2J_j(a)-j|<=K sqrt(L), using
  any positive representative, at least c_0 R/m positive integers
  x in (alpha X,X] in this class first visit y at a finite
  integer time H=H(x)>=0 with u_1 sqrt(L)<H-L/gamma<u_2 sqrt(L) and
  T^i x>2^((H-i)/16)y for all integers 0<=i<H.
  The case m=1 needs no Subspace Theorem. [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-20T04:42:23Z
updated: 2026-12-20T04:42:23Z
---

# theory/models_computation/tao_power_rate/L14134_first_visits_in_growing_residue_classes

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14134_first_visits_in_growing_residue_classes/_proof|_proof]]: Select central odd counts by a rotation of bounded gaps.
Rounding the time down preserves enough room for the whole
modulus. The first visit makes the counts disjoint.

***

**One can prescribe the starting interval, the class and a window
for the first visit while keeping every earlier site strictly
above a growing multiple of the target.**

## Statement

Use $T(2x)=x$, $T(2x+1)=3x+2$ on the positive integers. Let
$J_j(x)$ count odd departures in the first $j$ steps, including
the departure at time zero when $j>0$. Put
$\theta=\log_2 3$ and $\gamma=1-\theta/2$. Use the finite-place
rational Subspace Theorem for general classes.

Fix $0<\alpha,\epsilon<1$, real $u_1<u_2$, $K\ge0$ and a finite
set $S$ of odd primes. There are $c_0>0$ and $R_0>1$ depending
only on these data. For any positive integer $y$ prime to three
and real $X$ with $R=X/y\ge R_0$ put $L=\log_2 R$. Take any
integers $j\ge0$, $q\ge1$ with all prime factors of $q$ in $S$.
Prescribe any class $a\bmod m$ satisfying
$$
 m=2^j q\le R^{1-\epsilon},\qquad |2J_j(a)-j|\le K\sqrt L ,
$$
where any positive representative gives the same count.
At least $c_0R/m$ positive integers $x$ satisfy
$$
 \alpha X<x\le X,\qquad x\equiv a\pmod m
$$
and first visit $y$ at a finite integer time $H=H(x)\ge0$ with
$$
 \begin{aligned}
 u_1\sqrt L&<H-L/\gamma<u_2\sqrt L,\\
 T^i x&>2^{(H-i)/16}y\qquad (0\le i<H).
 \end{aligned}
$$
The case $m=1$ is independent of the Subspace Theorem.

## What it says

Both the target and the class may change with $X$. Even targets
prime to three are allowed, as are powers of three in $q$
when $3\in S$.
The imbalance restriction concerns the parities determined by
the low $j$ bits of the class. It imposes no further restriction
when $j=0$.

## What it does not give

The count is a lower bound over the window. It gives no such
bound at each individual time, or for arbitrary odd prime
support. The proof gives no effective threshold in general.

## What was on file and what is new

L13814 counts odd starts and odd targets with exponent $1/128$
in the earlier height bound and moduli built from two and three.
L13795 gives explicit deadlines for odd starts in ternary classes
on the Syracuse and ordinary clocks. The comparison in
`sec:related_work` of `paper/parts/front_matter/related_work.tex`
also discusses the deductions from rStation paper 48, Lemma 7,
for small powers of two and three. The bound here keeps the
window and the exponent $1/16$ throughout the stated class range.

## Standing

Proved, tier 0. This is `theorem_b_densities` (3) of the
accompanying paper, `paper/parts/front_matter/introduction.tex`.
The [proof](_proof.md) derives the window and the uniform count
from the paper's estimate at a fixed time and odd count.

**Dependency roles.** The full `eng_first_visit_supply` controls
both the class and the interval for each count. Its comparison
of classes modulo odd integers uses the
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|finite-place Subspace Theorem (1.1)]]
over the rationals in fixed dimension, at infinity, two, three
and the primes of $S$. The library checked the statement.
The unrestricted count uses the direct estimate for words with
bounded odd counts in every suffix.

## How to verify

Check the image modulus $3^{J_j(a)}q$ after the fixed prefix.
In the [proof](_proof.md) check the change from $\epsilon$ to
$\epsilon/2$, the lower endpoint at $y=1$ and the disjointness
of the counts when $y$ lies on a cycle.

## Roadmap

The lower bound is proved throughout the stated range of classes.
