---
name: research/models_computation/exact_invariants_and_burst_ranks/rational_shadows/evidence
title: "Exact rational-shadow and packet evidence"
desc: "Integer and rational checks of local accounting, literal packet constructions, finite plateau inputs, and a compressed height counterexample."
tags: []
sources: []
created: 2026-10-26T13:13:18Z
updated: 2026-10-26T13:28:19Z
---

# Exact rational-shadow and packet evidence

[[research/models_computation/exact_invariants_and_burst_ranks/rational_shadows/_index|..]]

[[research/models_computation/exact_invariants_and_burst_ranks/rational_shadows/evidence/main.py|main.py]]: ...

***

From the repository root:

    uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/rational_shadows/evidence/main.py

The full check normally takes a few seconds. It uses only the standard
library and the repository Checker harness. The default is complete;
--verbose prints every named obligation. Checks remain active under
optimized Python. No giant source for the height counterexample is
materialized, and no files are written by the checker.

The accounting module tests 1023 inverse words of lengths zero through
nine, the exact local rational cocycles, positive prefix anchoring,
whole-prefix cofactors, real return-interval overlaps and a fixed-source
counterfamily that deliberately omits literal-word membership. It also
checks the full 3n-1 cycles through 5 and 17 and the 5n+1 cycles through
13 and 17. These finite identities calibrate the displayed proofs;
their enumeration does not prove the universal global budget.

The packet module constructs twelve all-3 tail lifts and twelve
installations below four distinct prefixes. It materializes the first
two distinguished positive sources and verifies their compressed long
odd runs and literal return tails. Larger exponents use exact modular
certificates supported by the universal integer construction.

The required inputs in assets/literal_plateaus.json are the exact
sources, words, least representatives and return states for the one-
and two-unpaid-return counterexamples over {3,4}. They were found by
finite binary word enumeration; their verification replays only the
retained witnesses and claims no maximal packet length.

The input in assets/height_witness.json is the exact exponent and
valuation selected by finite binary lifting. It specifies the positive
integer by N=(680*2^h-13)/9. The checker verifies its congruences,
exact extra odd-run length and strict cancelled inequality, with
small complete prefix calibrations. It does not rerun the discovery
search or infer a universal estimate on the binary digits of a
2-adic parameter. All universal quantifiers rest on the proofs of
L5116-L5118; L5119 uses the explicitly retained finite certificate.
