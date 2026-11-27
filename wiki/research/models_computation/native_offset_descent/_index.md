---
name: research/models_computation/native_offset_descent
title: "Native offset descent"
desc: "Source-dependent word replacements, exact whole-height charges and the open cyclic coverage problem for ordinary nonterminal cycles."
tags: []
sources: []
created: 2026-10-28T02:58:53Z
updated: 2026-10-28T14:05:01Z
---

# Native offset descent

[[research/models_computation/_index|..]]

[[research/models_computation/native_offset_descent/closed_decoders/_index|closed_decoders/]]: A source-dependent cut lattice removes an odd-prime residue from a delayed block construction; universal ordinary-source coverage remains open.

[[research/models_computation/native_offset_descent/evidence/_index|evidence/]]: Re-runnable exact block certificates, rational and control witnesses, finite exceptional tests and compressed integer carry prefixes.

[[research/models_computation/native_offset_descent/global_peak/_index|global_peak/]]: Conditional P/Q and R/Q cycle descent, an unbounded rational reverse family and the remaining ordinary-source coverage problem.

[[research/models_computation/native_offset_descent/inverse_covers/_index|inverse_covers/]]: Complete parametric inverse constructors and a fixed-state mixed-run extension, with rational minimax, local-peak and resonant-integrality boundaries.

[[research/models_computation/native_offset_descent/repairs|repairs]]: Two additional descent dictionaries, exact normalization barriers, height counterexamples and the failed repeated-shift decoder.

***

The target is exclusion of positive ordinary nonterminal $3x+1$ cycles.
The construction seeks a smaller complete cycle from a hypothetical cycle
of least whole maximum $M=\max_i(3x_i+1)$. The target remains open.

## Sketch and standing

1. Choose a globally least whole maximum among hypothetical nonterminal
   integer cycles. This uses well-ordering, not a census of known cycles.
   Put $n$ for its odd-step count and $E$ for the exponent sum. Multiplying
   its equations gives $3^n<2^E<4^n$, since every label exceeds one.
2. Retain the exact native branch of
   [[theory/models_computation/L8000_native_binary_neighbor_branch/_index|L8000]],
   which supplies a finite excursion, not a closed target cycle.
   [[theory/models_computation/L8001_matched_family_renewal_obstruction/_index|L8001 blocks automatic stable renewal]].
3. [[theory/models_computation/L9683_exceptional_native_order_criteria/_index|L9683 reduces the canonical exceptions to exact divisor tests]].
   **Open:** solve the allowed parameter sets and connect them to source
   closure. Neither finite absence nor an empty exceptional domain supplies
   a cycle decoder.
4. Replace cyclic source blocks directly through $u=(x+d)/2^{v_2(x+d)}$.
   [[theory/models_computation/L9684_integer_offset_block_descent/_index|L9684 proves native decoding, cyclic joining and full height descent]]
   for an explicit offset-three dictionary. The
   [[research/models_computation/native_offset_descent/repairs|minus-one and minus-nine extensions]]
   give additional conditional languages. **Open:** every globally
   least-height source must admit one of these covers, a larger compatible
   cover, or a complementary construction.
5. The $B/G$ sublanguage reaches the critical exponent range:
   [[theory/models_computation/L9685_balanced_offset_rational_family/_index|L9685 constructs rational calibrations with unbounded minimum]].
   These avoid both canonical exceptions. They supply no ordinary integer
   source and do not close the coverage gap.
6. [[research/models_computation/native_offset_descent/global_peak/_index|Global-peak constructions]]
   supply two more complete conditional languages. L9687 maps every P/Q
   cover to W/G even though individual Q replacements increase their
   charge. L9689 maps every R/Q cover through two native cut states, using
   incoming congruences and telescoping changes in block type. This treats
   the binary R/Q targets of the B/G constructor. **Open:** force an
   arbitrary least-height source into a compatible covered language or
   supply a complementary construction; no target-renewal theorem is assumed.
7. [[research/models_computation/native_offset_descent/inverse_covers/_index|Closed inverse covers]]
   supply a parametric four-rule construction and a compatible mixed-run
   extension. Their inverse height bound holds on the entire positive
   rational covered domain. Ordinary inverse cuts require an exact residue
   or a coprime conductor certificate. **Open:** source-forced image
   coverage and these inverse residues; local balanced integer paths and
   rational height thresholds do not supply them.
8. A universal constructor of a smaller positive ordinary nonterminal cycle
   contradicts step 1. Such a universal supplier is equivalent to the target
   by well-ordering in one direction and vacuity in the other. It is not a
   strictly weaker keystone. Terminal auxiliary cycles do not meet this
   consumer without a separate faithful recovery argument, as
   [[theory/models_computation/L8002_terminal_block_completion/_index|L8002's terminal completions illustrate]].

## Next link

The hardest open link is a source-dependent *cyclic cover* with native target
paths, preserved count and exponent totals, and a strict bound on every
production. Fixed-offset reapplication fails at explicit numerator peels.
Synchronized states $y=(x+d)/2^w$ obey

$$
w'=w+b-a,\qquad d'=(3d+2^w-1)/2^a.
$$

Intermediate states with $w=0$ and even $d$ are necessary even for the
successful $B$ block. Long ascents need unbounded states, and
[[theory/models_computation/L9686_compressed_native_carry_prefix/_index|L9686 compresses one infinite family and controls its whole prefix]].
Its next native exponent is known exactly, but its initial height bound
[[research/models_computation/native_offset_descent/global_peak/limits|fails under unrestricted continuation]].
The R/Q native-state construction supplies an all-run cyclic replacement
on that complementary language. The next extension chooses affine cut
states from incoming suffix and outgoing cylinder congruences, allows
telescoping edge-type changes, and bounds target charges by a global
source peak. The
[[theory/models_computation/L9693_parametric_native_inverse_descent/_index|complete parametric inverse family]]
and [[theory/models_computation/L9694_fixed_state_mixed_run_descent/_index|fixed-state mixed-run decoder]]
give positive first tests of closed word selection with global charges.
General ordinary-source selection for those states is open.
The complementary
[[research/models_computation/native_offset_descent/closed_decoders/_index|source-closed delayed decoder]]
uses the ordinary cut lattice for $A=(1,2),B=(1,2,4)$ to make one
cut transformation integral without an odd-prime residue. Its unbounded
short-gap rows and compatible BBAB row give strict complete descent.
The remaining input is a source-forced cyclic partition, particularly
at the uncovered adjacent-B patterns and outside that alphabet.
The necessary arithmetic filter
[[theory/models_computation/L9690_odd_order_valuation_filter/_index|L9690]]
strengthens the exceptional-order branch without supplying that selector.

## Integrality and controls

Ordinary integrality supplies positive odd cut labels and the real lower
bounds from exact source cylinders. Positive rational labels, even all above
one, do not suffice: the $680/47\to716/47$ whole-height counterexample
in the repairs page violates the blanket rational extension.

The formulas use the coefficient three and the additive constant one.
At the successful integer input $19$ for source block $(1,3,1)$, the first
valuation is one for $3x+1$, five for $5x+1$ and three for $3x-1$.
The same block certificate therefore does not hold for the control maps.
The exact evidence also retains both positive $5x+1$ cycles, both signed
cycles, terminal repetitions and both directions of the matched-width
rational height test. Known-cycle lookup never decides unknown orbit fate.
