---
name: theory/models_computation/tao_power_rate/L13794_progression_forgetting_time
desc: |
  The joint law of the odd count and shortcut endpoint
  loses the initial residue class at a sharp time. The
  conclusion holds on every translated interval for odd
  moduli supported on a fixed finite set of primes.
tags: []
sources: []
id: L13794
statement: |
  Put nu=1-(log_2 3)/2 and N=log_2 X. Fix 0<beta<1, eta>0
  and a finite set of odd primes. Take integers uniformly
  in (v,v+X] with v>=0, and separately in the same interval
  in any class mod q, where q<=X^beta has its prime factors
  in this set. Write J_p for the number of odd departures
  in p shortcut steps. The sum of the absolute mass differences
  for (J_p,T^p) tends uniformly to zero if
  p>=(log_2 q)/nu+eta N. It tends to two, even for the
  endpoint alone, if p<=(log_2 q)/nu-eta N. Both conclusions
  hold also when both experiments use only odd starts.
  For 0<gamma<1-beta and any |f|<=1 with f(Tx)=f(x)
  above X^gamma the two means agree up to o(1). On fixed
  proportional intervals a bounded f with ordinary mean
  and finitely many exceptions to invariance has this same
  limiting mean uniformly in classes mod 2^d q<=X^beta.
  Assume the finite-place rational Subspace Theorem.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13744]
created: 2026-12-12T11:31:45Z
updated: 2026-12-12T11:31:45Z
---

# theory/models_computation/tao_power_rate/L13794_progression_forgetting_time

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13794_progression_forgetting_time/_proof|_proof]]: Short observations of low bits have a product law in the
  limit. A pair absorption bound makes the odd counts insensitive
  to most of these observations. This gives the joint law of
  the count and the endpoint past the time predicted by size.

***

**One observes the exact integer endpoint and the number of
odd steps used to reach it. For $q=3^e$, each prescribed
ternary digit of the start costs about $7.64$ shortcut steps
before these observations lose the information.**

## Statement

Let $T(x)=x/2$ for even $x$ and $T(x)=(3x+1)/2$ for odd $x$.
Write $J_p(x)$ for the number of odd terms among
$x,\ldots,T^{p-1}x$. Put
$$
 \theta=\log_2 3,\qquad \nu=1-\theta/2,\qquad N=\log_2 X .
$$
Fix $0<\beta<1$, $\eta>0$ and a finite set of odd primes.
Use any positive $q\le X^\beta$ supported on these primes.
Compare a uniform integer in $(v,v+X]$, $v\ge0$, with a
uniform integer in this interval in any one class modulo $q$.

Write $D_p$ for the sum of absolute differences of the masses
of $(J_p(x),T^p x)$ under these two laws, twice their total
variation distance. Uniformly in $v,q$, the class and the
integer $p\ge0$, as $X\to\infty$,
$$
 \begin{aligned}
 p\ge (\log_2 q)/\nu+\eta N&\ \Longrightarrow\ D_p\to0,\\
 p\le (\log_2 q)/\nu-\eta N&\ \Longrightarrow\ D_p\to2 .
 \end{aligned}                                                   \tag{1}
$$
The same conclusions hold for $T^p x$ alone. In both cases
one can restrict both samples to odd inputs. There is no
upper limit on $p$ in the first line.

The two means of any $|f|\le1$ with $f(Tx)=f(x)$ for
$x>X^\gamma$ agree up to $o(1)$, uniformly also in $f$,
for any fixed $0<\gamma<1-\beta$. Finally let $f$ be a fixed
bounded function with ordinary mean $\mu$ and only finitely
many exceptions to $f(Tx)=f(x)$. For any fixed $0\le c_1<c_2$
its mean on integers in $(c_1 X,c_2 X]$ in a prescribed class
modulo $2^d q$ tends to $\mu$, uniformly when $2^d q\le X^\beta$.

## Why the time occurs

With $J_p$ near $p/2$, a change in the initial position by
$q$ changes the linear part of the endpoint by about
$q2^{-\nu p}$. Above the threshold this is small. To use
this fact one must control which odd count is selected and
the errors accumulated at each rounding. Below the threshold
the prescribed sample has too few points to cover the
ordinary endpoints with appreciable probability.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13793_extra_ternary_digits/_index|L13793]]
compares odd trajectories and total halvings at a time when
most starts still have enough independent low bits for the
whole calculation. Here the time may greatly exceed the
number of low bits available even in the unrestricted
sample. The conclusion covers every fixed $\beta<1$.

**The search behind the comparison.** Searches of the ledger,
theory, research and library covered forgetting of initial
classes, uniformity on progressions and sharp separation.
This comparison is confined to that corpus.

## Standing

Proved, tier 0, recorded by Plasma AI.

**Dependency roles.** Part (b1) of
[[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_proof|L13744]]
gives two absorption estimates for a pair driven by fair bits.
We use only this part. The
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
bounds the spacing of short lists of frequencies. Each
application uses fixed dimension and fixed forms. The
library checked the statement against the page image and
imports the classical theorem. These inputs enter both
sides of (1). The resulting limits are ineffective.

**Scope.** An invariant set with an ordinary density has the
same density in all the indicated proportional samples.
This gives no value for the density. In particular it does
not decide whether every positive integer reaches one.

## How to verify

Check the partitions used for rounding, the order of limits
in the projection argument and equality of both adjusted
counts at absorption. For the lower bound check the size of
the support before taking the union over the last grid.

## Roadmap

- [x] Locate the separation time at fixed proportional margins.
- [x] Compare means on progressions with a prescribed binary part.
- [ ] Independent adversarial verification for tier 1.
- [ ] Determine the transition inside the proportional margins.
