---
name: research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/evidence
desc: "Exact finite harmonic witnesses and terminal exchange checks, with explicit full and reduced domains."
tags: []
sources: []
created: 2026-10-28T10:00:00Z
updated: 2026-10-28T10:17:10Z
---

# research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/evidence

[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/_index|..]]

[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/evidence/main.py|main.py]]: ...

[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/evidence/produce.py|produce.py]]: ...

***

Run from the repository root:

    uv run --no-sync python -O wiki/research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/evidence/main.py

The default checks the full declared domain. It takes about two minutes
on a contemporary workstation; runtime depends on hardware.
The optional reduced command appends --quick and does not check the
depths 24, 25, 27 or 28. In particular it cannot certify all of
[[theory/models_computation/pair_trace/L7796_harmonic_variation_witnesses/_index|L7796]].

The required dependencies are the standard library, NumPy and the
repository evidence harness. All comparison arithmetic is integer or
rational. NumPy streams bounded chunks with explicit signed-integer
overflow guards. The phase report includes floating descriptions for
orientation, but they are never used as certificate inequalities.
The
[[theory/models_computation/pair_trace/L7796_harmonic_variation_witnesses/_proof|claim's rational interval argument]]
justifies the enclosures and overflow guards.

The full run reconstructs:

- Every terminal word at depths 27 and 28, all their harmonic coefficient
  intervals, the two marked-mean counterexamples and $0<V_n<1/8$.
- Every terminal word at depths 24 and 25 in a separate positive-loss
  calculation, including the entire omitted positive tail.
- All harmonic coefficients and symmetric marking comparisons at
  depths zero through sixteen, and the two-time loss comparisons starting
  at depths zero through sixteen. These finite signs do not imply
  monotonicity at arbitrary depth.
- The depth-five positional witness, the 16664-word sharp odd-count
  tail at depth 19, the fixed-eight-mark lower bound, and the
  same-source and translated all-odd terminal tests.
- The 3937 exchange pairs from prefixes through depth four and suffixes
  through depth six, all 2379 wraps, coarse multiplicity fibers through
  suffix depth sixteen, and the stated positive-cycle energy bases.
- Exact combinatorial marking and positional identities through depth
  eight using an independent rational terminal function.
- The six-weight phase identity at depths 6, 7, 11 and 15, the global
  first-moment recurrence through depth fifteen, and signed-map controls.

Each run reads no cached input. Detailed output goes only to ignored
output/. All failure checks remain active under Python optimization.
The claimed infinite identities are analytic proofs; the finite evidence
supplements them. No independent tier, arbitrary-depth variation
estimate or solution of L529 follows from passing this entry point.

The optional producer runs the positional screen:

    uv run --no-sync python wiki/research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/evidence/produce.py --max-depth 22

Its endpoints are integers, but harmonic sums and positional means use
floating arithmetic. It pays the analytic harmonic tail and leaves
rounding uncertified. Its output under output/ is diagnostic only and
is not an input to the exact evidence. The supported depth is capped
at 22; the expected runtime is under a minute on a contemporary workstation.
