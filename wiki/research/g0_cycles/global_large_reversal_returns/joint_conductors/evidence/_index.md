---
name: research/g0_cycles/global_large_reversal_returns/joint_conductors/evidence
desc: "Exact reproducible author checks for conductor normalization, signed returns, projective periods and the retained failure witnesses."
tags: []
sources: []
created: 2026-10-27T02:00:00Z
updated: 2026-10-27T02:23:44Z
---

# research/g0_cycles/global_large_reversal_returns/joint_conductors/evidence

[[research/g0_cycles/global_large_reversal_returns/joint_conductors/_index|..]]

[[research/g0_cycles/global_large_reversal_returns/joint_conductors/evidence/main.py|main.py]]: ...

[[research/g0_cycles/global_large_reversal_returns/joint_conductors/evidence/produce.py|produce.py]]: ...

***

Run the full check from the repository root:

    uv run --no-sync python wiki/research/g0_cycles/global_large_reversal_returns/joint_conductors/evidence/main.py

It uses integers and exact rational arithmetic, deterministic random
seeds, and explicit exceptions active under Python optimization.
All mathematical inputs are retained in the source. There is no quick
subset and no cached success input. Runtime is a few minutes;
memory is below 1 GiB. The checked clauses are:

- 500 normalization words and the forcing-7 counterexample.
- The literal local pair and all phases of the primitive 34-phase
  non-unit minimum witness, including its full signed correction.
- All 4088 odd reversal patterns on one through nine copies of
  $(1,L)$, $3\le L\le10$, with the integer-slot identities.
- The real-floor and unequal-block failures and every named literal
  signed-map and multiplier-five control.
- 1897 generated repeated-word period checks; 60 small odd graph
  cycles with injective projective projection; 40 unbounded-period
  parameters; 43 noncontraction parameters; 51 changing-word parameters.
- Full versus seed-only graphs on three calibrations and 200
  deterministic instances, including positive odd-cycle instances.
- Three near-cycle words of length 190537, reversal letters 3, 8 and
  32, defeating the real floor but satisfying the product bound.

These finite checks support the author-recorded L2073--L2077 and
preserve exact failures. They do not prove L2078, give new uniform
height coverage or constitute independent verification.
The infinite proof of L2076 has no computational dependency.

The optional [discovery program](produce.py), with --mode signs or
--mode graphs, reconstructs bounded explorations over $q\le3001$
and odd starts below 1001, path cap 10000 and excursion cap $10^{18}$.
Graph mode additionally caps $d$ at 501 and graphs at 200000 states.
Capped ranges are reported, and output is written only to ignored
output. This is not a complete scalar-map classification or universal
exclusion. Proposed witnesses require exact checking before retention.

The
[[theory/g0_cycles/L1083_uniform_constant_height_plus_exclusion/evidence/_index|height-31 entry point]]
separately regenerates that long difference-loop control.
