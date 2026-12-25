---
name: research/g1_tower/power_saving_count_l13523/terras_horizon_phase_transition
title: Phase-transition structure of the Terras horizons in L13523 and L13524
desc: |
  Diagnosis of the two horizon thresholds: why d = 3/ln(4/3) = 10.428178...
  versus 10.46 in L13524 and the pole L = kappa A / 2 and corner (2, kappa)
  in L13523 are exact phase transitions separating unconditional Terras
  descent statistics from the full Collatz conjecture and uniform linear
  even-step floor, verified by exact 3x - 1 cycle-hitting distributions.
tags: []
sources: []
created: 2026-12-07T09:15:13Z
updated: 2026-12-24T10:51:36Z
---

# Phase-transition structure of the Terras horizons in L13523 and L13524

[[research/g1_tower/power_saving_count_l13523/_index|..]]

***

**Both the `10.428178...` versus `10.46` gap in
[[theory/g2_divergence/L13524_finite_horizon_criterion/_index|L13524]]
and the `(2, kappa)` tangent / `L = kappa A / 2` pole in
[[theory/spine_potential/L13523_power_saving_run_slope_reduction/_index|L13523]]
are exact phase transitions separating unconditional typical-descent
Terras statistics from the full Collatz conjecture and the uniform
linear even-step floor. Neither gap is an artifact of loose
large-deviation or predecessor-clock constants.**

## 1. Exact phase transition at `d = 3 / ln(4/3)` in `L13524`

Under the ordinary Collatz map `C(n) = 3n + 1` (odd `n`) and `n/2`
(even `n`), a typical odd transition consumes `1 + E[v_2(3y + 1)] = 3`
ordinary steps and changes `ln y` by `E[ln(3 / 2^e)] = -ln(4/3)`. A
typical orbit therefore descends along
`ln C^s(n) = ln n - s/d + O(sqrt(ln n))`, reaching `O(1)` at the exact
typical descent horizon

```text
d = 3 / ln(4/3) = 10.428178490...
```

- **Why `10.46` is arbitrary `d + eps`.** The predecessor-clock constant
  `10.46 = d + 0.031821509...` in `L13524` cannot be lowered below `d`
  by any sharpening of predecessor bounds: by `L13524(c)`, witness
  times below `(d - eps) ln n` already contribute `O(X^(1 - delta))`
  unconditionally, whereas for every `alpha > d` (for arbitrarily small
  `alpha - d > 0`) proving `N'_kappa(X) = o(X)` at horizon
  `alpha ln n` implies the full Collatz conjecture whenever a
  predecessor clock holds at `alpha`.
- **Exact `3x - 1` phase-transition control.** The negative-carry map
  `C_-(n) = 3n - 1` (odd) and `n/2` (even) shares the exact Terras
  parity bijection (`L118`) and exact typical descent slope
  `d = 3 / ln(4/3)`, so `L13524(c)` holds verbatim on `C_-` for every
  `alpha < d`. Yet on `C_-`, over two thirds of starts enter the
  nontrivial cycles `{5, 14, 7, 20, 10}` or `{17, ...}` (permanent
  witnesses `y >= 5` with `C_-^k(y) >= y` for all `k >= 1`) right at
  `s = d ln n`:
  - Shell `[2^16, 2^17)` (`65,536` starts): `43,823` starts
    (`66.868...%`) enter `{5, 17}`; exact hitting fractions are
    `27,502 / 65,536 = 0.4196...` by `8 ln n`,
    `34,592 / 65,536 = 0.5278...` by `d ln n`, and
    `38,143 / 65,536 = 0.5820...` by `12 ln n`.
  - Shell `[2^18, 2^19)` (`262,144` starts): `176,166` starts
    (`67.201...%`) enter `{5, 17}`; exact hitting fractions are
    `99,520 / 262,144 = 0.3796...` by `8 ln n` (decaying to `0` as
    `H -> infinity`), `136,732 / 262,144 = 0.5215...` by `d ln n`, and
    `153,173 / 262,144 = 0.5843...` by `12 ln n`.
  No argument relying solely on Terras cylinder equidistribution and
  typical drift can cross `alpha = d`.
- **Exactness of `eta` in `L13524(d)`.** In `L13524(d)`, the exponent
  `eta = 1 - H_2(1 / log_2 3) = 0.0500444...` is the exact Stirling /
  Sanov rate for binary words of length `q` with at least `q / log_2 3`
  ones over the `2^q` Terras cylinders of `L118`. Moreover, improving
  the exponent in the floor `m >= (log_2 n)^(c_A)` still leaves all
  starts whose orbits dip to `O(1)` before time `s`.

## 2. Exact pole `L = kappa A / 2` and `L527` boundary in `L13523`

In [[theory/spine_potential/L13523_power_saving_run_slope_reduction/_index|L13523]],
`kappa = 1 / (2 - log_2 3) = 2.409420839...` is the typical odd-step
descent time from `2^B` to `O(1)`, accumulating about `kappa B / 2`
gaps along the descent.

- **Unconditional saving region (`A > 2`, `L < kappa A / 2`).** When
  `q = L B < kappa A B / 2`, the `kappa B / 2` gaps of the typical
  descent alone already violate `q > A G_(q-1)`. This holds identically
  for `3x - 1`.
- **Exact pole at `L = kappa A / 2`.** For `A > 2` and real
  `L > kappa A / 2`, the critical admissible slope of `L13523(b)` is

  ```text
  a_c(A, L) = A (L - kappa) / (L - kappa A / 2),
  ```

  which has an exact pole at `L = kappa A / 2` and is strictly finite
  for every `L > kappa A / 2` (for example, at `A = 9/4`,
  `L_pole = 2.710598444...` and
  `a_c(9/4, L_pole + 0.01) = 70.014961... < infinity`). By `L13523(b)`
  (and the uniform-floor implication of finite admissible slope), a
  power saving for `E_(A,L)(H)` at any point `(A, L)` strictly above
  `L = kappa A / 2` yields a finite admissible slope `a < infinity`,
  implying a uniform linear even-step floor and
  [[theory/g2_divergence/L984_no_odd_density_one_orbit/_index|L984]].
  Conversely, a hypothetical small seed `t` with a zero-gap tail
  receives `2^(B - o(B))` typical predecessors via
  [[theory/g2_divergence/L13522_counted_predecessor_paths_arc_bound/_index|L13522]]
  carrying `kappa B / 2` descent gaps and zero tail gaps, forcing
  `E_(A,L)(H) = 2^(H - o(H))` for every `L > kappa A / 2`.

- **Exact `L527` boundary `L = kappa A / (14 - 6 A)`.** Attaching a
  minimum-violation `L527` tail of slope `7/3` (contributing
  `(3/7)(L - kappa) B` gaps) to the typical descent (`(kappa / 2) B`
  gaps) gives `q > A G_(q-1)` precisely when
  `L > A (kappa / 2 + (3/7)(L - kappa))`, i.e.
  `L > kappa A / (14 - 6 A)` (at `A = 9/4`,
  `L = 10.842393778...`), where `a_c(A, L) = 7/3` identically.
- **Corner `(A, L) = (2, kappa)`.** Any power saving at `(2, kappa)`
  makes every slope `a > 2` admissible (implying both a uniform linear
  floor and `L527`), whereas `A <= 2` has no saving even on typical
  starts because the typical odd-to-gap ratio equals `2`.

## 3. Scale of the half-floor exponent gap (`L13531`–`L13537`)

On the alternative half-floor count of
[[theory/spine_potential/L13529_core_above_floor_slope/_index|L13529]],
the sequence of single-window Terras refinements
[[theory/spine_potential/L13531_two_parity_windows_half_floor/_index|L13531]]
(`0.9739`),
[[theory/spine_potential/L13532_block_energy_half_floor/_index|L13532]]
(`0.96928`),
[[theory/spine_potential/L13533_joint_projection_half_floor/_index|L13533]]
(`0.9654`), and
[[theory/spine_potential/L13537_guarded_count_horizon_171/_index|L13537]]
(`0.96446`) remains `0.636335` above `L13529`'s threshold
`21/64 = 0.328125`, and `0.46446` above the threshold `1/2` of
[[theory/spine_potential/L15000_depth_count_threshold_one_half/_index|L15000 (tier 0), which has a stronger predecessor count]].
