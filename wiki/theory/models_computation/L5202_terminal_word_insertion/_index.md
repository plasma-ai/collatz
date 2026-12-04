---
name: theory/models_computation/L5202_terminal_word_insertion
title: "L5202: terminal-word insertion gives conditional maximum descent"
desc: "Appending copies of the literal 10 itinerary strictly lowers every cycle maximum whenever an explicit odd divisor condition gives an integer output."
tags: []
sources: []
id: L5202
statement: "Suppose a nonterminal positive integer shortcut 3x+1 cycle starts at its minimum X and has parity word w of length p with k odd letters. Put Q=2^p, A=3^k and D=Q-A. For each r>=1 the fixed candidate of w(10)^r is Z_r=1+3^r D(X-1)/(4^r Q-3^r A). All its phases are positive, its maximum is strictly smaller than the source maximum, and it is integral exactly when 4^r Q-3^r A divides D(X-1). Whenever integral, it is a literal nonterminal positive integer cycle. For r=1 the condition is equivalently 4Q-3A divides X-1."
status: proved
tier: 0
depends_on: []
created: 2026-10-26T12:16:17Z
updated: 2026-10-28T03:18:55Z
---

# L5202: terminal-word insertion gives conditional maximum descent

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5202_terminal_word_insertion/_proof|_proof]]: The terminal affine contraction gives the fixed candidate, strict maximum bound, and exact integrality condition.

***

The shortcut map is n/2 on even n and (3n+1)/2 on odd n.
The word 10 means applying the odd branch and then the even branch.
It fixes 1 and has affine formula H(z)=(3z+1)/4.
Candidate phases are initially rational; their odd denominators make
their prescribed parities literal in the 2-adic sense.

The [proof](_proof.md) shows D>0, positivity, the maximum bound,
the exact integrality test, and nonterminality. The new displayed word
has length p+2r; its least period need not equal that length.

**Standing.** Proved at author-recorded tier 0. No independent
verification is asserted. The existence of an r meeting the divisor
condition for a hypothetical nonterminal integer source is open.

## Verification

Read the proof and run the rational and offset-family controls from the
repository root:

    uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/evidence/main.py

The successful integer fixture has offset 235 and is explicitly outside
the unit-offset hypothesis. It tests the algebra, not existence of a
nonterminal unit-offset source.

## Roadmap

The conditional descent is closed at author standing.
The [[research/models_computation/finite_binary_carry_surgery/arithmetic_repairs|whole-word repair analysis]]
retains the open integer-selection obligation and the controls that
defeat a parameter-independent selection argument.

[[theory/models_computation/L9584_single_seam_cycle_descent_exclusion/_index|The source-size exclusion]]
proves, with its qualified effective power-separation input, that under
the nonterminal unit source hypothesis every displayed divisor condition
fails. This conditional exclusion does not refute the universal supplier:
the supplier is still equivalent to excluding such sources. The
[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/_index|long-window construction]]
keeps this logical distinction and changes source letters to escape the
complete-source-factor obstruction.
