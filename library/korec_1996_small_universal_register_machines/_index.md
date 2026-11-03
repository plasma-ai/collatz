---
name: korec_1996_small_universal_register_machines
title: "Korec (1996): small universal register machines"
desc: |
  Main Theorem (a1) supplies the strongly universal U32: 32 nonhalting
  instructions, eight registers and one Stop state. Its statement and Figure 1
  support a numerical fixed-generator bound for class-transposition orbit
  undecidability; the universality proof is an external premise.
tags:
- collatz_computation
sources: []
license: reserved
created: 2026-11-03T00:00:00Z
updated: 2026-11-03T22:01:41Z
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
Printed page 267 is PDF page 1. The first page prints the Elsevier copyright
notice with all rights reserved. No redistribution license is established,
and no copy is retained in the repository.

## The consumed result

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

**Reading scope.** The opening definitions and Main Theorem (a1) were read in
the source text, and printed pages 268--269 were inspected as page images for
the statement and diagram. The diagram's register labels, instruction forms,
32 instruction states and unique Stop node were checked. The
[[../wiki/research/models_computation/ct_finite_orbits/evidence/verify/fixed_generators/report|independent
review of the consuming reduction]] also retains a transcription of the
instruction table for finite compiler checks. The theorem is consumed as a
published external premise; the proof in Sections 4--6 was not reconstructed
or independently verified.

## Mathematical use

[[../wiki/research/models_computation/ct_finite_orbits/fixed_generators|The
fixed-generator reduction]] wraps U32 in bounded simulation rounds and a fresh
clock, then encodes its undirected computation graph by individual class
transpositions. Only the fixed machine, input convention and instruction counts
enter the numerical bound. The wrapper establishes its own all-configuration
mortality property; it does not assume this property of U32.
