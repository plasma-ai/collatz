---
name: research/models_computation/finite_binary_carry_surgery/whole_word_selection/affine_blocks
title: "Source-dependent affine block selection"
desc: "Exact native descent on three source block languages, phase-quotient support restrictions, and the open coverage step for an arbitrary unit cycle."
tags: []
sources: []
created: 2026-10-28T12:40:00Z
updated: 2026-10-28T16:05:50Z
---

# Source-dependent affine block selection

[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/_index|..]]

[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/affine_blocks/evidence/_index|evidence/]]: Recomputed exact word, ideal, compiler, native-phase and complete-height checks, with all finite domains and fixed witnesses retained in executable inputs.

[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/affine_blocks/phase_quotients|phase_quotients]]: Full-support corrections replace sparse ones, while exact norm and associate-class counterexamples delimit what arithmetic classification can supply.

[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/affine_blocks/scalar_repairs|scalar_repairs]]: A complete-source 29/23 edit pays its native and height costs conditionally; additive and longer-run first tests identify the arithmetic repaired by dyadic affine maps.

[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/affine_blocks/scope_and_coverage|scope_and_coverage]]: Native resonance witnesses, an all-tail exclusion for the first map, a finite changing-offset failure, and two successful changes of affine slope.

[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/affine_blocks/seam_arithmetic|seam_arithmetic]]: The exact adaptive-seam residue retains its word-dependent numerator, and gcd bounds alone neither classify transfer nor produce a native output.

***

## Target and current construction

The target is the absence of a nonterminal positive integer 3x+1
cycle. Assume such a cycle of least complete maximum M. A construction
from its one complete word must produce a native, nonterminal cycle
with every phase below M. Increasing displayed length by repeating
that output is allowed; its least period need not increase.

[[theory/models_computation/L9595_native_affine_block_descent/_index|L9595]]
pays all these obligations on three explicit source languages. With
U=110111011101, it replaces blocks U0^e using a dyadic affine map
at their actual ordinary integer anchors. The main map is

    H_s(X)=(59X+39s)/32, e in {0,2,3}.

Its exact full-word relation is 32S_v=59S_w+39D. The source's literal
congruence X=1115s modulo 4096 makes the output integral, including
every native parity. For N the largest block anchor, the complete
maximum decreases by (891N+1863s)/512. This remains valid when D
shares the primes that obstruct the scalar constructions in
[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/affine_blocks/scalar_repairs|scalar repairs]].

The full argument has the following standing:

1. Choose a nonterminal unit cycle of least complete maximum: valid
   under the contradictory hypothesis.
2. **Open:** use the entire source to force a cyclic block language
   admitting the affine compiler, or another source-selected native
   construction. No theorem forces the stated U languages.
3. On any of the three stated languages, construct the exact affine
   map and literal target blocks: proved in L9595.
4. Pay the whole divisor, all native parities, every phase cap, and
   unit nonterminality: proved for those languages.
5. Repeat the accepted word if needed and contradict least M: valid.

The universal supplier remains equivalent to the target by this
consumer and vacuity. The partial block theorem is not advertised as
an independently confirmed weaker keystone. The ordinary-error collar of
[[theory/models_computation/L9590_finite_ordinary_error_carries/_index|L9590]]
retains its own nonemptiness gap; the block construction does not prove
that a collar seed closes.

## A finite compiler from two block lengths

Let a shared source prefix have length h, k ones and numerator C,
and set A=3^k. A block with e trailing zeros maps its anchor to
(A X+C s)/2^(h+e). Seek H_s(X)=aX+bs and a literal target of the
same length and odd count, with numerator B_e. The exact equation is

    B_e=aC+(2^(h+e)-A)b.

For e0<e1, two candidate target numerators determine

    b=(B_e1-B_e0)/(2^(h+e1)-2^(h+e0)),
    a=(B_e0-(2^(h+e0)-A)b)/C.

Enumerate the two finite word sets, retain dyadic a,b, then test the
entire source parity congruence and all affine phase inequalities.
This constructs targets from a source grammar; it does not assume a
smaller target cycle has already been supplied. It also proves no
general existence theorem for other grammars.

For U and tails {2,3}, the exact compiler finds 349 positive dyadic
coefficient pairs, 90 integral on the common prefix class, and 16
passing its strict local cap criterion. The native residue is
1115 modulo 4096. The stronger residue 5211 modulo 8192 would force
an odd endpoint immediately after U, and is invalid as a common
assumption when the zero tail varies.

The short tests using prefix 1101 and tails {0,1}, and prefix
(1101)^2 and tails {1,2}, find no accepted local-cap map. These
are finite failures for those grammars, not a general obstruction.
The [[research/models_computation/finite_binary_carry_surgery/whole_word_selection/affine_blocks/scope_and_coverage|tail repairs and coverage tests]]
give two further successful slopes and the exact limits of the first.

## Arithmetic consequence

The scalar map 29X/23 and its longer-run replacement both need an
odd-prime divisibility guard. L9595 replaces that guard by the actual
dyadic prefix congruence of one ordinary source, and proves the full
edited modulus without assuming any gcd is one. Its finite native
examples include simultaneous failures of both earlier guards.

The global polynomial rigidity in
[[theory/models_computation/L9592_polynomial_intertwiner_rigidity/_index|L9592]]
does not exclude these maps. Here the intertwining acts on selected
finite blocks and a prescribed source congruence class, with lengths
depending on the tail. It is not a fixed-speed identity on every
ordinary positive integer.

The remaining distance is source coverage. Enlarging a terminal
insertion range, optimizing an already supplied target, or tabulating
more rational necklaces does not settle that quantifier. A next use of
the compiler must identify structure forced by an arbitrary complete
unit source, or supply compatible maps on its actual cyclic sequence
of blocks. The successful two-tail repairs are evidence that changing
the affine slope can repair specific holes, not evidence of universal
coverage.

The [[research/models_computation/finite_binary_carry_surgery/whole_word_selection/centered_states/_index|centered-state construction]]
removes the restriction to a fixed parsing library, permits closure
after more than one source traversal, and proves two further
conditional expanding grammars. Its exact tail and placement
counterexamples leave the same arbitrary-unit-source forcing step open.

## Integrality and controls

Ordinary integrality enters twice: the anchors satisfy a congruence
in ordinary integers, and sS_w=DX is the full source equation.
Rational unit cycles and offset-normalized examples supply neither
an ordinary unit source nor its required conclusion.

The terminal word 10, rational words 11100 through 19/5 and 1100
through 5/7, and the four native 3x-1/5x+1 controls do not contain U
in their periodic words. The main theorem also uses positive offset
and the multiplier 3 explicitly. The original all-r divisor exclusions
are retained in the evidence and in
[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/affine_blocks/seam_arithmetic|seam arithmetic]].

All claims remain author-recorded. The
[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/affine_blocks/evidence/_index|evidence entry point]]
reconstructs the fixed witnesses, finite compiler domains and stated
arithmetic comparisons from their inputs; no success cache is used.
