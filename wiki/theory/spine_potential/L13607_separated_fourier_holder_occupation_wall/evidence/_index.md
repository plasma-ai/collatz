---
name: theory/spine_potential/L13607_separated_fourier_holder_occupation_wall/evidence
desc: |
  256-bit arb constant certification and direct finite checks for
  L13607 across 7 Holder tuples (p_i >= 2, incl. inf) and 1 <= p < 2
  Hausdorff-Young and L^p-L^4 interpolation bounds.
tags: []
sources: []
created: 2026-12-07T09:42:30Z
updated: 2026-12-07T10:07:22Z
---

# theory/spine_potential/L13607_separated_fourier_holder_occupation_wall/evidence

[[theory/spine_potential/L13607_separated_fourier_holder_occupation_wall/_index|..]]

[[theory/spine_potential/L13607_separated_fourier_holder_occupation_wall/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/spine_potential/L13607_separated_fourier_holder_occupation_wall/evidence/main.py
uv run --no-sync python wiki/theory/spine_potential/L13607_separated_fourier_holder_occupation_wall/evidence/main.py --quick
```

## What is checked

Using 256-bit `flint.arb` ball enclosures and `numpy` FFTs,
[main.py](main.py) verifies:

- **Clause (b) asymptotic constants:** certifies in 256-bit `flint.arb`
  that `1 - L^* eta^* = L^* h / 2`, `1 - beta_FH = eta_FH`,
  `beta_FH in (0.9046812318, 0.9046812319)`,
  `eta_FH in (0.0953187681, 0.0953187682)`, and
  `L^* in (1.9046812318, 1.9046812319)`.
- **Clause (a) finite lower bounds (`p_i >= 2`):** checks both the
  zero-mode floor `(1/M) prod |W_i|` and the Parseval floor
  `prod |W_i|^(1/2)` across 7 Hölder tuples (2-, 3-, and 4-group,
  including `p = inf`) on interval, point-mass, and random Poisson
  integer count functions (15 trials per tuple in full mode, 5 in
  `--quick`).
- **Clause (c) asymmetric bounds (`1 <= p < 2`):** checks both the
  Hausdorff–Young floor `|W|^(1 - 1/p)` and the `L^p`–`L^4`
  anti-flatness bound for `M in {24, 64, 97}` and
  `p in {1.0, 1.25, 1.5, 1.75}` across four distribution shapes.

## What is not checked

Finite distribution tests illustrate the inequalities; the universal
bounds for all `M >= 1`, `G >= 2`, all integer-valued count functions,
and all `L > 1` follow from the written proof.
