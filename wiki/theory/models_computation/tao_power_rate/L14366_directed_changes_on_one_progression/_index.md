---
name: theory/models_computation/tao_power_rate/L14366_directed_changes_on_one_progression
desc: |
  For every common ceiling M at least X squared, the two
  reciprocal masses of opposite changes at neighbors with
  n congruent to three modulo twelve differ by O(1/sqrt(ln q))
  on [q,X]. If a fixed x never reaches one, each mass is at
  least c/x eventually, even on a shorter interval.
tags: []
sources: []
id: L14366
statement: |
  Use T(2a)=a, T(2a+1)=3a+2 on positive integers. For
  integers N tending to infinity set X=2^N and let q be
  the largest denominator at most N of a continued fraction
  convergent to log_2 3. Take f to indicate ever reaching
  one, or reaching one before leaving [1,M] for any one
  integer M>=X^2 common to all starts. Include time zero.
  For ij=01,10 let S_ij(I) sum 1/n over n in I with
  n=3 mod 12 and (f(n),f(n+1))=(i,j). Uniformly for these
  choices, abs(S_10([q,X])-S_01([q,X]))=O(1/sqrt(ln q)).
  There are absolute b,c>0 such that if a fixed positive
  integer x never reaches one then for all sufficiently
  large N depending on x, uniformly in f, both sums are
  at least c/x even on
  [q 2^(b sqrt(log_2 q)/x), X 2^(-b sqrt(N)/x)].
  Thus on any failure of convergence both full reciprocal
  series with the permanent labels diverge. For either
  prescribed direction, convergence of all positive starts
  is equivalent to S_ij([q,X]) tending to zero along some
  sequence N tending to infinity with freely chosen finite
  common ceilings M>=X^2. [map: positive shortcut T]
status: proved
tier: 0
depends_on: [L13744, L13795, L13897]
created: 2026-12-23T00:40:07Z
updated: 2026-12-23T01:03:31Z
---

# theory/models_computation/tao_power_rate/L14366_directed_changes_on_one_progression

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14366_directed_changes_on_one_progression/_proof|_proof]]: Reduce binary and ternary comparisons to changes on one
progression using a weighted sum. Average a rotation over
a convergent denominator to force unsigned mass. Compare
two residue classes and two cutoffs to separate the signs.

***

**The two directions of disagreement balance to within
$O(1/\sqrt{\ln q})$ even with a moving ceiling.** For every
common ceiling $M\ge X^2$, a fixed permanent miss forces
positive mass in each direction on the same progression.

## Statement

Use $T(2a)=a$ and $T(2a+1)=3a+2$ on positive integers.
For a positive integer $N$ let $X=2^N$ and let $q$ be the
largest denominator at most $N$ of a continued fraction
convergent to $\log_2 3$. Choose one indicator $f$ for all
starts in the test. It records either reaching one at any
time or reaching one before leaving $[1,M]$ for an integer
$M\ge X^2$. Include time zero. A repeated state before a hit
has label zero. The ceiling may change with $N$.

For $ij=01,10$ write
$$
 S_{ij}(I)=
 \sum_{\substack{n\in I,\ n\equiv3\bmod12\\
                 (f(n),f(n+1))=(i,j)}}\frac1n .
$$
As $N\to\infty$, uniformly over the choices of $f$,
$$
 \big|S_{10}([q,X])-S_{01}([q,X])\big|
       \ll (\ln q)^{-1/2}.                                      \tag{1}
$$
There are absolute $b,c>0$ with the following property. If
a fixed positive integer $x$ never reaches one, then for all
sufficiently large $N$ depending on $x$ and every such $f$,
$$
 I_x=\left[q\,2^{b\sqrt{\log_2 q}/x},
            X\,2^{-b\sqrt N/x}\right],\qquad
 \min\{S_{10}(I_x),S_{01}(I_x)\}\ge c/x.                        \tag{2}
$$

## What it says

Fix either direction $ij$. Every positive start reaches one
if and only if there exist $N\to\infty$ and finite common
ceilings $M\ge X^2$ for which $S_{ij}([q,X])\to0$. Indeed (2)
rules out a permanent miss. Conversely, under convergence one
can take a ceiling containing all paths to one from the finitely
many starts tested at each $N$.

For the permanent labels both infinite series diverge on any
failure of convergence, since $q$ tends to infinity. The same
lower bound applies whether $x$ escapes or enters another cycle.

## What it does not give

The signed estimate (1) allows both positive sums to be large.
The argument gives no upper bound tending to zero for either
sum. It supplies no upper bound on the ceilings needed in the
converse.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13875_ordered_pair_comparison/_index|L13875]]
compares an ordered pair of unequal endpoints with its reversal
on a full octave. Its error $o(1/\sqrt j)$ at octave $j$ need
not be summable. [[theory/g2_divergence/L14055_rare_heads_and_neighbor_energies/_index|L14055]]
bounds the mass of rare events at one tilted minimum on unequal
neighbor pairs. A finite ceiling can separate starts that
eventually meet. Here the reduction to $n\equiv3\bmod12$
keeps a single ceiling throughout, including in the signed
comparison at both ends of the interval.
The changes in
[[theory/models_computation/tao_power_rate/L14113_changes_in_prescribed_binary_classes/_index|L14113]]
are between $n$ and $Tn$. Here the two arguments are consecutive
integers.

**The search behind "new".** A search on 2026-12-23 of the ledger,
theory, research and library pages covered directed defects,
directed disagreements, neighbor energies, one progression,
$12k+3$, $12k+4$ and three modulo twelve. The comparison concerns
the statements above. No outside literature search was made.

## Standing

Recorded at tier 0. The statement and proof come from working
notes on directed changes of the hitting indicator. Two Astra
readers independent of the writer and the card author checked
the working argument, one by derivation and one by testing the
cutoffs and the exceptional substitutions. The card author
derived the weighted inequalities, the size bound for all
intermediate sites, the rotation estimate and the signed
comparison. The three inputs below are used as stated at tier 0.
Their proofs were not rederived. No independent verification
record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_index|L13744 (b1)]]
at gap one bounds the number of jumps within a binary octave
and the cost of trimming the interval.
[[theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/_index|L13795]]
at modulus one gives many odd starts reaching one and many
reaching a fixed missed odd target.
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (2)]]
at step size one and moduli three and 27 controls the signed
sum for either choice of labels.

## How to verify

In the [proof](_proof.md) check the two disjoint sets of
remainder indices and the range reached when replacing twos by
threes. For the rotation, count changes at the lower octave and
average at the higher one. For (1) use a single ceiling through
both cutoffs and check the cancellation of the same constant.

## Roadmap

An upper estimate giving vanishing mass for either direction
along one sequence of finite tests would prove convergence.
The signed comparison alone leaves this step unresolved.
