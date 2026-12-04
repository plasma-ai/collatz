---
name: theory/models_computation/L10968_ternary_pattern_bank_separator
title: "A ternary pattern bank has an exact separator"
desc: "An eleven-row integer dual excludes a precise 1561-column ternary bank on the retained ordinary domain."
tags: []
sources: []
id: "L10968"
statement: "On the 1294 literal odd-unit rows retained in L10953, no nonnegative real combination of the 1561 halted canonical LSB-first ternary features consisting of the constant, all 39 pattern counts of lengths one through three, and all 39^2 ordered occurrence-pair counts with first start less than second start pays every required margin. The retained eleven-row integer dual has total margin 14 and every column price at most zero."
status: "proved"
tier: 0
depends_on: ["L10953"]
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T11:09:55Z
---

# A ternary pattern bank has an exact separator

[[theory/models_computation/_index|..]]

[[theory/models_computation/L10968_ternary_pattern_bank_separator/_proof|_proof]]: Integer separation of the named bank and a scoped bounded-edit steering counterexample.

[[theory/models_computation/L10968_ternary_pattern_bank_separator/evidence/_index|evidence/]]: Solver-free exact replay of all columns, all ordinary paths, the steering boundary and complete native cycles.

***

**Standing.** Author-recorded, tier 0. The exact integer certificate
is replayable without a solver. No independent verification is claimed.

**Conventions.** Read the source's canonical ternary word LSB first. The
bank contains the halted constant, occurrence counts for every ternary
pattern of lengths one through three, and every ordered pair of pattern
occurrences with start positions i<j. Occurrences may overlap; the two
patterns need not differ. Every feature is zero at n=1. There are
1+39+39^2=1561 columns, all finite natural source-word readouts.

**Dependency role.**
[[theory/models_computation/L10953_correlated_joint_bank_certificates/_index|L10953 supplies the unchanged 1294 literal ordinary rows]],
including their exact endpoints and required margins. The certificate uses
eleven of those rows and checks all 1561 columns, with total margin 14 and
maximum price zero. No nonnegative combination can pay even those eleven
rows, hence cannot pay the full domain.

The [proof](_proof.md) states the separation argument and an elementary
limitation on bounded-width ternary residue steering. The
[evidence](evidence/_index.md) validates the rows, the complete feature list,
every exact price, the steering instances and four complete native cycles.

**Scope.** This excludes only the stated bank. It assumes no finite ternary
source/image transducer closure and does not exclude arbitrary ternary
readers. The separate
[[theory/models_computation/L10967_finite_natural_binary_payer_obstruction/_index|binary representation barrier]]
has different hypotheses. No ordinary infinite survivor or full rank is supplied.

## Roadmap

The finite-bank infeasibility is closed at author standing. Arbitrary
nonlinear ternary payers, any needed arithmetic closure and complete terminal
cones remain open. The
[[research/models_computation/correlated_arithmetic_readouts|whole-integer sketch]]
records why these tests are not a replacement construction.
