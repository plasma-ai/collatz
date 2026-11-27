---
name: korec_1996_small_universal_register_machines
title: "Korec (1996): small universal register machines"
desc: |
  Two-counter universality, the prime-existence lemma and the universal
  machines U19 and U32 are the external premises of the fifteen-,
  sixteen-, 26- and 960-generator class-transposition reductions preserved
  in examination snapshots; the canonical twelve-generator bound imports
  Conway's FRACTRAN universality instead.
tags:
- collatz_computation
sources: []
license: reserved
created: 2026-11-03T00:00:00Z
updated: 2026-11-10T23:35:50Z
---

# Korec (1996): small universal register machines

[[_index|..]]

***

## Source and access

Ivan Korec, *Small universal register machines*, Theoretical Computer Science
168 (1996), 267--301, DOI
[10.1016/S0304-3975(96)00080-1](https://doi.org/10.1016/S0304-3975(96)00080-1).
The publisher's 35-page scan is accessible through
[the Carnegie Mellon hosted copy](https://www.cs.cmu.edu/~cdm/resources/Korec1996-small-universal-RM.pdf).
Printed page 267 is PDF page 1. The first page, read on 2026-11-10, prints
"© 1996—Elsevier Science B.V. All rights reserved". No redistribution license
is established, and no copy is retained in the repository.

## Universal machines and input coding

Main Theorem (b3), printed page 268, gives the universal machine U19 displayed
in Figure 6, page 294. It uses registers R0,R1,R2,R4,R5,R6,R7, has 19
nonhalting instructions and one Stop state. Section 7, page 293, explains the
omission of R3. Its instructions increment a register, test it, or combine a
zero test with decrement on the positive branch.

Definition 2.3(v), pages 275--276, supplies total computable functions f,g,h
with phi_e(y) = f(Phi_U19(g(e),h(y))). The explicit totality requirement matters:
with the unique Stop exit, halting on the prescribed input (g(e),h(0)) is
equivalent to phi_e(0) being defined. Thus this fixed machine has an undecidable
halting problem even when its second input is fixed. The reduction can also
take both input coordinates as parameters, avoiding the need to compute h(0).

Each reduction this card names is one of the fifteen-, sixteen-, 26- and
960-generator class-transposition reductions preserved as examination snapshots
beside their reports; the canonical
[[../wiki/research/models_computation/ct_finite_orbits/fixed_generators|twelve-generator
reduction]] imports [[conway_1987_fractran/_index|Conway's FRACTRAN
universality]] instead. The
[[../wiki/research/models_computation/ct_finite_orbits/evidence/verify/fixed_16/report|sixteen-generator
examination]] records a reduction that consumes U19 universality, contracts
finite instruction paths, eliminates a predictable input-transfer loop and
omits terminal edges. Its finite-budget argument handles arbitrary source
configurations separately from the source theorem. The
[[../wiki/research/models_computation/ct_finite_orbits/evidence/verify/fixed_26/report|twenty-six-generator
examination, which also consumes U19 universality through the Definition 2.3(v)
coding and Figure 6]] records the 26-generator reduction.

## Two-counter programs and arithmetic instruction coding

The
[[../wiki/research/models_computation/ct_finite_orbits/evidence/verify/fixed_15/report|fifteen-generator
reduction and its examined subject]] consumes two different source interfaces.
Section 2.2.12, printed page 274, recalls universality of the R2 instruction model, using two
decrement-test instructions and simultaneous increment, with powers-of-two
input/output coding. The reduction also gives explicit macros from ordinary
two-counter instructions and loads finite inputs by a prefix.

Lemma 6.1, printed page 288, supplies separated primes whose multiples count
selected nondivisors. The reduction uses its prime-existence assertion with
c=3 and program length K>1. It searches for a tuple satisfying the four
required inequalities and forms a CRT integer whose selected nondivisor
remainders store instructions. The last two inequalities in the source serve
an initial jump prefix that this reduction does not need. The displayed
second sum in the lemma has upper index s although only p1,...,pK are defined;
the reduction explicitly uses K, as required by the subsequent counting
argument on page 289. This is a local transcription correction, not a
published erratum.

The modified thirteen-branch interpreter is defined and proved directly in
the consuming argument. Its universality is not inferred from the source's
unmodified U19. Its
[[../wiki/research/models_computation/ct_finite_orbits/evidence/verify/fixed_15/report|independent
examination]] checked these interfaces against the primary PDF, including
visual inspection of printed pages 274, 288 and 289. The examination also
found a numerical discrepancy in the unused Example 6.3 on page 292; its
report records the exact prime prescription and counts. That example is not
an input to the reduction. The general existence assertion is imported, and
its proof has not been independently reconstructed here.

## The stronger input convention for U32

The definition on page 268 calls a register machine M strongly universal if
there is a total recursive function g such that

\[
\phi_e(y)=\Phi_M^2(g(e),y)
\]

for an admissible enumeration of the unary partial recursive functions. Inputs
occupy R1 and R2, the other registers start at zero, and the output is in R0
(page 267).

Main Theorem (a1), page 268, asserts a strongly universal machine with 32
instructions of three kinds: increment a register; decrement a register,
leaving zero unchanged; and test a register for zero. Figure 1, page 269,
displays U32 with instruction states q1,...,q32, one Stop node, and registers
R0,...,R7. Fixing the second input at zero gives an undecidable halting set
as the first input varies: use the recursive substitution n = g(e).

**Read status: claims checked; proof not verified.** The opening definitions and
Main Theorem (a1) were read in the source text, and printed pages 268--269 were
inspected as page images for the statement and diagram. The diagram's register
labels, instruction forms, 32 instruction states and unique Stop node were
checked. The
[[../wiki/research/models_computation/ct_finite_orbits/evidence/verify/fixed_generators/report|independent
review of the consuming reduction]] also retains a transcription of the
instruction table for finite compiler checks. The theorem is consumed as a
published external premise; the proof in Sections 4--6 was not reconstructed or
independently verified.

The U19 definition and theorem statement were read in text, and Figure 6 was
inspected as a page image. The instruction graph and unique Stop exit were
checked directly. The source's universality proof, including the construction
of its total coding functions, remains an external premise.
