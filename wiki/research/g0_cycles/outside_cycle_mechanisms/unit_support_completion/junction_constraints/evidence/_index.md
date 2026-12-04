---
name: research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/junction_constraints/evidence
desc: |
  Exact ordinary and rational control rows, full-index witnesses, elliptic operations and finite Hermite approximation checks.
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T20:46:02Z
---

# research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/junction_constraints/evidence

[[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/junction_constraints/_index|..]]

[[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/junction_constraints/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python wiki/research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/junction_constraints/evidence/main.py

The default run checks the twenty-row all-fundamental ordinary window,
the half-proper ordinary triple, all four native control cycles, both
literal rational cycles and offset clearings, 867 dyadic identities,
31 divisible but nonsquare candidates in the declared finite domain,
44 fixed-index residue screens, the rational group law and fivefold
denominator examples, the three diagonal-pencil interfaces, and the exact
modular counterexample to extra dyadic divisibility. It checks integer
constants used in the uniform finite bound.

For c=2,4,16 it independently builds Padé forms through degree eight and
Hermite residue forms through degree six, checking agreement, integral
scaling, the specified determinant samples and coefficient inequalities.
SymPy performs exact rational polynomial arithmetic; it supplies no
unproved integral-point classification. No finite test stands for an
unbounded approximation theorem or a source-forcing result.

Inputs and domains are explicit in the helpers. The entry point reads
no cached output and writes disposable summaries only under ignored
`output/`. Every failed obligation raises or returns failure under both
ordinary and optimized Python.


The return-arithmetic helpers additionally rebuild all 120 repeated-word
representatives and 80 independent full-index checks; the raw-conductor
counterexample and principal norm-47 ideal witness; 494 reduced-denominator
prime occurrences; exact monomial radical products and 1278 adjacent-swap
identities; the three explicit power-ring cofactor controls and the ordinary
7->11->17 baseline twist; and all native and rational endpoint controls.

The integral helpers construct all 224 asymmetric degree triples, all
nine row-content tests, and both saturated polynomial modules through
degree eight. Every Smith and unimodular basis identity is checked exactly.
The eight frozen weighted bases in `assets/weighted_bases.json` are exact
inputs, not success summaries: their basis changes, independence and
approximation errors are recomputed. The checker verifies the sharp signed
inequalities on the declared 39990,5704,39990 finite triple domains, rejects
the coarse-tube false candidates, and retains the non-native conic control.
It rederives the cubic division polynomials and checks their root-free
modular certificates for divisors three and five.

For L10650 the external input is Matveev's published Theorem 2.1 in its
explicitly proved specialization. The checker verifies the rational
120-term logarithm enclosures, the fixed coprime reduction pair, the
numerical global ceiling, and all 44 terminal integer cases. It also
checks all 165656 declared block exchanges, their eight nonzero paid
defects, the four retained negative-defect witnesses, their exact cycles
and their minimum comparisons. This finite block test supplies no ordinary
source selector.

Dependencies are the project Python environment, SymPy and gmpy2. All
mathematical decisions use integers or rational intervals; decimal logarithms
only format displays. Allow several minutes for the full run on a recent
workstation. There is no quick subset, external service, algebra-system
integral-point oracle, or dependency on disposable scratch. No finite
approximation or word grid is interpreted as a uniform classification.
