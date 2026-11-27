---
name: research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/evidence
desc: "Re-runnable exact pair, cut, time-sum, fixed-source and binary-block certificates with explicitly finite coverage."
tags: []
sources: []
created: 2026-10-28T15:30:00Z
updated: 2026-10-28T17:25:07Z
---

# research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/evidence

[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/_index|..]]

[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python -O wiki/research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/evidence/main.py
```

The default is the full declared certificate; there is no reduced quick mode.
Runtime is a few minutes for the inherited certificates plus the carry-credit checks. Only Python's standard library and the repository
Checker/evidence_parser are used. All decisive arithmetic uses integers,
Fraction, and 160-bit integer fourth-root brackets with checked fourth powers.
Checks remain active under python -O, and every failure exits nonzero.
Rounded diagnostics are written only to ignored output/ and are never inputs.

The energy module reconstructs every canonical source at input depths 0..14,
with four-suffix terminal depth at most 16. It verifies the actual and frozen
old-pair comparisons, complete signed forcing and finite absorption, and fresh
pair budgets. Small cases also compare an independent quadratic pair sum.
The rows module checks the source41, exact eleven-source phase-prefix and
dyadic-band witnesses. The atomic module retains all four children at states
r=1,2,7 with q=3^(h+1), h=1,2,4,8,16, and checks source149's reached state.

The cumulative module certifies both the frozen n13 and actual n14 weight
counterexamples. The source_time module checks all 32767 original-source
prefixes through input depth14, using complete second-copy laws, and the
positive instantaneous cut47. The cuts module checks 25 literal identities
at input depths 0,1,4,8,14 and cuts 2,5,31,47,95, including the positive leakage,
its upper bound and the signed fair remainder. No extraction or execution of
another script's source text is used: utilities are ordinary local imports.

Fixed first-copy domains are separate from the complete-tree domain.
The original sets {27}, {31}, {27,31}, (16,32] and {41,47} are tested at
H=0,22,55,120,400,2000, preserving endpoints and diagonals. Moving all-odd
sources at H=22,55,120 test only uniformity. The record module checks 129
record times for 25 fixed starts and the six counting residue cells. The
binary module checks 1259 distinct prefixes for 16 fixed starts, and finite
block lengths 1,2,3,8,16 with constant, alternating and popcount-parity choices.
Every parity, endpoint, center bound, input valuation and squared energy ratio
is exact. These are finite changing-source tests, not one infinite orbit.

The fixed_tail module recomputes the 16 fixed trajectories 2,5,...,47 through
their common cycle entry at time 68 and both subsequent cycle phases. It
checks the rational geometric envelope and the strict constant 4730649 in
L10435. The analytic companion-kernel estimate in that proof, rather than a
larger tree census, supplies the all-horizon conclusion. It is not a proof
for an arbitrary untested original source. The native minus-cycle and the
five-map loss of fair decay are retained as controls.

The carry-credit modules have an explicit restricted entry point, which omits
unchanged inherited certificates while rerunning the cut-47 cycle certificate:

```sh
uv run --no-sync python -O wiki/research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/evidence/main.py --carry-credit-only
```

The credit module evaluates the complete n=14 four-child laws at cuts
2,5,31,47,95, including actual fair packets, ideal fair packets, carry loss,
the terminal subtraction and literal leakage. It checks the corrected
identity and the frozen-phase counterexample. The boundary module checks all
twelve rational child-count inequalities and twenty-five complete packet
bounds at n=0,1,4,8,14 and those same five cuts, including source births.

The credit_tail module enumerates exactly 32768 companions through 98303
at H=22,26,28,55, with first-copy cut 47. It keeps the COMPLETE terminal
mass kappa^n. The analytic inverse-square tail bound in L10694 includes
every unenumerated companion. It certifies the positive corrected debt
at n=26 and failure of every nonnegative correction paid solely from
the remaining boundary budget. This infinite-tail completion, rather than
an unchecked larger census, makes the witness a complete-law witness.

The credit_controls module retains the normalized state (7,9) reached by
149 at depth 6, reruns the exact all-horizon cut-47 reduction inputs,
checks original endpoints 27,31,41,47 at H=22,55,120,400,2000, and checks
canonical moving all-odd sources at H=12,16,20,24. It also checks the
native minus-cycle and the five-map loss of fair decay. The module inputs
are explicit integer constants; no previous output or scratch path is read.

The proofs, refutations and finite certificates are author-recorded only.
No test here establishes L10695, L10434, L10424, L7799 or L529, or independently
verifies L6000. No external source result is imported as an unproved premise.
