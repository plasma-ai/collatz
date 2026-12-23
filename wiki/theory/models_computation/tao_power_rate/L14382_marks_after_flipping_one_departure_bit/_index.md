---
name: theory/models_computation/tao_power_rate/L14382_marks_after_flipping_one_departure_bit
desc: |
  Force one prescribed departure bit to zero and one in two copies
  of a fair word. The joint law of marks approaches a mixture with
  an explicit common draw weight. The weight starts at one third
  and decays exponentially in the position. Choosing the bit after
  seeing the word can force agreement or disagreement for visits
  to five.
tags: []
sources: []
id: L14382
statement: |
  Assume the finite-place rational Subspace Theorem. Use
  T(2x)=x, T(2x+1)=3x+2 on positive integers. Let F be any
  fixed finite vector of bounded real functions satisfying
  F(Tx)=F(x) off a finite set. Its law on uniform integers
  from 1 through X has a limit mu in total variation. Let
  X(w) be the unique integer in [1,2^n] whose first n
  departure parities are w, starting at date zero. On a
  prefix u of length i with r(u) ones write T^i x =
  3^(r(u)) x/2^i + C(u). Put eta_i equal to the fraction of
  length-i words u with 2C(u)+1=0 mod 3^(r(u)), divided by
  three, inverting two in this congruence. Then eta_0=1/3
  and 0<eta_i<=(3/4)^floor(i/2)/3. For each 0<=i<n take
  words w_0,w_1 sharing independent fair letters outside i
  and having letters 0,1 respectively at i. As n tends to
  infinity, uniformly over i, the law of (F(X(w_0)),F(X(w_1)))
  differs by o(1) in total variation from a common mu draw
  with probability eta_i and independent mu draws otherwise.
  For a Boolean mark of mean p under mu the disagreement
  probability is 2p(1-p)(1-eta_i)+o(1). For ever visiting
  one, a positive start missing one implies a strictly
  positive lower limit uniformly over i. For ever visiting
  five, with probability tending to one a fair length-n word
  has among its single flips in the last floor(sqrt n) places
  both a representative visiting five and one missing five.
  Visits include time zero. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13744, L13756, L13782, L14125, L14133, L14137, L14139]
created: 2026-12-23T00:36:02Z
updated: 2026-12-23T01:03:31Z
---

# theory/models_computation/tao_power_rate/L14382_marks_after_flipping_one_departure_bit

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14382_marks_after_flipping_one_departure_bit/_proof|_proof]]: Count coincidences at a fixed prefix. For a growing prefix,
replace the high ternary digits of its offset. An early flip
leaves two linked residue classes. A late flip gives two affine
arguments on each of two intervals.

***

**Changing one prescribed departure parity gives independent
limiting marks whenever its position tends to infinity, even
at the last letter.**

## Statement

Assume the finite-place rational Subspace Theorem. Use the shortcut
$T(2x)=x$, $T(2x+1)=3x+2$ on positive integers. A mark is a bounded
real function invariant under $T$ outside a finite set. Fix a finite
vector $F$ of marks. Its law at a uniform integer from $1$ through
$X$ tends in total variation to a probability $\mu$ as $X\to\infty$.
Write $\Delta_\mu$ for the law of $(Z,Z)$ with $Z$ of law $\mu$.

For a word $w$ of length $n$, let $X(w)$ be the unique positive
integer through $2^n$ with $T^j X(w)\bmod 2=w_j$ for $0\le j<n$.
For a prefix $u$ of length $i$ with $r(u)$ ones, define the offset
$C(u)$ by $T^i x=3^{r(u)}2^{-i}x+C(u)$ on that prefix. Invert two
in congruences modulo powers of three. Put
$$
 \eta_i=\frac{1}{3\cdot2^i}
 \#\{u\in\{0,1\}^i:2C(u)+1\equiv0\pmod{3^{r(u)}}\}.
$$
Then $\eta_0=1/3$ and
$0<\eta_i\le (3/4)^{\lfloor i/2\rfloor}/3$.

For each prescribed $0\le i<n$ take independent fair words $u,v$
of lengths $i,n-i-1$. Put $X_b=X(ubv)$ for $b=0,1$. As $n\to\infty$,
$$
 \sup_{0\le i<n} d_{\rm TV}\big(
 \mathcal L(F(X_0),F(X_1)),
 \eta_i\Delta_\mu+(1-\eta_i)\mu\otimes\mu\big)\longrightarrow0 .
 \tag{1}
$$
Total variation is the supremum of the absolute difference in event
probabilities. The common draw repeats the entire vector. Independent
draws can also coincide.

For a mark $f$ taking values in $\{0,1\}$ with limiting mean
$p$, uniformly over $i$,
$$
 \Pr\{f(X_0)\ne f(X_1)\}=2p(1-p)(1-\eta_i)+o(1).
 \tag{2}
$$
For the mark of ever visiting one, a single positive start missing
one implies a strictly positive lower limit of the minimum in (2)
over $i$. Visits include time zero.

For a fair word $w$ write $w^{(i)}$ for the word with bit $i$
flipped. With probability tending to one the starts $X(w^{(i)})$
for $n-\lfloor\sqrt n\rfloor\le i<n$ include both a start
visiting five and a start missing five.

## What it says

At the first bit the limiting disagreement is $4p(1-p)/3$.
At any prescribed position tending to infinity it is $2p(1-p)$.
All the other departure bits agree in both experiments. The
[proof](_proof.md) identifies the common draw at each fixed
position by counting when the paths coincide just after the flip.

## What it does not give

The law averages over the shared letters. A rule reading the
word can choose a flip that keeps the visit to five unchanged,
or one that reverses it, with success tending to one in either
case. The pair law gives no joint independence for larger lists.

## What was on file and what is new

L14102 compares a parity bit at two affinely related inputs.
L14136 resamples binary digits of the input, and L14140 uses
those digits for the Walsh sample. Here the two representatives
are specified by their departure words. The hidden parities
proposition in `paper/parts/p02_two_starts/erased_digits.tex`
keeps the odd count and gives a decaying bound when many
positions are hidden in every long window. With only one bit
hidden the count would reveal it.

**The search behind "new".** A search on 2026-12-23 of the
ledger, theory, research and library pages covered parity flips,
prescribed parity bits, hidden parities, binary erasure,
macroscopic shifts and redrawn residues. The comparison concerns
the stated sampling laws. No literature search was made.

## Standing

Proved, tier 0, recorded by Plasma AI. The statement and argument
come from working notes on changing one departure parity. Two
Astra readers independent of the writers and the card author
checked the fixed and moving positions and the example at five.
The card author derived the cut identities, both limiting
comparisons and the selection example from the inputs below.
The input statements were read and used at tier 0. Their proofs
were not rederived. The readings concern the working arguments
and confer no verification tier.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_index|L13756 (a1), (E2)]]
replaces the high ternary digits of the prefix offset while
retaining the total gap length.
[[theory/models_computation/tao_power_rate/L14125_joint_progression_comparison_for_translated_inputs/_index|L14125]]
removes a common progression from the joint observation.
[[theory/models_computation/tao_power_rate/L14137_marks_at_macroscopic_translates/_index|L14137]]
gives the natural law and independence at large translates.
[[theory/models_computation/tao_power_rate/L14139_marks_in_a_redrawn_residue_class/_index|L14139]]
controls the means on the two linked residue classes.
[[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_index|L13744 (b1)]]
controls fixed translations before a mark can change.
[[theory/models_computation/tao_power_rate/L14133_density_from_the_least_invariant_element/_index|L14133]]
gives positive density for each nonempty invariant set, and
[[theory/models_computation/tao_power_rate/L13782_first_visits_in_ternary_classes/_index|L13782]]
gives positive lower densities for visits to five and to 85.

The [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
enters the progression comparison, and its
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|fixed-form version over the rationals]]
enters the translate and residue laws. Both use the places
$\infty,2,3$ here. The library checked both statements against
the print and imports them without proof verification.

## How to verify

At the first position check that the two cut sites agree exactly
for suffix representatives congruent to two modulo three. In
Section 4 check the weights before removing the progression.
In Section 5 check the grid when the suffix is empty and the
positivity of both forms on each interval. In Section 6 only
pairwise limits are needed. The proof requires no computation.

## Roadmap

For visits to one, vanishing disagreement along a subsequence
of lengths with one prescribed position per length would give
full convergence. The law supplies no such upper bound.
