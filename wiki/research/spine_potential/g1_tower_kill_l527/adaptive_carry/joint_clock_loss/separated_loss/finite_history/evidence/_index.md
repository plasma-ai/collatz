---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/separated_loss/finite_history/evidence
desc: Exact replay of polynomial banks, paid cut partitions, cycle certificates and complete weighted packet trees, with finite scope explicit.
tags: []
sources: []
created: 2026-10-27T19:45:00Z
updated: 2026-10-27T19:54:03Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/separated_loss/finite_history/evidence

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/separated_loss/finite_history/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/separated_loss/finite_history/evidence/main.py|main.py]]: ...

***

This owner supplies finite controls for
[[theory/g1_tower/L3792_fixed_horizon_arithmetic_profiles/_index|the integer families and profiles]]
and [[theory/g1_tower/L3793_continuous_horizon_blend_obstruction/_index|their continuous-blend obstruction]],
and the [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/separated_loss/finite_history/trees|complete-history tree construction]].
It is author evidence, not independent verification.

From the repository root, with the declared Python environment:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/separated_loss/finite_history/evidence/main.py
```

Use `--quick` to omit weighted dynamic programming and adaptive rotations.
The default runs all required programs sequentially. The larger tree
calculations can take several minutes; exact integer comparisons dominate.
Memory stays bounded by the finite declared trees and cached packet sums.
All products and comparisons that support conclusions use integers;
floating logarithms only present heights and diagnose finite boxes.
The shared Checker guards remain active under `python -O`.

The programs cover the following mathematical domains:

- `finite_horizon.py`: inverse families h=1,2 and s=2,...,5; forward
  families h=1,2,3 and s=2,3,4; all integral prefixes and compressed
  coefficients. One-edge diagnostics at s=2 have exponent cap 800.
- `cross_profiles.py`: h=1,2, s=2,3,4, two progression points per
  family; 24 reports, complete positive identities and outside products.
  Its one-edge diagnostic boxes have cap 128 and are not exact optimizers.
- `first_tests.py`: exact-product cut partitions with r=1,...,4 on
  8,16,32-reset regular and complete shallow-burst words and three
  terminating fixtures. It also replays four 17-edge source-one cycle
  inputs, all exponents and positive coefficients, and their rational
  mean-loss lower bounds. The lambda=64 asset proves mean greater than
  109/10 at total binary clock 1790.
- `weighted_trees.py`: one 32-reset source per word family, reused at
  prefixes 4,8,16,32; every source height is retained. All-subset DP is
  exhaustive through nine leaves, and interval DP through 33 leaves.
  One and two repetitions of the cycle give 18 and 35 leaves, using
  interval DP. All 14 reports check the full primitive ledger.
- `adaptive_trees.py`: 16 deterministic starts on each of six word
  prefixes and two repeated-cycle rows. All packet rotations compare the
  entire weighted objective exactly; at most 120 improving moves per
  start. Two starts on the double cycle reach this cap. This is a
  construction with checked moves, not a global optimizer.
- `tree_controls.py`: all three trees of 256=243+9+4, the actual
  seed-seven reset 28=27+1, and 260 primewise constructions, including
  the n=p+1 branch. Rigorous leading-bit comparisons are compared with
  full integer powers on 120 deterministic pairs, ties and near ties.

The four JSON files under `assets/` are necessary exact discovered cycle
inputs. They retain every edge; cached search ranks and PASS reports are
not inputs. All other fixtures are generated deterministically from their
integer definitions. Disposable diagnostics go only under ignored `output/`.
The adaptive program reads the weighted program's freshly generated
tree choices, which the driver produces in the same run.

The proofs, not the finite diagnostics, establish unrestricted finite-horizon
profiles. No finite realizer is an infinite H1 source. No finite tree test
proves or refutes the cofinal weighted supplier or L3789. The complete-word
utilities used from the neighboring retained evidence keep every parity
letter and endpoint bank; no private scratch path is required.
