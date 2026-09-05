---
name: research/spine_potential/g2_prime_top_density_kill_l528/routes/complexity_deficiency_band_kill/evidence/e5_general_band/general_band_ceiling
title: The generalized band ceiling (candidate proof, tier 0)
desc: |
  Candidate proof, tier 0: for any strictly concave increasing
  target phi with phi' -> 0 and phi -> infinity, the gap-one greedy
  band's depth and parity words have factor complexity bounded by
  the order-cell count of phi's pairwise differences — extending the
  cubic ceiling to every polylogarithmic band and to power bands
  with theta < (sqrt(13)-3)/2.
tags: []
sources: []
created: 2026-07-31T03:41:16Z
updated: 2026-07-31T03:41:16Z
---

# The generalized band ceiling (candidate proof, tier 0)

## The theorem (generalized band ceiling)

Let `phi : [0, inf) -> R` be increasing and **strictly concave** with
`phi'(x) -> 0` and `phi(x) -> infinity` (all instances below are; for
merely concave `phi` with linear pieces the pairwise difference can sit
at an integer on an interval, and the count survives via at most one
closed crossing interval per integer with the cell order unchanged —
either reading adds one sentence, neither changes a conclusion).
Consider the gap-one greedy band over depths `{1,2}` tracking `phi`:

```
d_j = 2 if rho_j < phi(j) else 1,     rho_j = lambda D_j - j    (E_j = j).
```

Put `f(x) = (beta x + phi(x))/lambda`, `lambda = log2(3/2)`,
`beta = 1 - lambda`. Then:

(a) `f` is increasing and `f(j+1) - f(j) -> beta/lambda < 1`, so there
    is `J_0` with `0 < f(j+1) - f(j) < 1` for `j >= J_0` —
    equivalently `phi(j+1) - phi(j) < 2 lambda - 1 = log2(9/8)`, the
    depth-two gain.

(b) Taking the first crossing `J >= J_0` after the all-depth-two
    prefix, `s_j = ceil f(j-1)` and `d_j - 1 = ceil f(j) - ceil f(j-1)`
    for `j > J`.

(c) With `K_n` the crossing count of the pairwise differences,

```
K_n <= binom(n+1,2) + (1/lambda) sum_{0<=s<t<=n} [phi(J+t) - phi(J+s)],
p_v(n) <= (2 K_n + 1)(n + 1),      p_w(N) <= 3 p_v(N+1) + O(1).
```

Proof: (a), (b) are the logarithmic case's steps with `c log2(x+2)`
replaced by `phi` — only monotonicity, concavity, and `phi' -> 0` are
used. For (c), `A_t(x) - A_s(x) = [beta(t-s) + phi(x+t) -
phi(x+s)]/lambda` is strictly decreasing in `x` (strict concavity:
`phi'(x+t) < phi'(x+s)`) with total variation
`[phi(J+t) - phi(J+s)]/lambda` on `[J, infinity)` (using `phi' -> 0`),
so it meets at most `1 + [phi(J+t) - phi(J+s)]/lambda` integers; the
cell/phase count and the parity transfer are the logarithmic proof's
verbatim (`../e3_band_ceiling/band_complexity_proof.md`).

## Instances and the route consequence

Using `sum_{s<t}[phi(J+t) - phi(J+s)] <= n sum_{s<n}[phi(J+n) -
phi(J+s)]`:

| target `phi` | ceiling | escape clock at bounded depth | kill fires? |
|---|---|---|---|
| `c log2(j+2)` | `O_c(N^3)` | `tau(N) >= 2·2^{(N-K')/c}` | yes (the route's e3 leg) |
| `c log2^kappa(j+2)`, `kappa >= 1` | `O_{c,kappa}(N^3 log^kappa N)` | `tau(N) >= 2^{((N-K')/c)^{1/kappa}}` | yes, every `c, kappa` |
| `c (j+2)^theta`, `0 < theta < 1` | `O_{c,theta}(N^{3+theta})` | `tau(N) >= ((N-K')/c)^{1/theta}` | yes iff `theta < (sqrt(13)-3)/2` |

The power-law criterion `theta^2 + 3 theta - 1 < 0` reads
`theta < (sqrt(13) - 3)/2 = 0.302775637...`. **Route consequence
(candidate proof):** no divergent positive plus-lane orbit realizes a
greedy-band word tracking `c log2^kappa(j+2)` (any `c > 0`,
`kappa >= 1`), nor one tracking `c (j+2)^theta` with
`theta < (sqrt 13 - 3)/2`. The mechanism is the route's unchanged
(value pin -> escape clock -> Theorem A -> ceiling); only the profile
hypothesis is relaxed, with the escape clock recomputed as
`tau(N) >= phi^{-1}(N - O(1))` at bounded depth. General criterion:
the kill fires exactly when the ceiling is `o(phi^{-1}(Theta(N)))`.

## Why this matters beyond the route

These generalized band words are **corner words**, not just designed
schedules: `rho_j = phi(j) + O(1) -> infinity` (NT); the ledger
`sum 2^{-rho_j}` converges for `kappa >= 2` and every `theta > 0` (for
`kappa = 1` iff `c > 1`); and depths in `{1,2}` with gap one give
H2_1-words. So the corner's excluded-as-orbit-words region grows from
the logarithmic band to the polylog and low-power bands — an increment
on the corner-empty target the pincer route prosecutes from the other
side.

**The threshold is the ceiling's artifact, not the phenomenon's.** If
the ceiling improves to `O(N^{k+theta})` the criterion becomes
`theta < (sqrt(k^2+4) - k)/2`: `0.4142` at `k = 2`, `0.6180` at
`k = 1`. The measured complexity of these words is near-linear, so the
true fence is very likely wider than `0.3027`; the cubic-order cell
count is what is loose, not the escape clock.

## Calibration (exit-determining; scope honesty)

`general_band_probe.py` — greedy bands at 20,000 blocks for
`phi = 2 log2^2(j+2)`, `2(j+2)^{1/4}`, `2(j+2)^{1/2}`; `Decimal` at 60
digits with the minimum decision margin printed (every greedy decision
decided with margin `>= 7.5e-7`, ~48 orders above the arithmetic
error); ceiling normal form verified on 18,755 / 19,972 / 19,859
indices; `p(8,16,24,32)` = (9,26,50,85) / (9,26,56,91) / (9,26,63,116).

- `theta = 1/4`: escape demand `(N/2)^4 = 65,536` at `N = 32` against
  measured 91 — the fence is comfortable at accessible `N`.
- `kappa = 2`: demand `2^{sqrt(N/2)} = 16` at `N = 32` against
  measured 85 — **the contradiction is asymptotic only** (crossover of
  `2^{sqrt(N/2)}` against `N^3 log^2 N` near `N ≈ 3–5·10^3`); the
  calibration confirms the normal form and complexity shape, never the
  kill at finite `N`.
- `theta = 1/2` (deliberately outside the proved criterion): measured
  complexity stays below the demand with a widening gap — evidence the
  threshold is the ceiling's artifact — but the chain does **not**
  close at `theta = 1/2` as proved and is not claimed.

No fresh literature search has been run by any seat on this node; no
novelty is claimed for the ceiling's type (factor complexity of
first-difference codings of `ceil(linear + slowly varying)` words).
