---
name: research/spine_potential/g1_tower_kill_l527/leads/naive_approximant_boundary
desc: |
  The naive-approximant boundary on the exactly-linear ray, exact: the
  ray value is ν = −(1 + Θ_q(2q^{d₀}))/2 (q = 2/3); its partial sums
  have denominators exactly 3^{D_{i−1}} in lowest terms and 2-adic
  error valuation exactly D_i + i − 1, so the approximation exponent
  tends to 1/log₂3 from above — below the exponent-1 crossover integer
  exclusion requires; the naive data is exactly prefix-cylinder
  strength, and the multiplicative gap factor is log₂3.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-08-01T07:40:00Z
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/g1_tower_kill_l527/leads/naive_approximant_boundary

[[research/spine_potential/g1_tower_kill_l527/leads/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/leads/naive_approximant_boundary/evidence/_index|evidence/]]: Exact check of the naive-approximant boundary: closed form equals the
direct series 2-adically, denominators exactly 3^{D_{i-1}} in lowest
terms, error valuation exactly D_i + i - 1, and the deficit crossover
by integer power comparisons; stdlib only, exit 0 = green.

***

**Status: open — a statement-level boundary fact on the TIF* lane.
Tier 0. Consumes nothing beyond definitions: the ray value ν is
defined self-contained below (it coincides with
[[theory/g1_tower/L601_tape_infinitude_form/_index|L601]]'s ν(w) on this
word; L601 is cited at statement level only — no L600–L603 card
standing is consumed).**

## The object and its closed form

The exactly-linear ray at parameter `d₀ ≥ 1`: the parity word
`w = 1^{d₀} 0 1^{d₀+1} 0 1^{d₀+2} 0 ⋯` (runs `d_i = d₀ + i`, gaps
`g ≡ 1`), cumulative depth `D_i = Σ_{j<i} d_j = i·d₀ + i(i−1)/2`, block
`i`'s ones at tape positions `t_i + j` (`0 ≤ j < d_i`, `t_i = D_i + i`).
The 2-adic seed value is the (2-adically convergent) series

    ν := − Σ_{k: w_k = 1} 2^k·3^{−O_{k+1}},   O_{k+1} = #{ones through k}.

Summing each block's inner geometric run and telescoping, with
`X_i := 2^{t_i}·3^{−D_i}` and `q := 2/3`:

    ν = −(1 + Θ_q(2q^{d₀}))/2,   Θ_q(z) = Σ_{i≥0} q^{i(i−1)/2}·z^i,

the Tschakaloff-type series at `q = 2/3`, `z = 2(2/3)^{d₀} ∈ Q₂`. The
`+1` of `3x+1` sits in the display exactly twice: as the q-difference
inhomogeneity (the leading `1 +` — `Θ_q(z) = 1 + z·Θ_q(qz)`), and in
the `−1/2` target normalization. That is this lead's sign-site.

## The boundary, exact

The naive approximant of order `i ≥ 1` is the partial sum
`P_i = −(1/2)(1 + Σ_{j<i} X_j)`. Clearing denominators:

    P_i = −M_i/3^{D_{i−1}},   M_i = 3^{D_{i−1}} + Σ_{j=1}^{i−1} 2^{D_j+j−1}·3^{D_{i−1}−D_j},

with `M_i` odd and prime to 3 — **the denominator is exactly
`3^{D_{i−1}}` in lowest terms**. The archimedean size is uniformly
bounded (`|P_i| ≤ C(d₀)`; `C(1) = 2.7930…`), so the height is
`Θ(3^{D_{i−1}})`. The error valuations are ultrametrically exact
(`v₂(X_j) = D_j + j` strictly increasing):

    v₂(ν − P_i) = D_i + i − 1,   exactly, for every i ≥ 1,

whence the 2-adic approximation exponent (error valuation over
denominator log-height, the constant `log₂ C(d₀)` carried)

    μ_i = (D_i + i − 1)/(D_{i−1}·log₂3 + O(1)) → 1/log₂3 = 0.6309297535…,

approached FROM ABOVE with excess `∼ (4/log₂3)/i`.

## The crossover (what integer exclusion requires)

If `ν = m ∈ Z_{≥0}`, then for every `i` the collision inequality
`v₂(N) ≤ log₂|N|` on the nonzero integer numerator of `m − P_i` gives

    v₂(ν − P_i) ≤ D_{i−1}·log₂3 + log₂(m + C(d₀)).

Excluding all `m` at once therefore demands supply of exponent > 1 —
`v₂` exceeding `log₂ H` by an unbounded margin infinitely often. The
naive supply `D_i + i − 1 = D_{i−1} + d₀ + 2(i−1)` falls short by

    (log₂3 − 1)·D_{i−1} − O(i) = 0.5849625…·D_{i−1} + O(√D) bits:

supplied/required → `1/log₂3 < 1`, multiplicative gap factor exactly
`log₂3`. Because the deficit is briefly positive at small `i`, the
naive data excludes exactly a FINITE integer ball: `ν = m` is refuted
iff `log₂(m + C(d₀)) < B(d₀) = max_i [D_i + i − 1 − D_{i−1}·log₂3]`,
attained in the first few blocks (`B(1) = 3.49…` at `i = 4`;
`B(d₀) = d₀` at `i = 1` for `d₀ ≥ 4`). **The naive approximants are
exactly prefix-cylinder strength** — they exclude the integers whose
binary digits disagree with a computed prefix of ν and no others; the
TIF* demand (every `m`) is exactly the exponent-1 asymptotic regime,
and the constant-factor `log₂3` gap is the whole distance.

## Placement

- Above-boundary supply on this same ray is the two-form Padé
  constructions as imported on
  [[research/spine_potential/g1_tower_kill_l527/leads/tschakaloff_ramp_seed_irrationality/_index|tschakaloff_ramp_seed_irrationality]]
  and
  [[research/spine_potential/g1_tower_kill_l527/routes/cyclotomic_hankel_2adic_window/_index|cyclotomic_hankel_2adic_window]]
  (`n²`-gain forms; supra-crossover, conditional on their imports) —
  cited as contrast, not consumed. This lead is the floor those
  constructions must clear, now with its constants exact.
- Independence stated: this is TIF*-lane boundary data (what naive
  partial-sum supply buys against the integrality address); it serves
  neither map gap g1 (the demand rate law) nor g2 (the recycling
  composition) directly.
- What would sharpen it: the same boundary derived on the θ-family
  rays (`d_{i+1} = d_i + ⌈d_i^θ⌉`), where the exponent limit and the
  finite-ball constant become θ-parametrized.
