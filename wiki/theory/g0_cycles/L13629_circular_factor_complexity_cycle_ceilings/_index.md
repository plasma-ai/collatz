---
name: theory/g0_cycles/L13629_circular_factor_complexity_cycle_ceilings
desc: |
  Universal circular factor-complexity floor for nontrivial positive
  shortcut T-cycles (p_w^circ(m) = n for m >= ceil(log_2 x_max) and an
  explicit prefix-discrepancy bound whenever p_w^circ(m) < n), together
  with effective finite K ceilings for linear circular complexity and
  bounded prefix discrepancy (kappa >= 1, delta >= 0, delta*kappa < 1).
  Combined with L13628's unconditional floor K >= 12276, unconditionally
  excludes Sturmian/Christoffel-complexity cycles (K <= 180),
  p_w^circ(m) <= (8/5) m + 1 cycles (K <= 2745), and bounded-discrepancy
  cycles at (Delta=10, kappa=10, C_0=10) (K <= 1043) and
  (Delta=100, kappa=50, C_0=10) (K <= 9482) without any external
  computation hypothesis.
tags: []
sources: []
id: L13629
statement: |
  For the shortcut map T(x) = x/2 (x even), (3x + 1)/2 (x odd) on the
  positive integers, let C be a nontrivial positive T-cycle of least
  period n = K + L (K >= 1 odd points), minimum x_min, maximum x_max,
  circular binary parity word w in {0, 1}^(Z/nZ) starting at x_0 = x_min,
  odd prefix count O(k) = sum_(t=0)^(k-1) w_t, and circular factor
  complexity p_w^circ(m) = #{w[i : i + m mod n] : 0 <= i < n}. Put
  theta = log_2 3 and b = theta - 1.
  (1) UNIVERSAL CIRCULAR COMPLEXITY FLOOR (self-contained, no
  dependencies):
  (1a) For every integer m >= ceil(log_2 x_max), p_w^circ(m) = n.
  (1b) For every integer 1 <= m < n with p = p_w^circ(m) < n,
  m < max_(0 <= k <= p) (O(k) log_2 3 - k) + log_2 x_min
  + (1/6) log_2(2p + 1) + 1/(3 ln 2).
  (2) EFFECTIVE CYCLE CEILINGS AND UNCONDITIONAL EXCLUSIONS (using L328,
  L13496, and L13628 Part 1, with zero external computation hypotheses):
  Suppose p_w^circ(m) <= kappa m + C_0 for all 1 <= m < n (kappa >= 1,
  C_0 >= 0) and O(k) log_2 3 - k <= delta k + Delta for all 0 <= k < n
  (delta >= 0; always valid with delta = b and Delta = 0), with
  delta kappa < 1. Then either n <= kappa + C_0 + 1 or
  (1 - delta kappa)((theta K - 1 - C_0)/kappa - 1)
  < Delta + delta C_0 + log_2(120 / ln 2) + (143/10) log_2 K
  + (1/6) log_2(4K + 1) + 1/(3 ln 2),
  forcing an explicit finite upper bound on K. Combined with L13628 Part
  1's unconditional floor K >= 12276, no nontrivial positive T-cycle
  exists in any of the following classes:
  - Sturmian / Christoffel-complexity cycles (p_w^circ(m) <= m + 1;
    forced K <= 180 < 12276);
  - linear circular-complexity cycles with p_w^circ(m) <= (8/5) m + 1
    (forced K <= 2745 < 12276);
  - bounded-discrepancy linear-complexity cycles with
    (Delta = 10, kappa = 10, C_0 = 10) (forced K <= 1043 < 12276) or
    (Delta = 100, kappa = 50, C_0 = 10) (forced K <= 9482 < 12276).
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L328, L13496, L13628]
created: 2026-12-07T10:45:41Z
updated: 2026-12-07T10:55:05Z
---

# theory/g0_cycles/L13629_circular_factor_complexity_cycle_ceilings

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L13629_circular_factor_complexity_cycle_ceilings/_proof|_proof]]: Proof of L13629: pigeonhole repeated circular factor of length m < n,
Terras 2-adic divisibility 2^m <= |x_j - x_u| < x_(k*), odd-integer
harmonic product bound, and effective K ceilings via L328 and L13628
Part 1 giving four unconditional cycle exclusions.

[[theory/g0_cycles/L13629_circular_factor_complexity_cycle_ceilings/evidence/_index|evidence/]]: Exact Fraction/integer and 256-bit flint.arb verification suite for
L13629: Part 1 checks on positive rational Sturmian cycles (21, 13)
and (241, 152), 3x - 1 twin control cycles through 5 and 17,
hypothesis-necessity controls for delta >= 0 and kappa >= 1, and
256-bit arb certification of the four unconditional cycle ceilings
K <= 180, 2745, 1043, 9482 < 12276.

***

**Pigeonhole on circular parity factors plus Terras's bijection mod `2^m`
forces an explicit circular factor-complexity floor for every nontrivial
positive `T`-cycle, unconditionally excluding Sturmian/Christoffel-complexity
cycles, `p_w^circ(m) <= (8/5) m + 1` cycles, and broad bounded-discrepancy
cycle classes without any external verification hypothesis.**

## Statement

Let `C` be any nontrivial positive `T`-cycle of least period `n = K + L`
(`K >= 1` odd points), minimum `x_min`, maximum `x_max`, circular binary
parity word `w in {0, 1}^(Z/nZ)` starting at `x_0 = x_min`, odd prefix
count `O(k) = sum_(t=0)^(k-1) w_t`, and circular factor complexity
`p_w^circ(m) = #{w[i : i + m mod n] : 0 <= i < n}`. Put
`theta = log_2 3` and `b = theta - 1 = log_2(3/2)`.

- **Part 1 (Universal circular complexity floor, completely self-contained):**
  - **(1a)** For every integer `m >= ceil(log_2 x_max)`, `p_w^circ(m) = n`.
  - **(1b)** For every integer `1 <= m < n` with `p = p_w^circ(m) < n`,
    `m < max_(0 <= k <= p) (O(k) log_2 3 - k) + log_2 x_min + (1/6) log_2(2p + 1) + 1/(3 ln 2)`.
- **Part 2 (Effective cycle ceilings and unconditional exclusions, using
  `L328`, `L13496`, and `L13628` Part 1 with zero external verification
  hypotheses):** Suppose `p_w^circ(m) <= kappa m + C_0` for all
  `1 <= m < n` (`kappa >= 1`, `C_0 >= 0`) and
  `O(k) log_2 3 - k <= delta k + Delta` for all `0 <= k < n`
  (`delta >= 0`; always valid with `delta = b` and `Delta = 0`), with
  `delta kappa < 1` (holding automatically for every
  `1 <= kappa < 1/b = 1.70951...` with no discrepancy assumption, and
  for every `kappa >= 1` when `delta = 0`, i.e., bounded prefix
  discrepancy `Delta`). Then either `n <= kappa + C_0 + 1` or

  ```text
  (1 - delta kappa) ((theta K - 1 - C_0)/kappa - 1)
      < Delta + delta C_0 + log_2(120 / ln 2) + (143/10) log_2 K
        + (1/6) log_2(4K + 1) + 1/(3 ln 2),
  ```

  giving an explicit finite upper bound on `K`. Combined with
  [[theory/g0_cycles/L13628_unconditional_cycle_margin_and_union_upgrade/_index|L13628 Part 1]]'s
  unconditional floor `K >= 12276`, no nontrivial positive `T`-cycle
  exists in any of the following classes:

  - *Sturmian / Christoffel-complexity cycles* (`p_w^circ(m) <= m + 1`,
    forced `K <= 180 < 12276`);
  - *Linear circular-complexity cycles* with `p_w^circ(m) <= (8/5) m + 1`
    (forced `K <= 2745 < 12276`);
  - *Bounded-discrepancy linear-complexity cycles* with
    `(Delta = 10, kappa = 10, C_0 = 10)` (`K <= 1043 < 12276`) or
    `(Delta = 100, kappa = 50, C_0 = 10)` (`K <= 9482 < 12276`).

The complete proof is on [the proof page](_proof.md).

## What it says

Whenever a nontrivial positive `T`-cycle has circular factor complexity
`p = p_w^circ(m) < n` at length `m < n`, two distinct cycle points
`x_u != x_j` within the first `p + 1` steps share their parity word of
length `m` and hence satisfy `x_u == x_j (mod 2^m)`. Because positive
integer cycle elements are distinct integers, `2^m <= |x_j - x_u| < max(x_u, x_j)`.
Bounding `max(x_u, x_j)` from `x_min` via the odd-integer harmonic
product converts sub-maximal circular factor complexity directly into a
linear upper bound on `m` in terms of `log_2 x_min` and the prefix
discrepancy `O(k) log_2 3 - k`. Pairing this with `L328`'s
`x_min < (120 / ln 2) K^(143/10)` and `L13628`'s unconditional
`n = ceil(K theta)` and `K >= 12276` completely excludes all four
infinite cycle families without invoking `(H68)` or any external
computation.

## What it does not give

- **No exclusion when `delta kappa >= 1`.** Without a discrepancy bound
  (`delta = b`), linear circular complexity with slope
  `kappa >= 1/b = 1.70951...` is not constrained by Part 2.
- **No exclusion for rational or `3x - 1` cycles.** Positive rational
  Sturmian cycles such as `(n, K) = (21, 13)` and `(241, 152)` have
  circular complexity `m + 1` and only satisfy
  `2^m | D_cyc |x_j - x_u|`, bypassing integrality; the `3x - 1` twin
  cycles through `5` (`K = 2, n = 3`) and `17` (`K = 7, n = 11`) satisfy
  `K <= 7 < 180` and have negative margin `2^n < 3^K`.

## Standing

Proved, tier 0: author-recorded by Plasma AI. No independent review is
filed under the verification contract, and no Lean declaration covers the
claim. Part 1 has zero corpus dependencies; Part 2 depends only on
tier-1 `L328`, tier-1 `L13496`, and Part 1 of `L13628` (which itself
uses zero external computation hypotheses).

**Dependency roles.**

- [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 (tier 1)]]
  and
  [[theory/g0_cycles/L13496_collective_cycle_margin/_index|L13496 (tier 1)]]
  (Lemma 4.1(i)) supply `x_min < (120 / ln 2) K^(143/10)` for every
  nontrivial positive cycle (`K >= 1`).
- [[theory/g0_cycles/L13628_unconditional_cycle_margin_and_union_upgrade/_index|L13628 (tier 0)]]
  (Part 1 `(1a)`, unconditional) supplies `n = ceil(K theta)` and
  `K >= 12276`.

## How to verify

Read [the proof page](_proof.md), then run the executable suite from the
repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L13629_circular_factor_complexity_cycle_ceilings/evidence/main.py
```

Both default and `--quick` runs complete in under one second under
`python -O` and verify Part 1 on rational Sturmian cycles `(21, 13)` and
`(241, 152)`, negative-margin `3x - 1` controls, hypothesis-necessity
controls for `delta >= 0` and `kappa >= 1`, and 256-bit `flint.arb`
certification of all four ceilings `180, 2745, 1043, 9482 < 12276` with
strictly positive derivatives for all `K > K_max`.

## Roadmap

- [ ] Independent fresh-context adversarial verification of `L13629`
      (tier 1 alongside `L13628` Part 1).
- [ ] Extending the circular complexity slope past `1/b = 1.70951...`
      without discrepancy assumptions.
