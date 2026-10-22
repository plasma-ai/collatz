---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/remainder_coupling/evidence
title: Evidence for the finite remainder-coupling controls
desc: |
  Reconstruct complete integral charts from literal sign sources and check
  whole-family norm bounds, modular reduction and its exact extension cost.
  The full domain includes four original cases and a qualified duplicated
  window, with small exact controls for the block projection and lift.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T21:03:42Z
---

# Evidence for the finite remainder-coupling controls

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/remainder_coupling/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/remainder_coupling/evidence/main.py|main.py]]: ...

***

The mathematical owners are the [finite control account](../controls.md),
the [delayed-character proof](../phase_delay.md), and the
[block reduction](../block_reduction.md).
This is author evidence by Plasma AI, with no independent-review standing.

From the repository root, run

```sh
PYTHONPATH=. uv run --no-sync python -O \
  wiki/research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/remainder_coupling/evidence/main.py
```

The default checks r=570 and 3072, each at p=5 and 23, and r=6143 at p=5.
`--quick` omits all r=3072 and 6143 conclusions. The full check takes
several minutes with one numerical thread and a 4 GiB memory allowance.
It needs the repository
Python environment, python-flint and the shared `Checker` and
`evidence_parser`; there is no Lean or network dependency.

The exact inputs are `assets/source.json`, including all 9217 signs, the four
case specifications and a provenance recipe, and `assets/doubled_source.json`,
including all 18430 signs of the duplicated source. Their exact relation is
checked, rather than assumed from the recipe. They are sufficient without
an earlier prefix asset or generated output. `main.py` uses
`util/exact.py` for integer and rational arithmetic and `util/delayed.py`
for the block controls. The large delayed-family check runs first in a
sequential subprocess, avoiding accumulation of native solver workspace.
The exact scalar certificate in `assets/delayed_certificate.json` retains
the projection norm and literal sum, complete old trace, and paired-plane
parameters. The runner recomputes these from the literal source and writes
them to `output/delayed_certificate.json`; it consumes no saved verdict.
The algorithms are
reconstructed from their mathematical specification. No binary floating
estimate carries a mathematical comparison: proposed lattice reductions
are checked for unimodularity, and all reported bounds use the actual
original integer Gram matrix.

The checked obligations are:

- Twelve exact bordered/dense Toeplitz comparisons, three signed-limb
  multiplication controls, every point of three small congruence cubes,
  a small whole-plane closest-point comparison and a character-rounding
  control. Four parity-block solves are compared with full dense solves;
  a large signed-limb product is compared with direct polynomial arithmetic.
  A small paired chart and all 32 half-block charts for lengths 2,4,6,8
  check the actual jump shift, all nonpivot variables, original endpoint
  equations, integral projection/lift, character and both norm bounds.
  These check conventions before the larger solves; they make no low-score
  assertion about the toy words.
- Every maximal signed run on both full windows, the actual difference
  jumps, exact recurrence orders, same-prime ranks and complexity surplus.
- The complete integral parameter lattice, every original kernel equation,
  the sum character and the retained constant-plane and fixed-section controls.
- Complete shifted affine fibers, the complete monomial-remainder planes,
  and the entire affine plane of least positive literal sum. The proofs of
  the infinite-family norm certificates are in the mathematical account.
- Simultaneous reduction in the original index-p character kernel, its
  exact Gram--Schmidt energy, the complete rank-one extension, its phase
  and orthogonal cost, and the first trace contraction on the two controls.
- The r=6143 actual jump, same-prime surplus/ranks and complete signed-score
  scan; the primitive whole-line projection of its entire m=1 family; the
  complete old character basis and rejection of (P); and both original
  integral m=2 escapes within rate 3. The whole-family proofs precede the
  checks in the owning mathematical pages.
- Two short base vectors with a nonzero evaluation minor at zero and one,
  their original cross multiplication, and all staggered endpoint equations.
  These check the weaker conditional transfer without assuming a full span.

Each mathematical guard raises an exception or is a shared checker clause,
including under `python -O`. A failure returns nonzero. Full literal vectors
and exact rational certificates are written as disposable text under
`output/`; the default rebuilds them from the literal source and consumes
no saved success output. Required witnesses survive through that retained
input and deterministic exact reconstruction, not through a temporary log.

The finite comparisons do not establish (SC), a source-uniform rate, an
eventual obstruction, or a full rational kernel span from the three displayed
linear-remainder vectors or the two paired lifts. The [reduction account](../reduction.md) retains
the exact unproved supplying estimate.
