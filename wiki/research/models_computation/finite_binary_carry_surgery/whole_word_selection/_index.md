---
name: research/models_computation/finite_binary_carry_surgery/whole_word_selection
title: "Whole-word period selection and bounded quotient repairs"
desc: "Native affine block descents, full-modulus height and window certificates, and the open source-coverage step for a smaller nonterminal integer cycle."
tags: []
sources: []
created: 2026-10-28T03:18:55Z
updated: 2026-10-28T20:22:08Z
---

# Whole-word period selection and bounded quotient repairs

[[research/models_computation/finite_binary_carry_surgery/_index|..]]

[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/affine_blocks/_index|affine_blocks/]]: Exact native descent on three source block languages, phase-quotient support restrictions, and the open coverage step for an arbitrary unit cycle.

[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/bounded_quotients|bounded_quotients]]: Highest-bit seeds and exact backward divisibility give bounded initial arcs; native offset tests succeed, but continuation and nonterminal recovery remain open at unit offset.

[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/centered_states/_index|centered_states/]]: Expanding word grammars, exact variable affine states, genuine period doubling, and the unresolved implication from ordinary unit closure to a capped native return.

[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/evidence/_index|evidence/]]: Executable whole-word, window, valuation and bounded-orbit certificates with the exact controls and counterexamples retained as inputs.

[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/height_transports/_index|height_transports/]]: Full-divisor height transport and finite all-scale ordinary-error carries, with complete native caps and the open supplier from one hypothetical unit source.

[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/physical_returns/_index|physical_returns/]]: Pure returns remove an equal-density restriction while preserving full divisibility, native phases and complete height; source-forced nonemptiness remains equivalent to the unit cycle target.

[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/_index|preterminal_splices/]]: A proper-window replacement moves the fixed point, allowing terminating seeds to yield capped cycles while leaving unit-source selection open.

[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/unit_exclusions|unit_exclusions]]: Mechanical and single-valley upward seams fail at unit offset; a complete bounded offset graph excludes pure balanced insertion at every winding.

[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/window_repairs|window_repairs]]: Exact offset-235 range, an offset-13 long-window descent, and valuation selection with every integrality and height cost retained.

***

## Target and full sketch

The target is that the only positive integer shortcut 3x+1 cycle is
{1,2}. Assume a nonterminal cycle of least complete maximum M. A
source-dependent construction of a smaller nonterminal ordinary integer
cycle would contradict this choice. The construction must pay literal
parity, the complete edited numerator, every intermediate height, and
nonterminality. Displaying a repeated smaller cycle with length exceeding
the source length is allowed; it does not require a larger least period.

The initial construction in
[[theory/models_computation/L5202_terminal_word_insertion/_index|L5202]]
appends (10)^r at the minimum X. With Q=2^p,A=3^k,D=Q-A it gives

    D_r=4^r Q-3^r A,
    Z_r=1+3^r D(X-1)/D_r.

Its positivity, complete maximum descent and conditional nonterminality
are proved there. Its missing supplier is an r>=1 with
D_r dividing D(X-1), from one complete hypothetical unit source.

[[theory/models_computation/L9583_positive_unit_word_size_bounds/_index|L9583]]
gives M<2^p, X<2^k and 2X<3^k, with its qualified L328 input.
[[theory/models_computation/L9584_single_seam_cycle_descent_exclusion/_index|L9584]]
then proves that the single-seam divisor fails for every r under that
source hypothesis. In fact, no smaller integer cycle can retain a whole
source word. This does **not** refute the universal supplier: it is a
conditional exclusion, and the supplier is still target-equivalent by
its descent consumer and vacuity. No nonterminal unit integer cycle is
exhibited.

The [[research/models_computation/finite_binary_carry_surgery/whole_word_selection/affine_blocks/_index|affine block compiler]]
constructs exact native descents on three cyclic source languages.
[[theory/models_computation/L9595_native_affine_block_descent/_index|L9595]]
pays the complete edited divisor and every intermediate phase without
an odd-prime guard. Its remaining open input is coverage of an arbitrary
hypothetical unit source. The source-dependent compiler has successful
first tests on two additional tail pairs; neither the initial language
nor those repairs is universal. The
[[theory/models_computation/L9594_phase_quotient_support/_index|phase-quotient support theorem]]
also rules out sparse additive corrections while preserving dense and
scalar alternatives.

A complementary repaired sketch uses the
[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/height_transports/_index|complete height word and its ordinary source phases]]:

1. Encode the full type (p,k), including its torsion coordinate, in a
   height vector C and weighted ordinary phase vector U. The identities
   (K-3I)U=C and KC>=2C retain the complete source and divisor.
2. **Open:** select a nontrivial arithmetic transport to a positive
   dyadic vector with a native phase quotient. For positive mixtures,
   [[theory/models_computation/L9586_positive_height_transport/_index|L9586]]
   proves the word decoder and every complete phase cap automatically.
   Signed transports instead retain all decoder and cap inequalities.
3. [[theory/models_computation/L9587_two_phase_divisor_selector/_index|L9587]]
   gives a complete finite range and an exact source-phase divisor for
   the two-phase class. The threefold carry and signed constructions
   give native offset witnesses. None proves unit-source existence.
4. The positive source excess 2k-p excludes terminal outputs of the
   same type. Repeat an accepted output word enough times to exceed
   the source's displayed length, retaining its actual least period.
5. Invoke least maximum. This consumer is valid; the supplier in step
   2 remains target-equivalent, not a weaker keystone.

Two complementary constructions retain their own precise gaps.
[[theory/models_computation/L9585_whole_window_quotient_certificate/_index|L9585]]
gives the exact whole-window residual, every phase inequality and a
unique numerator decoder, but no source-forced nonzero valid quotient.
The [[research/models_computation/finite_binary_carry_surgery/whole_word_selection/bounded_quotients|highest-bit seed route]]
pays a bounded prefix, but not closed-source continuation to a smaller
nonterminal cycle. Neither gap is discharged by the height identities.

## What the construction tests decide

The [[research/models_computation/finite_binary_carry_surgery/whole_word_selection/window_repairs|window certificates]]
recover the required offset-235 r=1 example with a complete all-r cutoff,
and construct an offset-13 replacement with quotient -1, output maximum
842<2786, and displayed length 32>24. This repair survives the
M<2^p obstruction by changing source letters; it is not transfer to
offset 1. A valuation decoder supplies a word exactly when the actual
integer orbit has the requested endpoints and odd count. Removing the
offset division at s=1 leaves this word-existence condition.

The [[research/models_computation/finite_binary_carry_surgery/whole_word_selection/unit_exclusions|excluded repairs]]
include expanding mechanical connectors, single-valley connectors, and
an all-windings obstruction to pure balanced insertion on the offset-13
source. The same page retains reversal, transpose and displayed-period
counterexamples. These delimit specific methods, not all surgery.

The bounded-quotient first tests find actual smaller offset-13 cycles
both directly and after a transient. Other native offsets give no
success for those selected seeds. The bounded-quotient route still needs a theorem using the **entire
closed unit source**, beyond a bounded prefix, to force a capped
nonterminal continuation. Bidirectional source matching
has the exact joint cost 2^h 3^j<=M-1; it is not free extra information.

## Integrality and controls

The size estimate alone applies also to rational unit cycles. Ordinary
integrality enters nonzero differences divisible by 2^h, the integer
residual quotient, and the native orbit of a chosen seed. The complete
source equation D divides S is always retained. No density, independent
residue model or family of rational words supplies that hypothesis.

The terminal unit cycle stays terminal under (10)^r and highest-bit
deletion gives zero at its phases. The rational cycles through 19/5 and
5/7 fail the original all-r divisor. All four native nonterminal
3x-1/5x+1 controls also fail that divisor for every r. The more general
bounded-seed repair can descend from the 3x-1 cycle through 17 to its
actual cycle through 5; this is a valid control outcome, not a universal
unit-only proof. Any future supplier must distinguish the original
terminal cycle from other cycles and use closed unit injection.

## Evidence and standing

All results here are author-recorded. Run the window and seed evidence from the repository root:

    uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/whole_word_selection/evidence/main.py

The full default run includes the exact fixtures, finite window joins,
all finite valuation and orbit tests, and the complete bounded
offset-13 functional graph. The input witnesses and algorithms are
retained beside the entry point. Its success is not a proof of a
universal supplier, an independent review, or a literature novelty claim.

The separate height-transport entry point reconstructs its finite selectors,
full-modulus factor and signed certificates, and exact positive-cone
obstructions. Its [[research/models_computation/finite_binary_carry_surgery/whole_word_selection/height_transports/evidence/_index|evidence page]]
states the independent input domain and command.
