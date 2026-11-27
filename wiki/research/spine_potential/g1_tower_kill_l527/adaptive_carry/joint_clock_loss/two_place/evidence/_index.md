---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/evidence
desc: Exact replay of finite two-place controls, complete moving forms, joint height charges and fully primitive predictor prices.
tags: []
sources: []
created: 2026-10-28T08:12:46Z
updated: 2026-10-28T08:12:46Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/evidence

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/evidence/main.py
```

The same command with `python -O` executes the same exact guards. The driver
uses `tools.Checker` and `evidence_parser`, runs every declared domain by
default, and exits nonzero on any failure. Output is disposable in `output/`,
or in the path supplied by `--outdir`; it is never read as cached evidence.
A full replay takes about two minutes on an ordinary workstation.

The exact source-one input is retained at
`wiki/research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/separated_loss/pointwise_paths/evidence/assets/slow_clock_path.json`.
The driver reuses the complete actual-word constructors at
`wiki/research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/evidence/util/chain.py`.
Every other input is generated deterministically from the displayed formulas.
There are no private-path, cached-output or machine-specific dependencies.

The finite domains are:

- Both p=0 and p=2 slow-clock controls, source five, h=2, 4096 edges.
  Rational banks fail integrality; rounded integer banks explicitly fail
  the strict floor. Neither is a counterexample to L3797.
- The full source-one 256-edge input, finite-window tail valuations and
  primitive prefix forms. All 32640 signed-predictor pairs are checked;
  exactly 2184 pass H(center)^20<=H(point), and none has positive surplus.
- Regular and burst complete words of lengths 8 and 32, every retained
  shallow letter, exact products and source-free cross-ratios. All 496
  curvature remainders per length-32 family are checked.
- U,V from 1 through 48 and D,K from 1 through 4, excluding zero residuals:
  36805 full-gcd checks of the joint charge, and seed-seven sharpness with
  0,1,8,32,128 cycle repetitions.
- Both complete-word families at lengths 8,16,32,64,128 and distinct cuts
  0,floor(j/4),floor(j/2),floor(3j/4),j-2: full primitive residuals,
  source-dependent gcds, and exact valuation bounds. The regular half-cuts
  also use full-prefix CRT lifts forcing outside gcd one.
- The displayed five-edge curvature countercontrol, seed seven's two
  actual reset edges, and 32 repetitions of the generalized floor loop
  (2,4,7) at bank one.

Integer and rational equalities, valuation identities, floors and the
five-percent height test are exact. Printed logarithms and ranked ratios
are diagnostic approximations. No numerical test certifies Evertse's
unspecified constant, convergence of an infinite integer orbit, algebraicity
of a limiting shadow, or coherent moving-target nondegeneracy. Finite
realizers can have different sources; their full heights are retained.
