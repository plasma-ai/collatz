---
name: theory/models_computation/tao_power_rate/L14558_coalescence_metric_on_affine_maps
desc: |
  The constants for permanent failure of two affine starts to
  agree in site and adjusted odd count form a metric on the
  integer affine maps of slope a power of three. Right composition
  preserves it and one fair step gives linear relations.
  No distance between distinct maps is computed exactly.
tags: []
sources:
  - "David Leen, Exact rates in Collatz synchronization, version 1, Proposition 2.1, Lemmas 2.2-2.4 and Theorem 7.2"
  - "David Leen, Late synchronization and the geometry of Collatz families, version 1, Theorem 9.4 and Corollary 9.5"
id: L14558
statement: |
  Use T(2x)=x, T(2x+1)=3x+2 and let J_j(x) count the odd
  inputs T^i x for 0<=i<j. Let M be the monoid under
  composition of the maps alpha(x)=3^a x+I with integers
  a>=0 and I, written alpha=(a,I), deg(alpha)=a. For
  (a,I) different from (0,0) let L(a,I) be the constant L
  of L14311 for the pair u, 3^a u+I, and put L(0,0)=0.
  For alpha=(a,I), beta=(b,K) in M with a<=b put
  d(alpha,beta)=d(beta,alpha)=L(b-a,K-3^(b-a) I).
  (a) d is well defined and is a metric on M. On every
  finite subset S of M it is a nonnegative combination of
  cut semimetrics, the cut semimetric of a subset P of S
  being 1 on pairs with exactly one member in P and 0
  otherwise. Hence the sum over i,j of b_i b_j
  d(alpha_i,alpha_j) is at most 0 for reals b_i of sum 0
  and for integers b_i of sum 1.
  (b) d(alpha eta,beta eta)=d(alpha,beta) for every
  eta in M.
  (c) For u uniform modulo 2^m let sigma be the first j
  with T^j alpha(u)=T^j beta(u) and
  a+J_j(alpha(u))=b+J_j(beta(u)), infinity if none. For
  alpha different from beta, sqrt(m) Pr(sigma>m) tends to
  2 d(alpha,beta)/sqrt(pi).
  (d) d(alpha,beta)>=max(1,|a-b|) for alpha different
  from beta. With D_m as in L14311, L(a,I) is the
  nondecreasing limit of the fair means of |D_m|, and
  L(0,1)>=27/16.
  (e) L(a,I)=L(a,I/2)/2+L(a,(3I+1-3^a)/2)/2 for even I.
  For odd I, L(a,I)=L(a+1,(3I+1)/2)/2+L(a-1,(I-3^(a-1))/2)/2
  if a>=1, and L(0,I)=L(1,(3I+1)/2)/2+L(1,(1-3I)/2)/2.
  (f) For alpha different from beta the number of integers
  1<=n<=X with alpha(n),beta(n)>0 for which sigma is
  infinite at u=n is asymptotic to
  2 d(alpha,beta) sqrt(gamma/pi) X/sqrt(log_2 X), where
  gamma=1-(log_2 3)/2.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L14311, L14401]
created: 2026-12-24T07:08:48Z
updated: 2026-12-24T09:48:43Z
---

# theory/models_computation/tao_power_rate/L14558_coalescence_metric_on_affine_maps

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14558_coalescence_metric_on_affine_maps/_proof|_proof]]: Agreement of two pairs at one date gives agreement of the
third pair, so the failure probabilities are subadditive at
every date. A change of variable reduces each pair to one
pair of L14311, and one fair step gives the linear relations.

[[theory/models_computation/tao_power_rate/L14558_coalescence_metric_on_affine_maps/evidence/_index|evidence/]]: Complete enumeration of binary residues checks the triangle
property, the quotient pair, right composition and the
one-step relations at every date through 12, and the exact
mean gap of one pair at date 16. Seeded estimates of seven
constants are printed and not checked.

***

**The constants that govern how often two affine starts never
agree in site and adjusted odd count satisfy the triangle
inequality, so they measure a distance between affine maps.**

## Statement

On the integers let $T(2x)=x$, $T(2x+1)=3x+2$ and let $J_j(x)$
count the odd inputs $T^i x$ for $0\le i<j$. Let $M$ be the set
of maps $\alpha(x)=3^a x+I$ with integers $a\ge0$ and $I$. It is
a monoid under composition. Write $\alpha=(a,I)$ and
$\deg\alpha=a$. For $(a,I)\ne(0,0)$ let $L(a,I)$ be the constant
$L_{a,I}$ of
[[theory/models_computation/tao_power_rate/L14311_permanent_failure_of_counted_coalescence/_index|L14311]]
for the pair $u,\ 3^a u+I$, and put $L(0,0)=0$. For
$\alpha=(a,I)$ and $\beta=(b,K)$ with $a\le b$ put
$$
 d(\alpha,\beta)=d(\beta,\alpha)=L\bigl(b-a,\ K-3^{\,b-a}I\bigr).   \tag{1}
$$
The pair on the right is the map $\delta\in M$ with
$\beta=\delta\circ\alpha$. For $u$ uniform modulo $2^m$ let
$$
 \sigma_{\alpha,\beta}=\inf\{j\ge0:\ T^j\alpha(u)=T^j\beta(u),\
        a+J_j(\alpha(u))=b+J_j(\beta(u))\},
$$
with value $\infty$ if the set is empty. Put
$\gamma=1-(\log_2 3)/2$.

* **(a)** $d$ is well defined, and it is a metric on $M$. On
  every finite subset $S$ of $M$ it is a nonnegative combination
  of cut semimetrics $\delta_P$, $P\subseteq S$, where
  $\delta_P(\alpha,\beta)=1$ if exactly one of $\alpha,\beta$
  is in $P$ and $0$ otherwise. Hence
  $\sum_{i,j}b_ib_j\,d(\alpha_i,\alpha_j)\le0$ for reals $b_i$
  with sum $0$, and for integers $b_i$ with sum $1$.
* **(b)** $d(\alpha\circ\eta,\beta\circ\eta)=d(\alpha,\beta)$
  for every $\eta\in M$.
* **(c)** For $\alpha\ne\beta$,
  $\sqrt m\,\Pr(\sigma_{\alpha,\beta}>m)\to2d(\alpha,\beta)/\sqrt\pi$.
* **(d)** $d(\alpha,\beta)\ge\max(1,|\deg\alpha-\deg\beta|)$ for
  $\alpha\ne\beta$. With $D_m$ as in L14311, $L(a,I)$ is the
  nondecreasing limit of the fair means $\mathbb E|D_m|$, and
  $L(0,1)\ge27/16$.
* **(e)** For even $I$,
  $L(a,I)=\tfrac12L(a,I/2)+\tfrac12L(a,(3I+1-3^a)/2)$.
  For odd $I$ and $a\ge1$,
  $L(a,I)=\tfrac12L(a+1,(3I+1)/2)+\tfrac12L(a-1,(I-3^{a-1})/2)$.
  For odd $I$,
  $L(0,I)=\tfrac12L(1,(3I+1)/2)+\tfrac12L(1,(1-3I)/2)$.
* **(f)** For $\alpha\ne\beta$ the number of integers
  $1\le n\le X$ with $\alpha(n),\beta(n)>0$ and
  $\sigma_{\alpha,\beta}=\infty$ at $u=n$ is asymptotic to
  $2d(\alpha,\beta)\sqrt{\gamma/\pi}\,X/\sqrt{\log_2 X}$.

## What it says

Two affine starts $\alpha(u)$ and $\beta(u)$ *coalesce* when their
paths reach the same site at the same date with the same adjusted
odd count. The chance that this has not happened after $m$ fair
steps decays like $m^{-1/2}$, and the coefficient is proportional
to the distance $d(\alpha,\beta)$. By (a) the coefficients of three maps obey the
triangle inequality. More is true: at each date the maps fall into
classes of maps that have coalesced, so the failure probabilities
are an average of partitions. In the limit $d$ embeds isometrically
in an $L^1$ space on every finite set of maps, $\sqrt d$ is a
distance in a Hilbert space, and $d$ satisfies every hypermetric
inequality. For three maps the triangle inequality, written for
$L$, reads
$$
 L(a+b,\ 3^bI+K)\le L(a,I)+L(b,K),                                \tag{2}
$$
so $k\mapsto L(0,k)$ is an even subadditive function on the
integers with $L(0,k)\ge1$ for $k\ne0$. By (b) the distance of two
maps depends only on the map that carries one to the other. By
(d) the degree is a map to the integers that does not increase
distances. By (e) the function $L$ is harmonic for the walk of
the pair $(a,I)$ under one fair step, away from the absorbing
state $(0,0)$.

For $(a,I)\ne(0,0)$ the finite-time estimates of L14135 give,
in the limit, absolute constants $0<c\le C$ with
$c(1+a)\le L(a,I)\le C\bigl(1+a+\sqrt{\ln(2+|I|/(1+3^a))}\bigr)$.
So at a fixed degree gap the distance grows at most like the
square root of the logarithm of the intercept.

## What it does not give

No distance between distinct maps is computed exactly. For the
pair $(0,1)$ the lower bound $L(0,1)\ge27/16$ from finite dates
is well below the seeded estimate. The
[[research/basin_section_rigidity/kernel_geometry|average over shifts]]
already proves that $L(0,k)$ is unbounded.
The statement concerns integer intercepts only. The inverse of
a map of positive degree has slope $3^{-a}$ for $a>0$, so it
lies outside $M$. Left composition
is not shown to preserve $d$. Clause (f) counts failures to
coalesce. It does not count starts in different components, and it
holds whether or not every positive integer reaches one.

## What was on file and what is new

For integral intercepts the paper credits David Leen with the
pair transition and the law of unread bits (*Exact rates in
Collatz synchronization*, Proposition 2.1 and Lemmas 2.2–2.4).
His Theorem 7.2 gives the fixed-state constant as $h$.
For zero initial gap the shift may vary in Theorem 9.4 and
Corollary 9.5 of *Late synchronization and the geometry of
Collatz families*. The relations in (e) follow by conditioning
that transition on the first bit.

L14311 gives the constant $L_{a,I}$ for one pair, its positivity
and the two asymptotics used here. L13875 names the constants
$b(p)=L_{0,p}$ of the shifts $p\ge1$ and shows $b(p)\ge1$. L14135 gives
bounds at finite time and the error-function limit. L14401 gives
the count of failures for moving parameters and on a class modulo
a power of three. L14181 treats the first agreement among three or
more translates. L13875 relates the laws of two shifts through
their constants. The additional conclusions here put the constants
of different pairs into one metric. They give its triangle
inequality, its decomposition into cuts and its invariance
under right composition.

**Scope of comparison.** The search on 2026-12-24 covered the
ledger, the theory and research pages and the paper's part on two
starts for triangle inequality, subadditive, metric, pseudometric,
isometry, negative type, hypermetric, cut and harmonic function
near the pair constants. It found
no comparison of the constants of two pairs. No outside literature
search was made.

## Standing

Proved, tier 0. The card's author found the statement and derived
the proof. No independent verification record is filed. The
finite-time forms of (a), (b), (d) and (e) are checked exactly by
the evidence program for all dates through 12 on a fixed family of
maps. The bound $L(0,1)\ge27/16$ follows from the exact fair mean
$3473/2048$ at date 16, which the program computes.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14311_permanent_failure_of_counted_coalescence/_index|L14311]]
supplies, for each pair, that the constant is finite and positive,
its formula as the degree plus the expected number of departures
from a tie, the tail asymptotic on fair bits used in (c) and the
count on the integers used in (f) when one degree is zero.
[[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_index|L14401]]
supplies the same count on one residue class modulo a power of
three, used in (f) when both degrees are positive. Only its
asymptotic for the probability of permanent failure is used, at
fixed parameters. Its label law, which rests on the Subspace
Theorem, is not used, so no clause here assumes that theorem.

## How to verify

In the [proof](_proof.md) check that the change of variable
$w=\alpha(u)$ keeps the uniform law modulo $2^m$, that agreement
of $\alpha,\beta$ and of $\beta,\gamma$ at one date gives
agreement of $\alpha,\gamma$ with the adjusted counts as defined,
that a partition is half the sum of the cuts of its classes, and
the five cases of one fair step behind (e). Then run the
[[theory/models_computation/tao_power_rate/L14558_coalescence_metric_on_affine_maps/evidence/_index|evidence program]],
which checks the finite-time statements by complete enumeration.

## Roadmap

Compute or enclose $L(0,1)$. After $2^{15}$ fair steps seeded
runs of the pair walk estimate the mean absolute gap at $8.7$ and
the scaled failure probability at $9.5$. At date 16 the exact
mean is $3473/2048$.

[[theory/models_computation/tao_power_rate/L14560_coalescence_at_a_typical_shift/_index|L14560]] gives the typical size for a growing shift interval.
[[theory/models_computation/tao_power_rate/L14561_the_last_two_groups_of_affine_starts/_index|L14561]] gives weights on splits of any finite family.
[[theory/models_computation/tao_power_rate/L14562_independence_of_affine_sections/_index|L14562]] establishes strict negative type.
[[theory/models_computation/tao_power_rate/L14563_a_measure_of_splits_on_the_affine_group/_index|L14563]] extends the metric and weights to the affine group.
[[theory/models_computation/tao_power_rate/L14559_sections_of_an_invariant_separate_by_coalescence_distance/_index|L14559]]
uses the metric to measure how far apart two sections of an
invariant function are.
