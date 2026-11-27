---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/separated_loss/pointwise_paths/clock_controls/evidence
desc: Deterministic replay of ceiling, primitive-exit, full-row and signed grouping tests with exact normalization and finite domains.
tags: []
sources: []
created: 2026-10-28T05:28:05Z
updated: 2026-10-28T05:28:05Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/separated_loss/pointwise_paths/clock_controls/evidence

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/separated_loss/pointwise_paths/clock_controls/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/separated_loss/pointwise_paths/clock_controls/evidence/main.py|main.py]]: ...

***

This is author evidence for the
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/separated_loss/pointwise_paths/clock_controls/_index|finite clock and grouping controls]].
It proves neither the open infinite-path exclusion L3797 nor its
negation, and it changes no claim's independent standing.

From the repository root, the complete run is:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/separated_loss/pointwise_paths/clock_controls/evidence/main.py
```

There is no reduced default or quick mode. The same complete run works
with `python -O`: every check uses tools.Checker and remains active.
Runtime is normally about a minute. Required inputs and helpers resolve
relative to this owner: the neighboring evidence's retained
assets/slow_clock_path.json supplies the 256 source-one edges, and
the joint_clock_loss evidence's chain.py supplies parity-word realizers
and exhaustive set partitions. No local research scratch is needed.
Fresh JSON profiles and program logs go to ignored output/ by default,
or to the directory passed with --outdir. Saved success output is not
evidence.

- ceiling_tests.py certifies floor cutoffs at K=2 through 400 with
  integer powers; exhausts every residue for all 125 specified three-edge
  words; replays all 256 source-one edges; and uses the same exit box
  120<=K<=260, 2<=D<=K at indices 0,1,2,4,8,16,32,64,128,256. Each
  sampled bank has 32 deterministic random controls at the same bit size
  and 32 at 400 bits, with seed 20261028. It also checks two full-prefix
  lifts and explicit one-edge controls at K=40,100,400.
- primitive_spacing.py checks every adjacent admissible-exponent pair
  through D=2K for 100 deterministic unit banks at each
  K=16,24,40,64,100,200,400, using seed 1841997. It constructs and
  replays two-exit witnesses at K=100,200,400.
- prefix_lifts.py constructs finite words (D_i,K_i,C_i)=(2,20+3i,1)
  at lengths 2,4,8,16,32 with the common c=1 envelope. It checks the
  local-exponent counterfamily at q=1,3,8,32, seed seven, grouped
  terminating cycles, and exact rational normalized-bank heights.
- path_controls.py follows the same full clock word on 32 random
  400-bit unit sources, and constructs eight full-prefix lifts with
  identical bounded future residues, using seed 3813797. All growth
  and congruence comparisons are exact.
- window_checks.py checks six window lengths 1,2,4,8,16,32 at seven
  specified starts each, including every outside-part product and
  binary valuation. It constructs a ten-edge geometric-clock finite
  realizer and a ten-edge rational control, and pads smooth sums at
  N=32,64,128,256,512,1024 without changing the sum or outside parts.
- partition_prices.py isolates the largest 1,2,4 weights at source-one
  prefix lengths 8,16,32,64,128,256 and pays all intervening blocks.
  It exhausts partitions of the eight tolls into one through four
  groups for the source-one and regular-word controls. Both actual
  word families are replayed at lengths 8,16,32,64, including their
  original source height and every prescribed parity letter. Seed
  seven and the negative-toll and multiplier-five cycles are retained.
- primitive_repair.py exhausts all 255 two-group and 3025 three-group
  partitions of each nine-leaf control. At source-one prefix lengths
  32,64,128,256 it computes every prefix-source cut bound for R=2,3,4.
  The declared negative bound at lengths 128 and 256 is checked at
  every cut retaining at least one quarter of the original clock.
- signed_repair.py exhausts every two-row matrix in the specified
  coefficient box, modulo swapping rows, on the same three nine-leaf
  controls. It checks the exact domain cardinality, nonzero images,
  binary content, outside content, primitive point and coefficient
  tuples, and the strict negative budget with the quarter-clock guard.
- clock_laws.py displays concentrated and mixed numerical clock laws
  through block endpoints 16,32,64,128. These profiles are diagnostics,
  not integer paths. Separate finite realizers through blocks 6,8,10
  have 18,35,56 edges and are checked at every prefix with c=1.
- smooth_control.py tests all possible pure-ternary source choices in
  the six specified greedy smooth sums against the strict complete-row
  staircase. It certifies no claim about other representations.

Divisions, gcds, floor acceptance, valuation identities and budget signs
use integers or exact rational comparisons. Floating logarithms display
heights and choose which of the arbitrary permitted edge selections
to test; they do not decide a floor cutoff, a grouping optimum or the
sign of a claimed budget. The finite comparisons of arbitrary sources
are not random-orbit theorems. Coefficient-height and infinite-path
statements require their own written proofs.
