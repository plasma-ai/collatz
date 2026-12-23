---
name: theory/models_computation/tao_power_rate/L14415_component_densities_from_lift_family_swaps
desc: |
  Exchange outputs at every odd lift of each chosen pair of roots.
  The optimal gain in reaching one recovers the largest escaping
  component densities. Allowing low roots includes extra cycles.
  The limits give no rate and do not show that either gain vanishes.
tags: []
sources: []
id: L14415
statement: |
  Assume the finite-place rational Subspace Theorem. On positive
  integers put T(2x)=x, T(2x+1)=3x+2 and A(x)=4x+1. Components
  join paths meeting at any two dates. List in decreasing order,
  with ties and zero padding, the natural densities d_i of escaping
  components and separately e_i of all components outside the
  basin of one. Fix integers Q,k>=1 and reals C>3/2, 0<eta<1/4,
  alpha,beta>0 with kappa=1-alpha-beta>0. For integer M>=2 put
  b=ceil(beta log_3(2CM)), D=2Q 2^ceil(alpha log_2(CM)) 3^b.
  Choose at most k pairs of distinct roots, no root reused, each
  pair u,v both 3 mod 4 and congruent mod D. Exchange the outputs
  of T at A^j u and A^j v for every j>=0, leaving all else fixed.
  Every odd input retains its time to the next odd input. All
  starts keep their first v_2(D) parities, and every target keeps
  its admissible inverse words through length b+1.
  Maximize the increase over T in the fraction of starts through
  2^M reaching one by 140M steps. With M<u<v<=CM, v<=(1+eta)u
  in every pair, the maximum tends to sum_(i<=k) d_i. With C=3
  and instead 3<=u<=M, 2M<v<=3M it tends to sum_(i<=k) e_i.
  Both conclusions hold also for the increase in natural density
  ever reaching one, taking densities at fixed M and map first.
  For k=k(M) tending to infinity the limits are the full sums,
  requiring k=o(M) only in the first experiment. There eta may
  also shrink to zero by taking the maximum over roots
  M<u<=(3M+1)/2 of the ceil(M^(kappa/2))-th smallest (v-u)/u
  among allowed partners reaching one under T by ceil(250 log_2 M)
  steps, keeping eta if there are no such roots or a list is short.
  [map: positive shortcut T and exchanges of outputs at odd inputs]
status: proved
tier: 0
depends_on: [L13778, L13794, L13814, L13817]
created: 2026-12-23T03:03:00Z
updated: 2026-12-23T05:28:36Z
---

# theory/models_computation/tao_power_rate/L14415_component_densities_from_lift_family_swaps

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14415_component_densities_from_lift_family_swaps/_proof|_proof]]: Bound visits to high families before the first tilted minimum.
Each pair can connect two components. Find many partners with
short paths to one, then choose them to avoid every other
partner family and account for the time after an early lift.

***

**Swapping two whole families can recover the mass of one
escaping component while preserving the time from every odd
input to its next odd site.**

## Statement

Let $T(2x)=x$, $T(2x+1)=3x+2$ on positive integers and put
$A(x)=4x+1$. Two starts belong to the same component if their
$T$ paths meet, allowing unequal dates. Let $B$ be the component
of one. List the natural densities of components with paths
tending to infinity as $d_1\ge d_2\ge\cdots$. List those of all
components other than $B$ as $e_1\ge e_2\ge\cdots$. Count ties
with multiplicity and extend finite lists by zeros.

Fix an integer $Q\ge1$, $C>3/2$, $0<\eta<1/4$ and $\alpha,\beta>0$
with $\kappa=1-\alpha-\beta>0$. At integer $M\ge2$ put
$$
 a_0=\lceil\alpha\log_2(CM)\rceil,\qquad
 b=\lceil\beta\log_3(2CM)\rceil,\qquad D=2Q\,2^{a_0}3^b .
$$
Use at most $k$ pairs $(u,v)$ of positive roots congruent to
$3\bmod4$, with all roots distinct and $u\equiv v\bmod D$ in
each pair. Include the empty choice. Form $F$ by exchanging
the outputs of $T$ at $A^ju$ and $A^jv$ for every $j\ge0$
in each pair, with all other outputs unchanged.

For $G=T,F$ let $\tau_G(x)$ be the first time $G^t x=1$,
including time zero and assigning infinity to a miss. Maximize
$$
 2^{-M}\sum_{x=1}^{2^M}
 \bigl([\tau_F(x)\le140M]-[\tau_T(x)\le140M]\bigr) .             \tag{1}
$$
Write $R_M(k)$ and $S_M(k)$ for the maxima under these
respective conditions on each pair.

- Distant roots satisfy $M<u<v\le CM$ and $v\le(1+\eta)u$.
- Low roots use $C=3$ in $D$ and require $3\le u\le M$ and
  $2M<v\le3M$, with no relative width condition.

Assume the finite-place rational Subspace Theorem. For every
fixed integer $k\ge1$,
$$
 \lim_{M\to\infty}R_M(k)=\sum_{i=1}^k d_i,\qquad
 \lim_{M\to\infty}S_M(k)=\sum_{i=1}^k e_i .                       \tag{2}
$$
The same limits hold when the objective is the natural density
of starts ever reaching one under $F$ minus that under $T$.
These densities exist for each fixed choice. Take them before
maximizing at fixed $M$, then let $M$ grow.

For $k=k(M)\to\infty$ both objectives give the full corresponding
sums, with $k=o(M)$ required for the distant experiment only.

The distant limits also hold with the following smaller width.
For each $u\equiv3\bmod4$ in $(M,(3M+1)/2]$, list the ratios
$(v-u)/u$ of all individually eligible distant partners under
the fixed cap $\eta$ with $\tau_T(v)\le\lceil250\log_2 M\rceil$.
Take the $\lceil M^{\kappa/2}\rceil$-th smallest ratio in each
list and use the maximum of these values as $\eta_M$. Use $\eta$
if there are no lists or any list is too short. Then $\eta_M\to0$.
Replace $\eta$ by $\eta_M$ in the width condition on every pair.

## What it says

Every choice preserves the time to the next odd site at each
odd input. It preserves the first $v_2(D)$ departure parities
at every start and the admissible inverse parity words through
length $b+1$ at every target. Outputs agree modulo $Q$. In the
distant experiment the relative change $|F(x)-T(x)|/T(x)$ is
at most the chosen width at all inputs.

Every component has positive density. Hence $R_M(1)\to0$ is
equivalent to absence of escape, and $S_M(1)\to0$ is equivalent
to every positive start reaching one. For example $C=2$ in the
distant experiment, $Q=1$, $\eta=1/8$ and $\alpha=\beta=1/4$
give a finite test (1) at each scale. Integer powers decide the
cutoffs, and reversing $A$ on positive odd inputs decides family
membership even though the exchanged families are infinite.

## What it does not give

There is no rate here for (2) or for $\eta_M$. A bound at a
single scale cannot establish either zero limit by this argument.
The distant limit omits extra cycles. For any one nonempty
choice the absolute change grows linearly in the input along
each exchanged family as the lift index tends to infinity.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13873_exact_depth_predecessors/_index|L13873]]
tests recovery of the odd rule from predecessor counts under the
lift identity.
[[theory/models_computation/tao_power_rate/L13817_local_times_at_sparse_targets/_index|L13817 (2)]]
recovers the largest component density by maximizing a first-visit
mass over single sites.
[[theory/models_computation/tao_power_rate/L14081_escape_gaps_from_short_intervals/_index|L14081 (3)]]
recovers escaping component densities paired with correction
suprema from limiting histograms. Here the optimization changes
the rule. The number of pairs controls how many original components
can contribute, and the location of the roots determines whether
cyclic components contribute in the limit.

**The search behind "new".** The search on 2026-12-23 included
the ledger, theory, research and library cards for lift families,
swapping outputs at odd inputs, largest component density, distant roots
and the first tilted minimum. The comparison is internal to the
corpus. No literature search was made.

## Standing

Proved, tier 0. The argument comes from work on exchanging
whole lift families. Two separate Astra readings of the working
argument checked the first minimum, the choice of partners and
the deadline. The card author derived the estimates and both
optimizations from the four tier 0 inputs below. Their proofs
are taken as inputs. No independent verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a)]]
gives the law of the first tilted minimum and positivity on
its support.
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814 (1),(2)]]
bounds strict arrivals before the minimum.
[[theory/models_computation/tao_power_rate/L13794_progression_forgetting_time/_index|L13794 (1)]]
compares the partner progression with its full image interval.
Only this comparison uses the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
through L13794, with fixed forms and dimension. The library
records claims checked and imports the theorem.
[[theory/models_computation/tao_power_rate/L13817_local_times_at_sparse_targets/_index|L13817]]
gives the first-site law for the eventual density at a fixed map.

## How to verify

In the [[theory/models_computation/tao_power_rate/L14415_component_densities_from_lift_family_swaps/_proof|proof]]
check the sum over all lift levels, the length and step of the
image progression and exclusion of other partner families.
For the deadline, use the actual first minimum of each start
and count the even sites after a proper lift. The proof needs
no finite enumeration.

## Roadmap

An upper bound tending to zero for the low-root maximum at
$k=1$ would suffice for the density criterion in
[[research/frontiers|the research frontiers]]. The proof
identifies its limit without bounding it by zero.
