---
name: terras_1976_stopping_time_problem/theorems_1_11_and_1_17
desc: |
  Terras Theorems 1.11 and 1.17: the below-start stopping-time tail has
  a natural-density limit at every positive integer k, equal to the
  auxiliary coefficient-stopping tail, and tends monotonically to zero.
tags: []
sources: []
created: 2026-09-11T01:29:51Z
updated: 2026-10-07T19:43:11Z
---

# terras_1976_stopping_time_problem/theorems_1_11_and_1_17

***

**Source.** Riho Terras, *A stopping time problem on the positive integers*,
Acta Arith. 30 (1976), 241-252. Theorem 1.11, including equation (5), is on
printed p. 244, with its proof continuing on p. 245: PDF page 3, left and
right halves. Theorem 1.17 is on p. 246, with its proof continuing on p. 247:
PDF page 4, left and right halves of the
[held source](terras_1976_stopping_time_problem.pdf).

**Read status: claims checked.** The author checked the stated clauses and
needed definitions against page images. In [[terras_1976_stopping_time_problem/evidence/verify/source_fidelity/_index|the separate source-fidelity review]],
a separately commissioned reader found no required source-fidelity correction
to the frozen extraction. The proof pointers below are locations only; source
proofs and consumer standing were not audited.

## Definitions and tail convention

The map is the shortcut map T(n) = n/2 for even n and (3n + 1)/2 for odd n,
on N = {0, 1, 2, ...}. **Definition 0.1**, printed p. 241 (PDF page 1, right
half), defines chi(n) as the least positive integer k for which T^k(n) < n,
and as infinity if no such k exists. The source explicitly notes that
chi(0) = chi(1) = infinity. This is below-start stopping time, not total
stopping time to 1.

Section 1 and **Theorem 1.1** on p. 242 define

\[
X_i(n)=X(T^i(n)),\qquad
S_k(n)=\sum_{i=0}^{k-1}X_i(n),\qquad
\lambda_k(n)=2^{-k}3^{S_k(n)},
\]

where X is the oddness indicator. **Definition 1.5**, p. 243 (PDF page 2,
right half), defines tau(n) as the least positive k such that
lambda_k(n) < 1, and as infinity when no finite such k exists.

**Definition 1.10**, p. 244, defines the mass at a finite positive integer k
by

\[
\mathbb P[\tau=k]=2^{-k}
\#\{n\in[1,2^k]\cap\mathbb Z:\tau(n)=k\},
\]

with cumulative probabilities given by the corresponding sums. In this
paper F(k) denotes the survival tail with the inequality chi(n) >= k, not
the cumulative function with chi(n) <= k.

## Theorem 1.11

For each positive integer k, the following limit exists and equals
P[tau >= k]:

\[
F(k)=\lim_{m\to\infty}\frac1m
\#\{n\in N:n\le m,\ \chi(n)\ge k\}
=\mathbb P[\tau\ge k].
\]

This is equation (5) on p. 244. Equation (6) on p. 245 supplies the finite
residue count for the tail on its right:

\[
\mathbb P[\tau\ge k]=2^{-k}
\#\{n\in[1,2^k]\cap\mathbb Z:
\lambda_i(n)>1\text{ for }1\le i\le k-1\}.
\]

The condition is empty when k = 1. The strict signs and the last index k - 1
are those printed in equation (6).

## Theorem 1.17

The sequence F(k) converges monotonically to 0.

Together these give the paper's density-one finite-below-start-stopping
result. The print states lim F(k) = 0 at the end of the proof on p. 247;
p. 241 announces it after the principal result, the existence of the
distribution function F. The density-one reading is its immediate
consequence, since every n with infinite chi lies in each tail set
{chi >= k}, so the set of positive integers with finite chi has natural
density one. The print does not state
that density-one sentence itself. The limits are taken first in m for each
fixed k and then in k. The statements do not assert finite chi for every
positive integer, a bound uniform in the starting integer, or eventual
arrival at 1 for every integer.

## Proof pointer and dependencies

Theorem 1.11's proof on pp. 244-245 invokes the eventual agreement on a fixed
residue class stated in Theorem 1.9 (p. 244), together with periodicity. Its
use of tau does not assert pointwise equality tau(n) = chi(n) for all n.
The relevant coding statement is
[[terras_1976_stopping_time_problem/theorem_1_2|Theorem 1.2 and its finite-parity corollaries]].

The proof of Theorem 1.17 is on pp. 246-247. Its source machinery is the
modified-binomial sequence of Definitions 1.12-1.13, Theorem 1.14, and
Corollaries 1.15-1.16 on pp. 245-246; the proof uses a binomial bound and the
central limit theorem in equations (12)-(14). Those proof ingredients are
located here, not extracted or verified as additional results.

[[../wiki/theory/wall/wallb/d4_d5/L205_terras_instrument/_index|L205 cites this density-one conclusion for attribution while re-deriving its own certificate family]].
This source statement supplies no warrant for that claim's other multipliers,
its minus-sign map, or its infinite-time never-descend questions. The
[[../wiki/research/g2_divergence/b1/asymptotic_size_floor_l83/leads/ccchallenge_pipeline/_index|formalization-pipeline lead]]
cites this paper as navigation; this extraction makes no claim about external
formalization status or an imported formal artifact.
