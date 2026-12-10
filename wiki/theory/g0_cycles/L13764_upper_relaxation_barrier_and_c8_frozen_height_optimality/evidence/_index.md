---
name: theory/g0_cycles/L13764_upper_relaxation_barrier_and_c8_frozen_height_optimality/evidence
desc: |
  Zero-assert exact Fraction and 800-bit flint.arb verification suite for
  L13764 certifying the frozen 278-phase rational countermodel (17,330 clock,
  1,284 matrix, 525 pair checks), both literal and kappa_277 = 2 projected
  rise intervals, determinant-1 unrestricted frozen-height optimality,
  geometric-ramp thresholds 125/138 and 188/196, cyclic projection duality,
  and the flat height-143/2 family.
tags: []
sources: []
created: 2026-12-10T07:22:09Z
updated: 2026-12-10T07:22:09Z
---

# theory/g0_cycles/L13764_upper_relaxation_barrier_and_c8_frozen_height_optimality/evidence

[[theory/g0_cycles/L13764_upper_relaxation_barrier_and_c8_frozen_height_optimality/_index|..]]

[[theory/g0_cycles/L13764_upper_relaxation_barrier_and_c8_frozen_height_optimality/evidence/main.py|main.py]]: Zero-assert exact Fraction and 800-bit flint.arb verification driver for L13764.

***

Run from the repository root:

```sh
uv run --no-sync python -O \
    wiki/theory/g0_cycles/L13764_upper_relaxation_barrier_and_c8_frozen_height_optimality/evidence/main.py
```

Exit status 0 means every check passed. Both default and `--quick` modes finish
in under two seconds using exact Python integers, `Fraction`, 800-bit
`flint.arb` ball arithmetic, and the frozen witness data in
`assets/c8_witness.json`.

**What is checked.**

1. **Fixed-length domain and Farey first-hit controls (Clause `(a)`).**
   Verifies $2^{101/100} - 1 < 2$, exact attainable rise-sum intervals on a
   small nonconstant rational ramp ($H = 7, \mu = 6/5, m \in \{2..5\}$), and
   direct first-hit minimality of the mediant search against brute-force
   enumeration for $\varepsilon = 1/\mathrm{den}$,
   $\mathrm{den} \in \{8, 30, 100, 300, 1000\}$.
2. **Cyclic projection duality and sharp parametric ramp thresholds (Clause `(b)`).**
   Cross-checks cyclic difference-inequality duality against full Cartesian
   enumeration through length $6$ (including multi-wrap clock rows), and runs
   the exact unimodular + convergent-grid search at $H_0 = 143/2, \mu = 1.40117$
   under BOTH $\theta - 1$ and $117/200$, confirming sharp thresholds `125 / 138`
   (grid from `143`, $q = 31150961018190238869556$) for
   $\Lambda < 1/(3 x_0 + 1)$ and `188 / 196` (grid from `205`,
   $q = 35270892459770675836042178475339$) for $\Lambda < 2^{-100}$.
3. **Flat height-$143/2$ family and lower-product bound (Clause `(c)`).**
   Verifies states `167–170` for all rises `2..15`, minimum triggered clock
   ratio `106/7 > 15` at `(7, 80, 106)` (with rise `16` failing `(7, 80, 106)`
   as a negative control), matrix threshold floor `20,000 > 71.5`, exact first
   admissible lengths `13708814591559906418` and `25210373950641581713540246404`,
   and the lower-product inequality $1/(3 x_0 + 1) \le \ln(1 + 1/(3 x_0))$.
4. **278-phase countermodel, literal projected interval, and unrestricted frozen-height optimality (Clause `(d)`).**
   Loads `assets/c8_witness.json` (`278` phases, `508` clock rows with
   `(7, 76, 105)` absent, `1,946` matrix cases, `834` pair cases), checks all
   `278` profile conditions, all `17,330` clock / `1,284` matrix / `525` pair
   comparisons, exact `atanh` rational enclosures plus 800-bit `flint.arb`
   bounds on $x_0 \in (2^{71}, 2^{72})$, $\Lambda_U \in (2^{-116}, 2^{-115}) \subset (0, 2^{-100})$,
   violation factor in $(5.531 \times 10^{12}, 5.532 \times 10^{12})$,
   geometric-ramp falsification at `(2, 72, 84)` ($51 + 71 = 122 > 84$),
   BOTH the literal projected interval
   `[13404889324064656160898841379619366, 13477052394414347996192613754199754]`
   and the $\kappa_{277} = 2$ pinned interval
   `[13404889324064656160898841379619366, 13477052394414347996192613550333808]`
   (each with matching primal feasibility and tight dual path), and the
   determinant-$1$ lower neighbor certifying $K + q_d > \sum_{j = 0}^{277} \lfloor H_j \rfloor$.

**What the run cannot show.** General quantifiers over arbitrary rational
heights, cyclic tables, and all genuine rational cycles (`L13578`) rest on
[the proof page](../_proof.md).
