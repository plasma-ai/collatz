---
name: research/g2_completed_coordinate_selection/evidence
title: Exact evidence for completed-coordinate selection
desc: Rerunnable finite paired tails, source restrictions, formal separation models, native cycle controls and four specified pure loops, with original prices and full cycle envelopes.
tags: []
sources: []
created: 2026-10-29T20:45:00Z
updated: 2026-10-29T20:50:18Z
---

# Exact evidence for completed-coordinate selection

[[research/g2_completed_coordinate_selection/_index|..]]

[[research/g2_completed_coordinate_selection/evidence/main.py|main.py]]: ...

***

The local main.py implements six scoped groups with shared Checker and
explicit failure checks that remain active under optimization. All input
integers, words and schedules are retained in the local util helpers.
No scratch files, cached success logs, network data or conjectural ordinary
infinite realizations are inputs.

From the repository root:

```sh
uv run --no-sync python -O wiki/research/g2_completed_coordinate_selection/evidence/main.py
```

Default and quick modes have identical coverage. The optional --outdir
argument writes disposable JSON and pair traces; use this evidence
directory's ignored output subdirectory.

| Group | Exact domain and mathematical coverage |
| --- | --- |
| finite_pairs | Thirteen specified ordinary positive-three originals, offsets 1,3,5 and fixed count differences -2 through 2; six native signed-three/positive-five pairs. Every finite tail identity at every starting clock for horizons at first descents and first repeats. Optional traces retain states, parities, counts, multipliers, normalized coordinates, original prices and floor intervals. |
| selection | Raw and normalized cones, adjacent sign brackets, the entire paid bank 1 through 26 at source 27, and its source-shadow filter. |
| formal_models | Periodic count drift through 120; a quadratic critical tape through 1536 with lower-tail checks at 24,48,96,192,384,768; the paired quadratic block schedule through 1024 blocks with signed tails at block starts 32,64,128,256,512. |
| source_restrictions | Seventy-five actual source-shadow windows, the 66 and 231 fixed-source pullback rows before source descent, six first-split checks, and seven native shadow/cycle controls. |
| envelope_fixtures | The fixed 56-clock return prefix and three long-output-run ordinary fixtures; complete remaining cycles supply their full envelopes. |
| pure_loops | Only r=2,26,27,892, their lengths 3,51,52,1815, and short exceptions 1 through 4. Exact carries, shadows, constants, periodic envelopes, native guards, three actual finite lifts, four complete-parse failures, and two formal timing edges with the terminal retained at the source trough. |

All branch, multiplier, carry, terminal, price and inequality decisions
use integers or fractions. The algorithms stop ordinary paths at their
first repeated state with a finite 20000-step guard; failure to close
inside that guard fails the check. A recorded cycle certifies the
remaining whole future, and later repeats of a phase have strictly
smaller penalized depth scores. The periodic formal envelope is computed
by a backward maximum across three copies of its prescribed period.

Dependencies are the repository's tools package and Python's standard
library. Typical runtime is under one minute with less than 1 GiB.
The tests establish the named finite witnesses, not the universal
theorems. The accompanying author proofs carry those quantifiers.
No independent verification or tier promotion is claimed.
