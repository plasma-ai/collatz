---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/evidence
desc: |
  Reconstruct literal boundary sources, actual odd lifts, exact
  quotient metrics, endpoint pairs and certified determinant controls.
tags: []
sources: []
created: 2026-10-27T20:02:51Z
updated: 2026-10-27T22:43:37Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/evidence

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/evidence/main.py
```

The default runs the full finite domain below. The explicit `--quick`
mode restricts degrees and sample ranges; its output announces that
restriction. `python -O` retains the required checks. Computation uses
Python integers, rational arithmetic and python-flint; the environment's
installed dependencies suffice. No cached output or private input is read.

The entry point uses `tools.Checker` through the shared `checks` helper.
Each required exact obligation raises on failure and yields a nonzero
exit. Floating logarithms only print sizes; integer margin thresholds
are checked by exact cross multiplication. Outputs are written under
ignored `output/` and are not verification premises.

## Inputs and finite domains

`assets/paid_pairs.json` contains fourteen pairs of actual integral
polynomials, with their claimed images, gcds and costs. They are witnesses,
not cached success. Every pair is reconstructed against the literal Thue
series; all contact equations, polynomial images, gcds, complete prices,
coupled constraints and exact integer margin thresholds are checked.
Degrees are 32,64,96,128,160,192,256, in raw and coupled modes. The raw
polynomial determinant is also checked to be a nonzero monomial.

The helper modules reconstruct the remaining inputs from their stated
integer schedules and parameters:

- The odd-denominator and basis-only norm controls in
  [the arithmetic scope analysis](../arithmetic_scope.md).
  The fixed-bank metric model uses D=1,2,4,8,16; the model separating
  Euclidean escape from first-form nonvanishing uses D=2,4,8.
  Polynomial clock minors use square gaps at D=51 and exponential
  gaps at D=65, with independent integer determinants at y=2 and
  residue-block checks for dilations 2 and 3. These controls run in
  both full and quick modes.
- True Thue first-jet residues at precisions 8,16,32,64,128; binary
  operator identities and every branch matrix through depth 8; odd-lift
  nonattainment examples; the full plateau rank-one source.
- Full relaxed phase sources for h=2,3,4,5, m=2,3,5,8 and each distinct
  J in {0,1,min(4,(h-1)m-1),(h-1)m-1}, including both multiplier
  evaluations. Full-prefix boundary prices at m=3,4,6,8,10,12,18,34.
- Finite true-jet filters on ramp and Thue at D=20,32,48, with zero
  through three jets and residue precision 4,8,16,24. Integer controls
  use degree 12, contact 23 and zero through two jets. Exact h=4 jets
  use zero through four equations at D=4m, m=3,5,8,12, both at the
  original source and the full-prefix phase anchors.
- Coupled systems at D=32,64,96: all four raw/one/two/three-condition
  modes, plus K=1,2,3,5,9,13 true coupled jets. Even-denominator
  sources at D=16,32,48,64,96,128, with and without the value equation.
- Full-fiber Thue lifts at D=16,24,32,48,64 and J=0,2,4,8; seed-27
  original-prefix controls at D=2,8,12,16 and J=0,2 when L>D; seed-seven
  and positive-cycle roots. Original h=4 phase lifts at m=3,4,6,8,12,16
  and J=0,2.
- All four formal profiles at D=32,64, contact 2D-8, anchors 0 and 8,
  also anchor 9 for the shallow schedule. The original prefix identity
  is checked before forming a source.
- Full third-channel sources at D=8,12,16,24,32,48,64 and the seed-seven,
  positive-cycle, minus-three and plus-five controls at D=8,12.
- Exact rational quotient metrics for Thue D=16,32,64,128, J=0,8;
  original h=4 m=3,4,6,8,12,16; seed-27 D=8,12,16 and J=2; the
  seed-seven and positive-cycle rank-one cases. Gauss inequalities,
  unimodular transformations, image determinants and integer-bank
  size inequalities are verified exactly.
- Formal continued-fraction endpoint pairs through degree 40, within
  a certified 100-coefficient horizon, checked against 400 literal
  coefficients for Thue, h=4, seed seven and the positive cycle.
- The eight certified-tail Hankel samples and the n=2,3,4 binary
  rectangles specified in [the binary tests](../binary_repairs.md).

The full coefficient source, complete image kernel, odd particular
section, projection, odd approximation and actual source lift are
all retained. Merely checking the final evaluated image would not
verify this construction. Original prefix data are supplied by the
maintained `integral_sources/evidence/util` and
`integral_sources/escape_costs/evidence/util` modules, referenced by
paths derived from the entry point.

## Warrant and limitations

These are finite exact witnesses and counterexamples. They support
the author-recorded constructions and diagnose their scope; they do
not prove the infinite statements of L3305-L3309, whose proofs are
written separately. They do not establish QF cofinally, the L3002
supplier, L1467, or L527. No verification tier is awarded by this run.

The seed-seven evaluation remains at Y=8, equivalently exit x=26
at M=1. Seed 27 is evaluated after its full literal prefix at the
original Y=28. The matched minus-three and plus-five sources retain
their exact positive cyclic roots. Formal infinite schedules are
not passed off as ordinary integer realizers.
