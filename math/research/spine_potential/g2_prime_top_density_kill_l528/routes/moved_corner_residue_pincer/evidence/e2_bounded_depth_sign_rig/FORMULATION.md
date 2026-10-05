---
name: research/spine_potential/g2_prime_top_density_kill_l528/routes/moved_corner_residue_pincer/evidence/e2_bounded_depth_sign_rig/FORMULATION
title: Formulation fixed before the run
desc: |
  The bounded-depth SIGN-RIG leg's formulation, fixed before
  execution: the gate falsifier separating A1's exact top-boundary
  event from the inherited bare-existential reading, the normalized
  bounded-depth event E_V(B) whose bounded returns are equivalent to
  a positive-integer realizer (per E_V_proof.md), and the exhaustive
  CA/CB separator search through all binary codes of length <= 18.
  Exact integer/Fraction arithmetic.
tags: []
sources: []
created: 2026-07-31T03:37:04Z
updated: 2026-07-31T03:37:04Z
---

# Formulation fixed before the run

***

Arithmetic is exact Python integer / `fractions.Fraction` arithmetic.

## Gate falsifier

For a block prefix put

`q = 3^D`, `M = 2^N`, `Gamma = c/q`, `epsilon = M/q`,

and let `n_min ∈ {1, ..., M}` solve `qn + c ≡ 0 (mod M)`. The natural
exact meaning of the A1 top boundary is `n_min + Gamma = M`. The
inherited statement says this is the same event as the existence of an
arbitrary `g ∈ Z_{>0}` with `|Gamma - g| < epsilon`. The run falsifies
the identification if it finds an exact prefix on which exactly one
event holds. It also checks the A1 storage identity on that prefix.

## Bounded-depth event and separator search

For a prefix ending immediately before a next odd-run depth `delta`,
let `n^+` be the least positive solution of
`qn + (c + M) ≡ 0 (mod 2^{N+delta})`, and define the resulting integer
`G` by `G 2^{N+delta} = q n^+ + c + M`. The tested normalized event is

`E_V(B): G 2^{-rho} = G M / q <= B`

at infinitely many prefixes, where `1 <= delta <= V`. The proof record
(`E_V_proof.md`) explains why, for a globally depth-bounded word with
convergent ledger, a positive-integer realizer is equivalent to bounded
returns of this quantity along infinitely many prefixes.

The finite search exhausts all `2^h` binary codes of length `h <= 18`
in the separator family `Q_0 = CA`, `Q_1 = CB` over
`A = (2,1), B = (3,1), C = (4,2)`. At both letter boundaries of every
code-tree node it checks A1, the augmented display, the exact endpoint
valuation, the ladder inequality `n_min <= n^+`, and CLOSURE
reconstructed from the affine endpoint. On every macro node through
horizon 8 it additionally walks the true finite shortcut orbit and
independently recomputes the even-step bank product (510 CLOSURE
checks). It records the smallest terminal cylinder minimum and the
smallest `G 2^{-rho}` at every macro horizon. A finite run cannot
establish or refute an infinite bounded-return branch; it can falsify
a proposed finite separator kill by finding a stabilized positive
candidate.

The same run also eliminates the intervening `C`-anchor congruences
exactly and composes the resulting two affine successor branches. It
exhausts their surviving anchor cylinders through horizon 18 and pins
the resulting lower bound on the least possible seed. This is a
strictly stronger finite obstruction than the projected code-tree
minimum, but it still does not prove that the nested survivor set is
empty.

The mutation control omits the `+M` augmentation while retaining the
correct display equation. At least one checked prefix must reject that
mutant (in the recorded run: all 524,286 nodes reject it).

Re-run (writes `output/` beside itself; exit 0 = green; ~minutes):

```sh
python3 gate_separator.py --horizon 18
```
