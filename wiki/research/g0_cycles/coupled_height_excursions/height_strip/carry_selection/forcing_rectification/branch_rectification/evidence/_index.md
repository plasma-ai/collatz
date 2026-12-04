---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/branch_rectification/evidence
desc: "Exact ordinary-source inputs, generated branch and orbit witnesses, complete small graphs and explicitly guarded larger tests."
tags: []
sources: []
created: 2026-10-28T04:40:00Z
updated: 2026-10-28T04:45:39Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/branch_rectification/evidence

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/branch_rectification/_index|..]]

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/branch_rectification/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/branch_rectification/evidence/main.py
```

The checker uses Python arbitrary-precision integers and fractions,
the repository's Checker, and helpers in the ancestor rectification
`evidence/util/`. Inputs resolve relative to these files. No outside
package, private artifact, cached output or random seed is required.
Expected full runtime is several minutes on one CPU; memory is bounded
by one graph at a time. Success is exit zero. Checks remain active
under Python optimization.

`assets/witnesses.json` retains five source exponent words, the two
ordinary-U source starts, two source-built branch chains and three
ordinary-orbit construction witnesses. The source words are the same
explicit changed-forcing controls used by the ancestor argument. The
witnesses are exact outputs of the specified source-generated procedures,
retained as mathematical inputs and recomputed independently of saved
success summaries. Full target rows, phases, forcing heights, ordinary
paths and signed charges are included.

The entry point checks:

- Every available cut on 59,2741,5063,2617, its two conductor equations
  and its failed native target residue; the exact local interpolation,
  midpoint, finite unit seam and inverse-monotonicity counterexamples.
- Complete branch-root graphs at every source rotation for the five
  main sources, the two explicit constructive chains, and the phase-zero
  ordinary-U mirror graphs. Exhausting the 10000-state guard here fails
  the check; the two mirror guards are 2000.
- The complete source-free unit kernels with 2,15 and 17 states and
  dyadic scaling checks at factors 1/4,2,8. The general homogeneity proof
  is on the mathematical page; these factors are only calibrations.
- Attached block repairs of widths 1,2,3, all five actual maximum seeds
  unclipped, and the complete 3,6,6-minimum detached-and-greedy failures.
  Every terminal coordinate in the inhabited 5063/2617 failures is
  followed back to the original source cycle.
- Every source-derived ordinary-orbit seed with and without the necessary
  conductor projection on all seven sources. Every retained orbit closes
  before the 3000-step and 2048-bit guards. Accepted rows retain positivity,
  exact valuations, full D, the source seam and signed charge, every upper
  binary carry, the complete canonical envelope and strict original ranks.
- The negative and twin control cycles, and the large signed native target.
- The ten whole-phase graph tests at 20000 processed states, and the two
  larger detached graphs at 300 processed states. Reaching those guards
  records an incomplete first test, not a completed negative conclusion.

`--quick` omits the last guarded domains while retaining every explicit
target witness and complete counterexample. It prints the reduced scope.
The default runs the full declared check. These computations support
the finite assertions of the [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/branch_rectification/_index|construction argument]]. They
do not prove the general component theorem, the source-conditioned unit
reachability statement, non-reversal, or any whole-pillar conclusion.
