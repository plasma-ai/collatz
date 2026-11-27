---
name: theory/models_computation/source_elimination/L10366_odd_power_three_odd_terminals
title: "Odd power heads with at most three odd steps to the first 1"
desc: "For odd m>=1, the first-hit word of 3^m-1 uses at most three odd letters exactly when m is 1 or 3."
tags: []
sources: []
id: L10366
statement: >-
  For every positive odd integer m, the shortcut 3x+1 orbit starting at
  3^m-1 first reaches 1 using at most three odd steps if and only if
  m=1 or m=3. For m=1 the native first-hit word is E, and for m=3 it
  is EOEEOEEE. For m>=5 no word ending at its first 1 can have zero,
  one, two or three odd letters. This does not assert termination
  for any other m or bound the number of odd letters of its orbit.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T08:40:00Z
updated: 2026-10-28T08:57:21Z
---

# Odd power heads with at most three odd steps to the first 1

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L10366_odd_power_three_odd_terminals/_proof|_proof]]: For odd m>=1, the first-hit word of 3^m-1 uses at most three odd letters exactly when m is 1 or 3.

[[theory/models_computation/source_elimination/L10366_odd_power_three_odd_terminals/evidence/_index|evidence/]]: Recompute the owning claim's exact witnesses and finite reductions.

***

The [proof](_proof.md) first uses
[[../library/bennett_2001_pillai_exponential_equations/_index|Bennett's
Proposition 2.1 specialized to bases 2 and 3]] for at most two odd letters.
For the third odd letter it combines
[[../library/yu_1999_padic_logarithmic_forms_ii/_index|Yu's Theorem 1
with its p=2 field hypothesis]] and
[[../library/matveev_2000_linear_forms/_index|Matveev's Corollary 2.3
for two real logarithms]] with exact finite reductions.

The source-dependent carry is retained throughout. The proof reduces
m first to m<2^48, then uses 48 exact modular roots and a certified
rational logarithm enclosure to obtain m<77. The remaining 36 odd
m from 5 through 75 are checked by native integer arithmetic.

**Standing.** Author-recorded proof, tier 0. The published inputs'
statements and substitutions are explicit; their proofs are not
independently reconstructed. The finite check is not a proof of those inputs.

## Controls and integrality

The valuation a=v2(m+1), the next forced valuation b and the positive
carry C_ab belong to one ordinary positive integer 3^m-1. The
archimedean comparison excludes arbitrary 2-adic solutions. Changing
the affine constant or multiplier changes the terminal equation.
The retained 3x-1 and 5x+1 cycles survive; no universal termination
principle is inferred from this bounded terminal class.

## Roadmap

This settles the stated terminal class. [[theory/models_computation/source_elimination/L10367_fixed_odd_count_terminal_finiteness/_index|The fixed-count finiteness result]] explains why repeating a bounded-odd-count census
does not by itself cover the family. A complete incoming-word construction
must accommodate unbounded terminal complexity.
