---
name: research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/fixed_seed_integrality
desc: |
  A literal fixed seed supplies higher-mean occupation; exact block graphs and local rigidity leave source-forced global integral normalization open.
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T05:21:12Z
---

# research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/fixed_seed_integrality

***

The target is that every positive shortcut-Collatz periodic point is 1 or 2.
The operation starts with the actual equations of one positive ordinary unit-3
cycle, fixes their prime support, and adjoins the literal fixed row
$3\cdot1+1=4\cdot1$. The seed resolves one acceptance and occupation problem
with an exact rank charge. It does not produce an integral new cycle.
All proofs and tests here are author-recorded, tier 0; the target remains open.

## Complete sketch and exact remaining input

1. **Proved.** If a nontrivial positive ordinary cycle exists, choose one with
   maximal exponent mean $\alpha=A/k$.
   [[theory/g0_cycles/unit_support/L7891_maximal_mean_seed/_index|L7891 proves attainment]]
   using the finite number of integer minima among cycles of mean at least
   any fixed $\alpha_0>\log_2 3$.
2. **Proved.** Fix the source support. Append the actual pair $(3,4)$ and its
   row $1\to1$ to the literal source equations. No new prime appears. Scalar
   ratio and pair-group ranks rise by at most one, and scalar rank rises
   exactly one under the source incidence-kernel hypothesis. The seed has
   whole-state charges $(0,2-\alpha)$.
3. **Proved.** Every source row once and $B\ge1$ fixed rows form a nonnegative
   balanced family with $\alpha<\beta=(A+2B)/(k+B)<2$. Repeating the
   family preserves the mean. There are only $k+1$ distinct rows, so this is
   not a quantitative excess of S-unit pairs.
4. **Proved consumer.** Any ordering that normalizes integrally gives an
   ordinary nontrivial cycle of mean $\beta$, contradicting maximality. No
   raw height bound or descendant-support condition is needed. Repeated raw
   vertices prevent an unqualified use of the proper-simple-loop theorem.
5. **Open supplier.** Select from the literal source-plus-fixed-row family
   one or more ordered blocks whose full conductor divides the normalization
   numerator. In the equal-budget two-block version this is exactly the pair
   of sum/difference congruences below. The source's ordinary cyclic
   integrality has not been shown to force such blocks.
6. **Proved restrictions, open selection.**
   [[theory/g0_cycles/unit_support/L7897_equal_budget_block_graph/_index|L7897 gives a complete finite ordinary-state graph]]
   for each finite equal-budget family at every concatenation length.
   [[theory/g0_cycles/unit_support/L7898_unit_binary_block_rigidity/_index|L7898 reduces binary unit families to repetition or alternation]],
   while [[theory/g0_cycles/unit_support/L7899_smooth_spread_rigidity/_index|L7899 excludes mixed half-budget local variants]].
   Global families can escape those restrictions, but their ordinary
   closure on new states is not forced by the source.

The universal successful supplier would imply the target, and the target makes
its nontrivial-source domain empty. No strictly weaker keystone or independent
review is claimed. The separate counting sketch still needs more than
$C(r,b)=\sum_{d=0}^{\min(r-1,b-2)}\binom{b-2}{d}2^{r-d-1}$ distinct
eligible pairs at the actual augmented scalar rank and signature budget,
conditional on L7856/L7876. Repeated fixed rows do not approach that target.
The [[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/mixed_pell_balance|mixed-Pell branch]]
has its own unresolved literal compatibility conditions.

## Distributed padding: exact success criterion and obstruction

Keep the source cyclic order and insert $b_i\ge0$ copies of exponent 2 after
row $i$, $B=\sum b_i>0$. The conductor is
$D_B=2^{A+2B}-3^{k+B}$. For a word numerator, iterate
$C\leftarrow3C+2^E,E\leftarrow E+a$ from zero.
[[theory/g0_cycles/unit_support/L7892_fixed_seed_padding/_index|L7892 proves strict rational descent]]:
at original phases $\delta_i=n_i-x_i>0$ and

\[
 2^{a_i+2b_i}\delta_{i+1}-3^{b_i+1}\delta_i
 =2^{a_i}(4^{b_i}-3^{b_i})(n_{i+1}-1).
\]

Every padded state is positive and below the source maximum. All states need
not exceed 1: inserting after the third branch of $(1,1,1,4)$ gives
$(227,475,847,1405,1121)/269$. Integrality is exactly $D_B\mid C_b$,
or positive even-integral defects. The mean and convergence through 15 force
$13B<k$. For one insertion at anchor $n$, the condition is
$4\,2^A-3^{k+1}\mid n-1$. The two-cut positive cofactor formula in L7892
is checked on 36 rotated offset/rational controls. Neither positivity nor a
collision among cut residues forces zero.

Whole-period source blocks with fixed-row blocks have a separate all-length
obstruction when $n-1<2^A$: every boundary state would be in $(1,n)$ but
an ordinary input to the full period must be $n$ modulo $2^A$.
For offset 47 at anchor 65, $65-47=18<128$ is the corresponding test.
Other rotations need not satisfy that range.

[[theory/g0_cycles/unit_support/L7893_padding_height_barrier/_index|L7893 gives a stronger ordinary unchanged-arc barrier]].
If every odd start below $M$ converges, integral padding requires

\[
 N\ge M+2^{\lfloor T(M)\rfloor+2},\qquad
 T(M)=\frac{\log_2 3\,(2-\log_2(3+1/M))}
 {\log_2(3+1/M)-\log_2 3}.
\]

The smallest elementary bound is $N\ge8388625$. Replaying first descent
through 2083333 gives $N\ge2083335+2^{2849786}$. These exclude the
specified operation below those source heights; they do not exclude source
cycles there or provide any upper bound on an unknown source. An arbitrary
rearrangement avoids the unchanged-arc hypothesis.

## Reordering and the finite word supply

Arbitrary permutations preserve the accepted row family, balance, mean and
rank cost, while altering the affine word. Height descent is unproved on the
unit-source domain and false for general positive offsets. At offset 354811,
source word $(1,1,3,1,3)$ has states
$(436589,832289,1425839,579041,1045967)$, whereas seeded word
$(1,1,1,2,3,3)$ has states
$(252053,555485,1010633,1693355,1358719,553871)$.
The mean rises from $9/5$ to $11/6$, but the maximum also rises. Removing
the inserted 2 gives a different cyclic ordering, so this is outside plain
padding. The maximal-mean consumer is the valid replacement.

Raw residue-counting does not select an integral ordering.
[[theory/g0_cycles/unit_support/L7894_seeded_word_count/_index|L7894 proves]]
that throughout the necessary nontrivial seeded parameter range,

\[
 3\,2^E>4\,3^L,\quad17^L2^E\le52^L
 \quad\Longrightarrow\quad
 \binom{E-1}{L-1}<2^E-3^L.
\]

Even all positive exponent words number fewer than residue classes. A
structured zero remains possible. The separate rational example of the 20
permutations of $(1,1,1,2,3)$, conductor 13, has collisions but no zero.

## Full coupled conductors: tested repair and open selection

Use two ordered blocks $u,v$ with equal length $L$ and sum $E$. Put
$X=2^E,Y=3^L$, and let $C_u,C_v$ be their word numerators.
[[theory/g0_cycles/unit_support/L7895_coupled_seed_conductors/_index|L7895 gives the exact unit criterion]]:

\[
 X-Y\mid C_u+C_v,\qquad X+Y\mid C_u-C_v.
\]

The factors are coprime and their product is the concatenated conductor.
Individual blocks need not themselves normalize integrally. The combined mean
is unchanged, so a successful source-conditioned choice would invoke the same
maximal-mean contradiction. These congruences require the whole moduli,
including prime valuations.

An exact class shows why one seed and one named prime are inadequate. For
$k=45,A=72,a_i\equiv1\pmod3$, every one-seed rearrangement is nonintegral
modulo 7, even though its mean passes the minimum-17 test. No ordinary source
in that class is asserted. The explicit word $(1^{36},4^9,2)$ paired with
its rotation by three initial ones clears the complete factor 7, but leaves
denominator $7950292887534301669472826144202378229580389$.
For a rotation after $\ell$ edges of sum $F$, the first condition alone
requires $d\mid2^F+3^\ell$, where
$d=(X-Y)/\gcd(X-Y,C_u)$. Here $d=X-Y>35$, excluding that repair globally.
This does not exclude genuinely different reorderings.

Two nonintegral positive blocks can cancel: at offset 59, words $(1,2,2)$
and $(2,2,1)$ individually have denominator 5 but concatenate to
$(361,571,443,347,275,221)$. Their numerators 23 and 37 sum to a multiple
of 5; the offset clears the other conductor 59. The offset prime is absent
from the state support. This calibrates the algebra without supplying a unit
source or either universally forced congruence.

For two blocks, the sum/difference congruences also decide every longer
unit concatenation: a mixed one must alternate by L7898. Adjacent seed
cuts cannot produce such a mixed cycle. L7899 gives a separate exclusion
for any number of variants confined to half the block's length and exponent
budget. These exclude the specified mixed constructions, while leaving
individually integral blocks as a separate case.

The **next link** is to select blocks from the ordinary source and fixed
rows that supply full integral normalization outside those exact exclusions.
The [[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/block_normalization|block-normalization analysis]]
retains the complete graph test, an offset same-multiset three-block success,
and a wider unit family with no closure. It also explains why coprime
conductors and CRT rewriting do not prohibit every possible selector.
Ordinary cyclic integrality must contribute more than balance, width,
repetition or the conductor identities.

## Linked cuts and complete mirror comparisons

[[theory/g0_cycles/unit_support/L10156_linked_padding_defects/_index|The exact linked-cut sum]]
retains all correlated source states but adds no new divisibility conclusion.
The offset-59 control cancels its entire old conductor and still has a nontrivial
new denominator. [[theory/g0_cycles/unit_support/L10155_seeded_mirror_obstructions/_index|Exact extremal-mean certificates]]
give all-length failures for the complete transported suppliers at negative
unit 3 and offsets 3 for multiplier 5, and 5 and 13 for multiplier 3.
The [[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/seeded_selector_limits|selector analysis]]
states the precise transport hypotheses and preserves the distinction between
a failed complete supplier and an intermediate identity shared with a control.

## Scale correction and required controls

[[theory/g0_cycles/unit_support/L7896_primitive_offset_support/_index|L7896 separates primitive clearing from common scaling]].
At primitive offset $d>1$, every cleared state is coprime to $d$, so the
fixed seed adds missing primes. This fails as a scale-invariant distinction.
At offset 594221 the ordinary source and padded cycles are

\[
 (821795,1529803,2591815,4184833),\qquad
 (713507,1367371,2348167,3819361,753269).
\]

The seed support $\{47,269\}$ is already in the source support
$\{5,11,13,41,47,269,331\}$. Both normalize integrally for their offset
map and the second descends. Yet the normalized unit states are still
$(65,121,205,331)/47$. Their 47-adic deficit is $-1$, unchanged by scaling.
The required unit feature is that each normalized state is an ordinary positive
integer, not mere prime containment. Descendant support is not retained by
this example and is not needed by the mean/descent consumer.

All original control cycles remain literal and are not excluded. Negative
unit-3 cycles use their actual fixed seed of exponent 1; positive unit-5
cycles use the actual two-row seed $(1,4)$, the cycle through 1 and 3.
The unit rational word and ordinary offset-47 word are separate controls.

| Source | Distributed insertions, B=1..8 | Arbitrary shuffles | One-seed ordered block pairs |
| --- | ---: | --- | ---: |
| unit-3 fixed row | 8, all fixed | 8, all fixed, B=1..8 | not needed |
| rational (1,1,1,4) | 494, no integral output | 5144, none, B=1..8 | 400, none |
| offset-47 clearing | 494, none | 5144, none, B=1..8 | 400, none |
| rational (1,1,3,1,3) | not tested | 9230, none, B=1..6 | 3600, none |
| offset-269 version | not tested | 9230, none, B=1..6 | not tested |
| negative unit-3 through 5 | 44, none | 52, none, B=1..8 | 9, none |
| negative unit-3 through 17 | 6434, none | 1008, none, B=1..8 | 3136, none |
| positive unit-5 through 13 | 164, none | 2939, none, B=1..4 | 400, none |
| positive unit-5 through 17 | 164, none | 8430, none, B=1..4 | 900, none |

These are complete finite domains of distinct linear words, with rotations
included. They do not classify words of an unknown positive unit-3 periodic
source. The exact code also checks a balanced thirteen-row positive family of
mean $21/13$ whose sorted word has conductor 502829 and minimum
$3271571/502829$, not an integer. Balance alone is insufficient.

## Failure points and standing

- Mixed-index sign change: excluded by literal growth and positive integral
  valuations; simultaneous same-sign proportional junctions remain open.
- Fixed-seed acceptance, no-new-prime rank charge and directional occupation:
  proved for every ordinary unit source.
- Plain padding: strict rational descent proved; ordinary integrality remains
  open at the exact divisor test, with the stated all-length height barrier.
- Whole-period padding: excluded in the precise anchor range; distributed cuts
  are not covered by that obstruction.
- Seed support as an offset discriminator: false without primitive clearing;
  normalized valuation deficits give the correct scale-invariant distinction.
- Arbitrary reorderings: family and mean preserved; unit integrality unknown.
  Source-height descent cannot be assumed from the offset analogues.
- Counting words or finding a residue collision: neither supplies zero. The
  all-parameter count bound and conductor-13 control delimit these failures.
- Coupled blocks: exact conductor criterion proved, local 7-cancellation
  demonstrated, short rotation rejected by the full denominator. Binary unit
  repetition gives no further freedom; local half-budget variants cannot mix.
  Global source-forced block selection remains the missing input.
- Universal congruence exclusion: unproved. Conductor gcd size does not bound
  all possible arithmetic consequences of a correlated ordinary source.
- Unrestricted offset maximality: false; the offset-115 maximal cycle has
  mean three and a seeded mean-five-halves cycle. The valid comparison
  restricts both means below two and transports every lattice premise.

The acceptance and occupation links are held, while full ordinary
normalization remains open. Neither the target nor the supplier on its
unknown ordinary-cycle domain is refuted by these restrictions.
