---
name: theory/g2_divergence/L13512_uniform_seed_even_step_floor/_proof
desc: |
  Proof that the maximum of the paid-move game of L13506 has
  ln ln M_k = o(k), and that the even steps of every positive orbit
  exceed every multiple of ln t up to a constant times the logarithm of
  the seed: the game as a family of chains, the bound for its maximum
  from the chain lemma of L13511, the floor, and what the proof does
  not give.
tags: []
sources: []
created: 2026-11-30T21:33:00Z
updated: 2026-11-30T21:33:00Z
---

# theory/g2_divergence/L13512_uniform_seed_even_step_floor/_proof

[[theory/g2_divergence/L13512_uniform_seed_even_step_floor/_index|..]]

This page proves the two clauses of
[[theory/g2_divergence/L13512_uniform_seed_even_step_floor/_index|L13512]].
It is author-recorded. Section 2 reads the game of L13506 as a family
of chains. Section 3 proves clause (a) from the iterated chain lemma of
L13511. Section 4 proves clause (b) from clause (a), the inclusion of
L13506 and the growth inequality of L982. Section 5 says what the proof
does not give.

The constants of this page come from L13511 and are not effective.

## 1. Notation

`T(x) = x/2` for even x and `T(x) = (3x + 1)/2` for odd x, on the
positive integers. For a seed `n >= 1`, `E_t(n)` counts the even terms
among `n, T(n), ..., T^(t-1)(n)`, and `ln` is the natural logarithm.

**The game**, as in
[[theory/g2_divergence/L13506_paid_move_game_even_step_floor/_index|L13506]].
A state is a positive integer. A free move takes x to `27x/8` when 8
divides x. A paid move takes x to any positive integer y with
`|8y - 3^b x| <= 44` for some b in `{2, 3, 4}`. `R_k` is the set of
states that a walk from 1 with at most k paid moves reaches, and
`M_k = max R_k`, which exists because
[[theory/g2_divergence/L13506_paid_move_game_even_step_floor/_index|L13506 (a)]]
says that `R_k` is finite.

**Chains**, as in
[[theory/models_computation/tao_power_rate/L13511_rational_ratio_every_log_power/_index|L13511]].
For an integer `q >= 2`, a finite set P of integers greater than q and
coprime to q, and `D >= 1`, a chain is a sequence of positive integers
with `q x_(i+1) = m_i x_i + d_i`, `m_i` in P and `|d_i| <= D`. The
`d_i` are its defects.

## 2. The game as a family of chains

**Lemma 2.1.** A walk of the game with at most k paid moves is a chain
with `q = 8`, `P = {9, 27, 81}` and `D = 44` that has at most k non-zero
defects.

*Proof.* A free move from x to y has `8y = 27x`: the numerator 27 and
the defect 0. A paid move has `8y = 3^b x + d` with b in `{2, 3, 4}`
and `|d| <= 44`: the numerator `3^b`, one of 9, 27 and 81, and the
defect d. Each numerator is greater than 8 and coprime to 8, and every
state is a positive integer. A non-zero defect comes from a paid move.
A paid move may have defect 0, so the non-zero defects number at most
the paid moves. ∎

## 3. The maximum of the game (clause (a))

**Proposition 3.1.** For every `alpha > 0` there is `B_alpha` such that

    ln(2 + M_k) <= B_alpha e^(alpha k)        for every k >= 0.

*Proof.* Apply
[[theory/models_computation/tao_power_rate/L13511_rational_ratio_every_log_power/_index|L13511 (b)]]
with `q = 8`, `P = {9, 27, 81}`, `D = 44`, `eta = 1` and `H_0 = 1`.
Here `b = 81`, `K = max(2, 44/73) = 2` and
`rho = 1 + 2 ln(81/8) / ln 8`. Given `alpha`, fix an integer
`R >= max(1, ln rho / alpha)`. Take a walk from 1 with at most k paid
moves that ends at `M_k`. By Lemma 2.1 it is a chain from 1 with at
most k non-zero defects, so

    ln ln(M_k + 2) <= (ln rho / R) k + C <= alpha k + C,

with C the constant of L13511 (b) for this R. Exponentiate, and put
`B_alpha = e^C`. ∎

**Corollary 3.2.** `ln ln M_k = o(k)` as k grows.

*Proof.* By Proposition 3.1, `ln ln(2 + M_k) <= alpha k + ln B_alpha`
for every `alpha > 0`. ∎

## 4. The floor (clause (b))

**Theorem 4.1.** For every `A > 0` there is `C_A` such that

    E_t(n) >= A ln t - C_A (1 + ln(n + 2))    for all integers n >= 1, t >= 2.

*Proof.* Let `n >= 1` and `t >= 2`. Put `s = 3 floor(t/3)`,
`e = E_s(n)`, `r = ceil(log10(n + 1))`, `k = e + r` and
`y = T^s(n) + 1`.

*The endpoint is a state of the game.* By
[[theory/g2_divergence/L13506_paid_move_game_even_step_floor/_index|L13506 (b)]],
y lies in `R_k`, so `y <= M_k`.

*The orbit grows.* By
[[theory/g2_divergence/L982_growth_exponent_odd_density/_index|L982 (i)]],
`3^(s-e) (n + 1) <= 2^s y`. Taking logarithms,

    s ln(3/2) <= ln y + e ln 3 - ln(n + 1) <= ln y + e ln 3.

*Together.* Let `alpha > 0`. Since `t <= s + 2`, `y <= M_k` and
`e <= k`, Proposition 3.1 gives

    t <= 2 + (B_alpha e^(alpha k) + k ln 3) / ln(3/2) <= B'_alpha e^(alpha k),
    B'_alpha = 2 + (B_alpha + ln 3 / (e_0 alpha)) / ln(3/2),

where `e_0` is the base of the natural logarithm and the last step uses
`k e^(-alpha k) <= 1 / (e_0 alpha)` for `k >= 0`. The case `t = 2`,
`s = 0`, is included. Take `alpha = 1/A` and logarithms:

    k >= A ln t - A ln B'_(1/A).

Since `E_t(n) >= e = k - r`,

    E_t(n) >= A ln t - ceil(log10(n + 1)) - A ln B'_(1/A).     (4.1)

Finally `ceil(log10(n + 1)) <= 1 + ln(n + 2) / ln 10`, so the theorem
holds with `C_A = 1 + max(0, A ln B'_(1/A))`. ∎

**Remark 4.2 (the seed term).** In (4.1) the seed enters only through
the number of its decimal digits, with coefficient 1 for every A. A
term in the seed is needed: the seed `n = 2^t - 1` has t odd steps
first, so `E_t(n) = 0`.

**Remark 4.3 (the fixed seed).** For a fixed seed the theorem gives
`E_t(n) / ln t -> infinity`. That is the second limit of
[[theory/g2_divergence/L983_superlogarithmic_even_step_floor/_index|L983 (ii)]],
which L983 proves by another route, from L823. The theorem adds that
the constant depends on the seed only through `ln(n + 2)`. It does not
give L983 (i) or the statement of L983 (ii) on run starts.

## 5. What the proof does not give

- **No effective constant.** `B_alpha` and `C_A` come from L13511.
- **Not exponential growth of `M_k`.** Assertion (iii) of
  [[theory/g2_divergence/L13506_paid_move_game_even_step_floor/_index|L13506 (d)]],
  `M_k <= A^(k+1)`, stays open. Corollary 3.2 is far from it: it allows
  `ln M_k` to grow like `e^(alpha k)` for every `alpha > 0`.
- **Not a power of t, and not a density.** The floor is every multiple
  of `ln t`. A floor `E_t >= t^c` would follow from a bound
  `ln M_k <= C (k + 1)^D` by L13506 (c), and a linear floor, the
  explicit form of
  [[theory/g2_divergence/L984_no_odd_density_one_orbit/_index|L984]],
  from (iii). Neither is proved, and L984 stays open.
- **The seed must be a positive integer.** At `n = -1` every step is
  odd and the shifted state `T^s(n) + 1` is 0, which is not a state of
  the game.
