---
name: research/models_computation/constructive_cycle_residuals/nonlocal_energy/closure_arithmetic/evidence
desc: "Exact finite checks for conditional native depth, phase transport, native flows and two-path completion."
tags: []
sources: []
created: 2026-10-28T10:43:46Z
updated: 2026-10-28T11:01:12Z
---

# research/models_computation/constructive_cycle_residuals/nonlocal_energy/closure_arithmetic/evidence

[[research/models_computation/constructive_cycle_residuals/nonlocal_energy/closure_arithmetic/_index|..]]

[[research/models_computation/constructive_cycle_residuals/nonlocal_energy/closure_arithmetic/evidence/main.py|main.py]]: ...

[[research/models_computation/constructive_cycle_residuals/nonlocal_energy/closure_arithmetic/evidence/produce.py|produce.py]]: ...

***

This author evidence supports the finite examples attached to
[[theory/models_computation/L9647_quantitative_native_window_depth/_index|L9647]],
[[theory/models_computation/L9648_full_conductor_phase_transport/_index|L9648]],
[[theory/models_computation/L9649_distinct_native_moment_flow/_index|L9649]] and
[[theory/models_computation/L9650_two_path_boundary_completion/_index|L9650]].
It also replays the exact failures in the owning research pages. Run:

```sh
uv run --no-sync python wiki/research/models_computation/constructive_cycle_residuals/nonlocal_energy/closure_arithmetic/evidence/main.py
```

The default invocation is the full declared check. It uses Python integers,
fractions, deterministic seeds, SymPy integer factorization and modular
orders, and the repository Checker. Every obligation remains active under
`python -O`; failure gives a nonzero exit. No network, solver installation,
private scratch file or cached success is needed. Required inputs resolve
relative to the entry point. The run writes no evidence products.

The checked domains are:

- Nine retained native-chart inputs at centers 0,1/3,-17: exact even-pair
  enumeration, valuation identities, relative-depth exclusion and the bound.
- Coprime words of lengths 2 through 7 and exponents 1 through 4; 500
  deterministic longer proposals filtered to coprime types; 1247
  Christoffel literal vectors in lengths 2 through 99 with K<A<2K and
  D>1; 1538 deterministic noncoprime words with all phases retained.
- Exact phase-erasure, nonunit-multiplier, short-fold and parser failures.
- All 46 distinct native edges of the four-path witness; seven retained
  earlier weighted or distinct-flow failures, including huge multiplicities
  checked via prime valuations rather than expanded products.
- 110 independent bounded comparisons of the completion enumerator against
  direct endpoint enumeration; the algebraic Q01 witness and its two failed
  native joins; the complete five-input, exponent-eight classification.
- Four complete native 3x-1/5x+1 cycles, terminal repetitions of lengths
  2 through 8, and 199 dilute words of lengths 2 through 200, retaining
  original numerators and literal coefficient costs.

The JSON assets contain exact mathematical inputs: source words, chart cuts
and weights, native paths, and positive edge multiplicities. They were
constructed by exact arithmetic or discovered by finite search and then
checked exactly. They contain no acceptance record. All claimed finite
counts are recomputed. The written proofs, not finite tests, supply the
unbounded algebraic conclusions. No conclusion of universal Q01
nonexistence or ordinary cycle exclusion is asserted.

A full run takes about four seconds on the measured workstation; the
dominant work is the finite transport enumeration and the independent
completion comparisons. Hardware changes this timing, not the check scope.

`produce.py` is an optional discovery driver. It is not part of the proof
or the default evidence check. It retains the exact two-fixed-path and
factor-pair-rectangle first tests, writing only under ignored `output/`
or an explicit `--outdir`. For example:

```sh
uv run --no-sync python wiki/research/models_computation/constructive_cycle_residuals/nonlocal_energy/closure_arithmetic/evidence/produce.py --height 243 --length 4
uv run --no-sync python wiki/research/models_computation/constructive_cycle_residuals/nonlocal_energy/closure_arithmetic/evidence/produce.py --mode rectangles --height 4374
```

The completion mode accepts `--seconds` and `--skip-pairs` for bounded
discovery or contiguous continuation. An incomplete pool or a native
trajectory cutoff is explicitly unresolved. A negative search covers only
its declared pool, and no numerical solver verdict is used.
