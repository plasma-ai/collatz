---
name: theory/models_computation/tao_power_rate/L1158_partial_conductor_countermodel
title: "L1158: partial conductor data do not force exponential white-point decay"
desc: "Separated integer-realizable triangles with a common conductor n^(9/10) pass every fixed-count budget but have subexponential white-point weight."
tags: []
sources: []
id: "L1158"
statement: "For each fixed dyadic epsilon=2^(-kappa) with integer kappa>=7, along n=t^30 for even t tending to infinity there are R=Theta(n^(1/3)) separated triangles of the form and sizes in the proof, all tops below 2n, satisfying every fixed-count size budget even after left clipping. Each corner is individually maximal for a primitive frequency modulo 3^n; these frequencies agree modulo 3^T, T=t^27, but the corner conditions are incompatible modulo 3^(T+1). For their union as a model black set, an actual possible Pascal word has R=o(n) stopped entries with total remaining depth (2-o(1))n, while E[2^(-W_model)]>=exp(-o(n))."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-24T13:04:26Z"
updated: 2026-10-24T13:14:24Z
---

# L1158: partial conductor data do not force exponential white-point decay

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L1158_partial_conductor_countermodel/_proof|_proof]]: Separated integer-realizable triangles with a common conductor n^(9/10) pass every fixed-count budget but have subexponential white-point weight.

[[theory/models_computation/tao_power_rate/L1158_partial_conductor_countermodel/evidence/_index|evidence/]]: Symbolic parameter inequalities and four individually maximal integer corners with incompatible higher digits.

***

## Statement and scope

Fix $\epsilon=2^{-\kappa}$ with integer $\kappa\geq7$.
Along $n=t^{30}$ for even integers $t\to\infty$, there are finite collections
of triangles

$$\Delta_i=\{(j,y):j\geq j_i,\ y\leq l_i,\
(j-j_i)\log9+(l_i-y)\log2\leq s_i\}$$

with the following properties. Put
$L=t^{20},M=t^{18},T=t^{27},J=n/2,d=4L+2M$.

1. The number of triangles is $R=\Theta(n/L)=\Theta(n^{1/3})=o(n)$.
   Their tops are below $2n$, they are vertically separated by at least
   $2M-1$, and they lie at distance at least $T/2$ from the right boundary
   for all sufficiently large $t$.
2. Each top has conductor $N_i=n-2j_i+2\geq2T$ and an odd numerator
   $\rho_i$ prime to three, with
   $s_i=N_i\log3-\log\rho_i+\log\epsilon$ and
   $d\log2\leq s_i<(d+1)\log2$.
   Each corner is individually a maximal black corner for some primitive
   frequency at global level $n$.
3. Those frequencies all agree modulo $3^T$. Their corner constraints
   disagree modulo $3^{T+1}$, so no single frequency realizes the
   collection.
4. Every fixed number $r$ of triangles satisfies
   $\sum s_i\leq(\min N_i)\log3$ for all sufficiently large $t$.
   This remains true for nonempty pieces after clipping at any new left
   boundary, with their clipped conductors and sizes.
5. Declare the union of these triangles to be a **model** black set and
   use the usual Pascal marked walk and stopped exploration. A possible
   word has $R$ entries with remaining-depth sum $(2-o(1))n$.
   Moreover
   $\mathbb E[2^{-W_n^{\rm model}}]\geq\exp(-o(n))$.

This is a countermodel to deriving the desired sparse budget or exponential
white-point bound from only the listed geometric, fixed-count, individual
integer-corner, and partial-conductor inputs. It is **not** a counterexample
to the actual-frequency sparse-chain statement or to Syracuse mixing.
Full common-frequency compatibility excludes it.

## Standing and verification

**Proved, author-recorded (tier 0).**
The [[theory/models_computation/tao_power_rate/L1158_partial_conductor_countermodel/_proof|proof]]
constructs the family and shows that failure of exponential decay occurs
on a typical-walk event of probability tending to one, not just one rare word.

From the repository root:

    uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L1158_partial_conductor_countermodel/evidence/main.py

Exact checks verify parameter inequalities at six values of $t$ without
constructing huge powers, and four individually realizable integer corners
at $n=20000$, agreeing through conductor 2000 and incompatible at 2001.
These are illustrations, not the proof of the asymptotic statement.
No independent review or Lean proof is retained.

## Roadmap

No mathematical obligation remains for this countermodel at author standing.
A repair must use common-frequency compatibility beyond the retained
conductor, uniformly as the entry count grows.
The [[research/models_computation/tao_power_rate/_index|density sketch]]
keeps that arithmetic input open.
