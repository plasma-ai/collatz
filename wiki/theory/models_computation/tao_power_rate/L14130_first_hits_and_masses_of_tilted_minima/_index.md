---
name: theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima
desc: |
  The first hit of a fixed finite set and the site of the first
  tilted minimum have limiting laws in total variation. The
  latter gives each head mass of order 1/z and measures every
  invariant set. A finite target can be missed.
tags: []
sources: []
id: L14130
statement: |
  Use T(2x)=x and T(2x+1)=3x+2 on positive integers. Take x
  uniform on the integers in [1,X] for real X>=2. Times are
  nonnegative integers. Let t_Lambda(x) be the earliest time
  minimizing 2^(t/16) T^t x and put Lambda(x)=T^(t_Lambda(x)) x.
  A head is an odd positive integer z prime to 3
  with Lambda(z)=z. For each fixed finite set F of positive
  integers let Lambda_F(x) be the first site in F, or none if
  no visit occurs. As X tends to infinity through the reals
  the law of Lambda_F(x) converges in total variation to a
  probability varpi_F on F union {none}. The law of Lambda(x)
  converges in total variation to a probability varpi supported
  on the heads. There are absolute constants 0<c<=c' such that
  c/z<=varpi({z})<=c'/z for every head z. For every set B of
  positive integers with u in B iff T(u) in B for every u>=1,
  the natural density lim_{X->infinity} #(B intersect [1,X])/X
  exists and equals varpi(B). [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-20T04:42:23Z
updated: 2026-12-20T04:42:23Z
---

# theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_proof|_proof]]: Stop at the first fixed point of the label or an earlier
target. Average in the starting height. Count strict arrivals
for the lower mass bound and weight reverse gaps for the upper.

***

**The first tilted minimum selects a site whose limiting law
gives the natural density of every invariant set.**

## Statement

Use $T(2x)=x$, $T(2x+1)=3x+2$ on positive integers. Take $x$
uniform on the integers in $[1,X]$ for real $X\ge2$. Let
$t_\Lambda(x)$ be the earliest integer $t\ge0$ minimizing
$2^{t/16}T^tx$ and put $\Lambda(x)=T^{t_\Lambda(x)}x$.
A head is an odd positive integer $z$ prime to three with
$\Lambda(z)=z$.

For each fixed finite set $F$ of positive integers let
$\Lambda_F(x)$ record the first site in $F$, including a visit
at time zero. Give it the value $\mathrm{none}$ on a miss.
As $X\to\infty$ through the reals, the law of $\Lambda_F(x)$
converges in total variation to a probability $\varpi_F$ on
$F\cup\{\mathrm{none}\}$.

The law of $\Lambda(x)$ converges in total variation to a
probability $\varpi$ supported on the heads. There are absolute
constants $0<c\le c'$ such that
$$
                  c/z\le\varpi(\{z\})\le c'/z
                  \qquad\text{for every head }z.
$$
For every set $B$ of positive integers with
$u\in B\iff Tu\in B$ for all $u\ge1$,
$$
        d(B)=\lim_{X\to\infty}\frac{\#(B\cap[1,X])}{X}
            =\varpi(B).
$$

## What it says

An invariant set has the same membership at the start and at
the minimizing site. Its density is the sum of the masses of
its heads. For a finite target the limiting law also records
how often there is no visit.

## What it does not give

The reciprocal bounds concern the minimizing site. They give
no such upper bound on the density of all starts visiting a
given site. The result supplies no rate of convergence.

## What was on file and what is new

Searching the ledger for tilted minima, defects and first
targets gives L13778 for the penalty $2^{t/128}$. The penalty
here is $2^{t/16}$. L13806 and L13807 already cover the finite
target law. The first-site label can change under a step only
on $F$, so only finitely many dyadic intervals need a nonzero
quota. The paper derives both laws by stopping at one set.

## Standing

Proved, tier 0. This is `theorem_a_typical_orbit` (2) in
`paper/parts/front_matter/introduction.tex`. The
[proof](_proof.md) uses the paper's averaging and digit
estimates and its first-visit bound with modulus one.
The latter keeps the starting interval and a strict inequality
at every earlier site.

## How to verify

Check the exceptional set for the stopped label and the
uniform comparison of nearby real heights. For the lower bound
check disjointness of the arrival counts. For the upper bound
check the restriction on every initial list of reverse gaps
and the sum over all possible lengths.

## Roadmap

Both laws, the two mass bounds and the invariant-set identity are proved.
