---
name: theory/g2_divergence/L14367_arc_energy_of_finite_misses
desc: |
  If one positive start never reaches one, the Fourier energy
  of starts missing one by a common deadline grows on every
  fixed open arc. The lower bound holds from three times the
  binary logarithm of the scale, with no upper limit on the
  deadline. It gives a sufficient test for convergence.
tags: []
sources: []
id: L14367
statement: |
  For the positive shortcut T(2x)=x, T(2x+1)=3x+2 let tau(n)
  be the first date at one, infinite on a miss. For a fixed
  nonempty open arc I in R/Z and positive integers N,h, let
  E(N,h) be the integral over I with respect to dt of the
  squared modulus of the sum of exp(2 pi i n t) over integers
  N<=n<2N with tau(n)>h. If some positive start never hits one,
  then for every such I and all sufficiently large N, uniformly
  for all integers h>=ceil(3 log_2 N), E(N,h) is bounded below
  by a positive constant times log N, and using the two-sided
  measure of L328 by a positive constant times N^(10/143).
  The constants may depend only on I. The threshold may also
  depend on the missed start. [map: shortcut T]
status: proved
tier: 0
depends_on: [L328]
created: 2026-12-23T00:44:28Z
updated: 2026-12-23T01:03:31Z
---

# theory/g2_divergence/L14367_arc_energy_of_finite_misses

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14367_arc_energy_of_finite_misses/_proof|_proof]]: A smooth cutoff gives a finite prediction rule. Six comparisons
per residue balance the unequal times to a common site. Two
inverse trees then force a lower bound on rotation disagreement.

***

**One permanent miss forces Fourier energy on every fixed open
arc at every sufficiently late common deadline.**

## Statement

Use $T(2x)=x$, $T(2x+1)=3x+2$ on positive integers. Let
$\tau(n)=\inf\{j\ge0:T^j n=1\}$, with $\inf\varnothing=\infty$.
For a nonempty open arc $I\subset\mathbb R/\mathbb Z$ put
$$
 E_{I,h}(N)=\int_I
 \left|\sum_{\substack{N\le n<2N\\ \tau(n)>h}}
       \exp(2\pi i n t)\right|^2\,dt ,
$$
where the full circle has measure one.

Suppose some fixed positive start never reaches one. For every
fixed $I$ and all sufficiently large integers $N$, simultaneously
for every integer $h\ge\lceil3\log_2 N\rceil$,
$$
 E_{I,h}(N)\gg_I N^{10/143}.
$$
This uses the two-sided irrationality measure of L328. With
integer separation alone the bound is $\gg_I\log N$. In both
cases the threshold for $N$ can also depend on the missed start.

## What it says

The deadline may be chosen after comparing the energies for the
whole block. A deadline changes the labels of some starts that
eventually hit one. Comparing six families of starts with a common
continuation gives inequalities in one direction. Counting the
incoming comparisons turns them into equalities outside a small set.

## What it does not give

The argument gives no upper bound of smaller order under convergence
at a prescribed finite deadline. The arc must be fixed. For example,
an arc of length $N^{-3}$ always gives energy at most $1/N$.

## What was on file and what is new

L14055 studies weighted squares of differences of truncated hitting
times. L13875 compares pairs of unequal endpoints. L14304 through
L14306 analyze Fourier coefficients of the parity sign at one date
on a full binary period. Here the coefficients of the polynomial
record failure to hit one through the deadline, and the lower bound
holds on every integer block $[N,2N)$ at large scales.

For comparison, [[../library/borichev_et_al_2017_spectra_stationary_processes_z/lemma_3|the spectral prediction lemma]]
assumes a restriction on the support of the spectrum. The proof
below derives a local prediction rule with an exceptional count
controlled by the integral over $I$.

**The search behind "new".** A search on 2026-12-23 of the ledger,
theory, research and library cards included “arc energy”, “fixed
open arc”, “deadline miss”, “10/143” and Fourier estimates for
misses. This compares the corpus only. No external literature
search was made.

## Standing

Author-recorded at tier 0. The statement and argument come from
working notes on finite deadlines and Fourier prediction. Two
Astra readers independent of the writers and the card author
checked the argument by derivation and by challenge. The card
author derived the proof here from the stated measure. No
independent verification record is filed.

**Dependency roles.** [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]]
supplies the bound for rational approximation to $\log_2 3$ in
the last step only. Its tier 1 covers the derivation from the
published input. That measure is used as stated. The logarithmic
bound uses no other claim.

## How to verify

In the [[theory/g2_divergence/L14367_arc_energy_of_finite_misses/_proof|proof of the arc bounds]],
check the time difference to the common site, the incoming count
when $9\mid q$, and the spacing of the translates in the last
integral. Both the total length and the number of exceptional
intervals enter the sample count.

## Roadmap

For instance, at $I=(1/4,1/3)$ and $h=\lceil8\log_2 N\rceil$,
a zero lower limit of $N^{-10/143}E_{I,h}(N)$ would imply that
every positive start reaches one. The proof supplies no such
cancellation estimate.
