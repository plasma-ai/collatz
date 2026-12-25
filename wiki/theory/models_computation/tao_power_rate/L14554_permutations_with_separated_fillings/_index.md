---
name: theory/models_computation/tao_power_rate/L14554_permutations_with_separated_fillings
desc: |
  Two different fillings of separated departure positions give
  independent limiting marks, even with a fixed suffix. Permuting
  a linear block forces almost the full rank exponent in mean
  square, including on prescribed odd residue classes.
tags: []
sources:
- "J.-H. Evertse and R. G. Ferretti, A further improvement of the Quantitative Subspace Theorem (2013), (1.1)"
id: L14554
statement: |
  Assume the finite-place rational Subspace Theorem. Use positive
  T(2x)=x, T(2x+1)=3x+2. Decode n departure bits w, indexed from
  zero, to X(w) in [1,2^n]. Write J_s for the first s bits' sum.
  Marks are bounded real functions invariant under T off a finite
  set. Fix epsilon,B>0 and s<=n. All limits are uniform as n grows
  for fixed marks and fixed parameters.
  (1) Fix a bounded positive number of holes in [0,s), separated
  from each other, 0 and s by at least epsilon n. Prescribe two
  different fillings, a common arbitrary suffix from s on and
  common fair remaining bits before s, optionally conditioned on
  their count of fair mass >=n^(-B). For any fixed finite vector
  of marks the two decoded values tend in total variation to
  independent copies of its natural law.
  (2) Permute [a,s) of length L>=epsilon n. Take uniform rows g
  of all such permutations with entries f(X(gw)), f a mark of
  limiting variance V. Alternatively test visits to fixed z>=1
  by shortcut date 256n with V the eventual visitor variance.
  For 0<eta<1 the minimum mean square error at real matrix rank
  <=2^((1-eta)L) tends to V under these independent column laws:
  uniform at fixed suffix and J_s of fair mass >=n^(-B), or any
  mixture thereof, or fair conditioned on an event E read from
  J_s and suffix with fair probability >=n^(-B). For a>=epsilon n
  this last event law also allows conditioning on X(w) in any
  one class modulo odd q<=2^(delta n) for some delta(B,epsilon)>0.
  With no event restriction and a>=epsilon n one may instead use
  q supported on fixed odd primes with log_2 q <=
  (1-(log_2 3)/2)a-epsilon' n for fixed epsilon'>0.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13756, L13778, L13794, L13897, L14125, L14137, L14377, L14382]
created: 2026-12-24T06:23:18Z
updated: 2026-12-24T07:24:58Z
---

# theory/models_computation/tao_power_rate/L14554_permutations_with_separated_fillings

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14554_permutations_with_separated_fillings/_proof|_proof]]: Switch adjacent pairs after the first disagreement.
Use the common prefix for a joint progression comparison.
The transposition average locates the mass on count slices.

***

**Exchanging just two different interior bits suffices for
independence in the limit when the positions are well separated.**

## Statement

Assume the finite-place rational Subspace Theorem. Use the positive
shortcut map $T(2x)=x$, $T(2x+1)=3x+2$. Write $X(w)$ for the
unique start in $[1,2^n]$ with the prescribed length-$n$ word of
departure parities. Index from zero and put $J_s=\sum_{j<s}w_j$.
A mark is a bounded real function $f$ with $f(Tx)=f(x)$ outside
a finite set. Its natural law is the limit on uniform positive
integers through $X$ as $X\to\infty$. Use binary logs. Fix
$\epsilon,B>0$ and allow $s\le n$ to vary.

**(1) Two fillings.** Prescribe a bounded positive number of holes
in $[0,s)$, at distances at least $\epsilon n$ from each other
and from $0,s$. Use two different prescribed fillings and the
same arbitrary fixed suffix on $[s,n)$. Share all remaining bits
before $s$, drawn fairly and independently, optionally conditioned
on their total having a prescribed value of fair binomial mass
at least $n^{-B}$. For any fixed finite vector of marks $F$ of
natural law $\mu$, the law of
$$
                (F(X(w)),F(X(w')))
$$
tends in total variation to $\mu\otimes\mu$. This includes the
meeting component allowing unequal dates, by a bounded injective
coding of its least member.

**(2) Permutation rank.** Take $I=[a,s)$ of length
$L=s-a\ge\epsilon n$. The rows of $M$ use uniform permutations
$g$ of $I$, with $M_{g,w}=f(X(gw))$ for a fixed mark of natural
variance $V$. Alternatively use the indicator of visiting a fixed
positive integer $z$ at some date from zero through $256n$,
taking $V$ from the natural law of the eventual visit indicator.
Independently of the row use any of these column laws.

* Take uniform words with a prescribed suffix from $s$ and a
  prescribed $J_s$ of fair binomial mass at least $n^{-B}$,
  or any mixture of these laws.
* Condition fair words on an event $E$ determined by $J_s$ and
  that suffix, with fair probability at least $n^{-B}$.
* For $a\ge\epsilon n$ condition on such an $E$ of fair probability
  at least $n^{-B}$ and also on $X(w)$ in any one class modulo
  an odd $q\le 2^{\delta n}$, for some $\delta=\delta(B,\epsilon)>0$.
  When $E$ is the entire space one may instead take $q$ supported
  on a fixed finite set of odd primes with
  $\log q\le\gamma a-\epsilon' n$, where
  $\gamma=1-(\log 3)/2$ and $\epsilon'>0$ is fixed.

For each fixed $0<\eta<1$,
$$
 \min_{\operatorname{rank} A\le 2^{(1-\eta)L}}
        \mathbb E_{g,w}|M_{g,w}-A_{g,w}|^2\longrightarrow V
$$
over real matrices. A constant attains the limiting error. Both
statements are uniform over the allowed choices for fixed marks,
target and parameters, including the bound on the number of holes.
For the full cube $L=n$ the column count gives the opposite bound
of rank at most $2^n$ for exact representation.

## What it does not give

The filled representatives vary with the word. Component agreement
does not prescribe either meeting time. In the class law only the
original column must satisfy the congruence. For example, take
$a=\lfloor .9n\rfloor$ and a power of three with $\log q=.12n+O(1)$.
The first $a$ bits and the class already determine the start by
$2^a q>2^n$, even though permuting the remaining bits gives (2).

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14376_thresholds_for_one_unordered_parity_block/_index|L14376]]
allows a whole block shuffle and gives vanishing mass at fixed
Walsh degrees for centered component indicators.
[[theory/models_computation/tao_power_rate/L14382_marks_after_flipping_one_departure_bit/_index|L14382]]
allows one flip. Its pair law alone cannot be iterated to obtain
a balanced exchange. The hidden parities proposition in
§ Erasing successive parities of the two-starts paper controls
prediction when many positions are hidden in every long window.
Here two prescribed different fillings suffice.
[[theory/models_computation/tao_power_rate/L14377_rank_after_permuting_departure_bits/_index|L14377]]
gives polynomial rank budgets on selected samples. Here the
transposition average gives every fixed exponent below one,
including for a single block and a prescribed odd class.
[[theory/models_computation/tao_power_rate/L14140_limiting_walsh_sample_of_a_mark/_index|L14140]] and
[[theory/models_computation/tao_power_rate/L14510_predicting_marks_from_digits/_index|L14510]]
concern digits of the input rather than departure bits.

**The search behind "new".** The comparison covered the theory
index for permutation, Walsh, parity, rank and digit claims, the
nearby proof pages and the hidden parities proposition. It is
limited to the corpus. There was no literature search.

## Standing

Author-recorded at tier 0. The statement and argument come from
working notes on permuting departure bits. A separate GPT-family
reader checked both laws. Independence from the writer and card
author is unverified. The card author derived the switch and
conditional comparisons, slice spectrum and class transfer in
the [proof](_proof.md). The inputs below are used at their
recorded standing without repeating their proofs.

**Dependency roles.**
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|Evertse and Ferretti (1.1)]]
supplies the fixed-form Subspace Theorem over $\mathbb Q$ at
$\infty,2,3$ for the two-dimensional switch. The comparisons
in both parts also use the theorem. In the last alternative
of (2), L13794 includes all the allowed prime divisors of $q$
among the places. The library checked the statement against
print and imports the proof.
[[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_index|L13756]] (a1), E2 replaces the high prefix trits.
[[theory/models_computation/tao_power_rate/L14125_joint_progression_comparison_for_translated_inputs/_index|L14125]] removes one progression jointly for two arguments.
[[theory/models_computation/tao_power_rate/L14382_marks_after_flipping_one_departure_bit/_proof|L14382]] §1 gives the bounded changes
at multiplication by three and the interval reduction for
[[theory/models_computation/tao_power_rate/L14137_marks_at_macroscopic_translates/_index|L14137]], which gives the natural law and the product at large shifts.
[[theory/models_computation/tao_power_rate/L14377_rank_after_permuting_departure_bits/_proof|L14377]] §1 gives the invariant
subspaces on a count slice.
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]] gives tightness of the first tilted minimum.
[[theory/models_computation/tao_power_rate/L13794_progression_forgetting_time/_index|L13794]] compares endpoints with fixed prime support
for the deadline and class arguments.
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897]] gives the class comparison at inverse
polynomial error for arbitrary odd moduli in the smaller range.

## How to verify

Check that reversing the sampled pairs preserves every test time.
Remove the progression before reducing the slope. Restrict a high
degree eigenspace to one orbit where its image is nonzero. In the
class argument retain the whole column under one comparison.

## Roadmap

The lower bound applies even at target five where the limiting
variance is positive by L14377. An upper approximation improving
on the constant by a fixed fraction of any positive variance at
target one would need to distinguish that target.
