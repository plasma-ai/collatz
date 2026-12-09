---
name: theory/g2_divergence/L13599_elementary_multi_gap_even_step_floor
desc: |
  Elementary multi-gap even-step floor (MG_k(C_k)) for every integer
  k >= 0 from L13564(a) alone, without Matveev linear forms: at
  k-dependent entrance C_k = ceil(((1 + 5 delta_+)^(k+1) - 1)/delta_+)
  (C_0 = 5, C_1 = 25, C_2 = 102, C_3 = 404, C_4 = 1591) and
  N >= max(10 C_k 2^1000, C_k(1 + b(n))), either rho_N(n) >
  log_2(N/(10 C_k))/100 or even steps outside any k marked gaps exceed
  2.25 * 10^(-8) (N / C_k) 2^(-20 rho_N(n)).
tags: []
sources: []
id: L13599
statement: |
  Let T : Z_(>=1) -> Z_(>=1) be the shortcut Collatz map, T(x) = x/2 for
  even x and T(x) = (3x + 1)/2 for odd x. Put alpha = log_2 3,
  delta = alpha - 1 = log_2(3/2), b(n) = floor(log_2 n) + 1, and
  rho_N(n) the number of maximal blocks of consecutive even terms (gaps)
  among n, T(n), ..., T^(N-1)(n). Set delta_+ = 179/306 > delta,
  C_0 = 5, and C_k = ceil(((1 + 5 delta_+)^(k+1) - 1) / delta_+) for
  k >= 1 (so C_1 = 25, C_2 = 102, C_3 = 404, C_4 = 1591).
  (a) BIT-LENGTH GROWTH: for every x >= 1 and every L >= 0,
  b(T^L(x)) <= b(x) + delta L + 1.
  (b) ELEMENTARY MULTI-GAP FLOOR (MG_k(C_k)): for every n >= 1, every
  k >= 0, every integer N >= max(10 C_k 2^1000, C_k(1 + b(n))), and any
  choice of k distinct gaps of the first N terms (or all gaps if fewer
  than k exist), letting E' be the number of even terms among the first
  N terms outside all marked gaps, either
  rho_N(n) > log_2(N / (10 C_k)) / 100 or
  E' > 2.25 * 10^(-8) (N / C_k) 2^(-20 rho_N(n)).
  In particular, if N >= (10 C_k)^101 and
  E' <= 2.25 * 10^(-8) * 10^(1/5) C_k^(-4/5) N^(4/5) (for example
  E' <= 3.5 * 10^(-8) C_k^(-4/5) N^(4/5)), then rho_N(n) > (log_2 N)/101.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13564]
created: 2026-12-07T09:42:30Z
updated: 2026-12-09T08:08:24Z
---

# theory/g2_divergence/L13599_elementary_multi_gap_even_step_floor

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13599_elementary_multi_gap_even_step_floor/_proof|_proof]]: Proof of L13599: bit-length growth bound and sub-window partition
reduction of k marked gaps at entrance C_k directly to L13564(a).

[[theory/g2_divergence/L13599_elementary_multi_gap_even_step_floor/evidence/_index|evidence/]]: Exact integer, rational, symbolic, and 256-bit arb checks for L13599:
convergent brackets for log_2 3, recurrence closed form, certified
entrances C_0..C_10, and bit-length growth bound on shortcut orbits.

***

**An elementary sub-window partition reduces any `k >= 0` marked gaps
directly to `L13564(a)`, establishing the multi-gap even-step floor
`(MG_k(C_k))` at `k`-dependent entrance `C_k` (`C_0 = 5, C_1 = 25,
C_2 = 102, C_3 = 404`) and threshold `10 C_k 2^1000` with no linear
forms in logarithms.**

## Statement

Let `T(x) = x/2` for even `x >= 2` and `T(x) = (3x + 1)/2` for odd
`x >= 1`, `alpha = log_2 3`, `delta = alpha - 1`,
`delta_+ = 179/306 > delta`, `b(n) = floor(log_2 n) + 1`, and
`rho_N(n)` the number of gaps (maximal consecutive even blocks) among
`n, T(n), ..., T^(N-1)(n)`. Define `C_0 = 5` and
`C_k = ceil(((1 + 5 delta_+)^(k+1) - 1) / delta_+)` for `k >= 1`
(`C_1 = 25`, `C_2 = 102`, `C_3 = 404`, `C_4 = 1591`).

- **(a) Bit-length growth.** For every `x >= 1` and `L >= 0`,
  `b(T^L(x)) <= b(x) + delta L + 1`.
- **(b) Elementary multi-gap floor `(MG_k(C_k))`.** For every `n >= 1`,
  every `k >= 0`, every integer
  `N >= max(10 C_k 2^1000, C_k(1 + b(n)))`, and any `k` marked gaps
  among the first `N` terms (or all gaps if fewer than `k` exist),
  letting `E'` be the number of even terms outside all marked gaps,
  either `rho_N(n) > log_2(N / (10 C_k)) / 100` or
  `E' > 2.25 * 10^(-8) (N / C_k) 2^(-20 rho_N(n))`. Consequently, if
  `N >= (10 C_k)^101` and `E' <= 3.5 * 10^(-8) C_k^(-4/5) N^(4/5)`,
  then `rho_N(n) > (log_2 N) / 101`.

The complete proof is on [the proof page](_proof.md).

## What it says

Partitioning `[0, N)` at the right endpoints `t_1, ..., t_k` of the `k`
marked gaps creates `k + 1` sub-windows whose first `k` segments each
end in a single terminal marked gap and whose last segment meets no
marked gap at all. Solving the linear bit-length recurrence forces at
least one sub-window to satisfy both `L_j >= 5(1 + b(T^(t_(j-1))(n)))`
and `L_j >= N / (10 C_k) >= 2^1000`, where
[[theory/g2_divergence/L13564_terminal_gap_even_step_floor/_index|L13564(a)]]
applies immediately. For `k = 1`, this eliminates the `L591` import
needed at entrance `10` and lowers the threshold from `2^(2^80)` (see
[[theory/g2_divergence/L13600_complete_bivariate_mg1_and_hybrid_bisection/_index|L13600]])
to `250 * 2^1000` at entrance `25`.

## Standing

**Proved, tier 0.** Consumes only
[[theory/g2_divergence/L13564_terminal_gap_even_step_floor/_index|L13564(a) (tier 0)]],
with no external linear-forms import.

## Scope

The entrance `C_k` grows exponentially with `k` (base
`1 + 5 delta = 3.924812...`). Because rational-blind proofs of
`(MG_k(C_k))` must satisfy `C_k > k` (see
[[theory/g2_divergence/L13601_multi_gap_octave_cascade_and_trivariate_obstructions/_index|L13601]]),
fixed-entrance-10 `(MG_k)` for `k >= 2` remains open, as do the
unconditional gap floor `(GF)` and linear floor `(LF)`.

## Evidence

[The evidence script](evidence/main.py) verifies the rational brackets
`2^1054 < 3^665` and `3^306 < 2^485`, the exact algebraic recurrence
closed form for `k = 0..7`, certified integer values `C_0..C_10`
against 256-bit `flint.arb` evaluations, and clause (a) on all shortcut
orbits `1 <= x <= 500`, `0 <= L <= 40` (`1 <= x <= 100`, `0 <= L <= 20`
under `--quick`).

## Roadmap

- [ ] Independent adversarial verification under `docs/verification.md` for tier-1 promotion (consuming `L13564(a)` only).
- [ ] Reduce multi-gap entrances beyond exponential growth in `k` toward fixed-entrance-10 `(MG_k)` for `k >= 2` and the unconditional gap floor `(GF)`.
