---
name: theory/g2_divergence/L13605_rank1_mahler_two_block_exclusions_and_hankel_f2
desc: |
  Elementary zero-import rank-1 b-Mahler Collatz exclusion and linear
  height floors across all densities and all odd-denominator rationals
  of either sign (including all non-periodic complementing morphisms,
  balanced morphisms on arbitrary non-commuting pairs, explicit
  zero-O(.) floors for Thue-Morse, Period-Doubling, and Regular
  Paperfolding, and a 10-line F_2 proof of Hankel nonvanishing).
tags: []
sources: []
id: L13605
statement: |
  Let T be the shortcut Collatz map on Z_(2), alpha = log_2 3,
  alpha_+ = 485/306, and for x_0 = p/s in Z_(2) in lowest terms
  (2 nmid s, s >= 1) put H(x_0) = max(|p|, s). For W in {0, 1}^lambda
  with o ones, T_W^sh(z) = (3^o z + J_W)/2^lambda (z = x + 1).
  (a) WORD IDENTITIES AND TWO-BLOCK REDUCTION: (1) 0 <= J_W <=
  3^o(2^(lambda - o) - 1), equality iff W = 0^(lambda - o) 1^o;
  distinct equal-slope words U != V in {0, 1}^lambda (o_U = o_V = o)
  have 1 <= o <= lambda - 1 and J_U != J_V; for nonempty A, B,
  J_(AB) - J_(BA) = (2^(|A|) - 3^(o_A))(2^(|B|) - 3^(o_B))(z_B^* - z_A^*)
  is nonzero iff AB != BA. (2) If x_0 = p/s in Z_(2) realizes
  W_0 ... W_(M-1) with W_m in {U, V} indexed by f_m in {a_0, a_1}
  (a_0 != a_1, Delta_a = a_1 - a_0, C_0 = a_1 J_U - a_0 J_V,
  C_1 = J_V - J_U != 0, v = 2^lambda / 3^o), then
  p_R = -3^o(Delta_a(3^o - 2^lambda)(p + s) + C_0 s) and
  q_R = C_1(3^o - 2^lambda) s != 0 satisfy
  q_R F_(<M)(v) - p_R in 2^(M lambda) Z_(2).
  (b) UNIVERSAL RANK-1 b-MAHLER EXCLUSION: let b >= 2 and let F(x) =
  sum_(m>=0) f_m x^m be a formal power series over Z not in Q(x) with
  f_m in {a_0, a_1} (a_0 != a_1) satisfying D(x) F(x) = N(x) + E(x) F(x^b)
  for D, N, E in Z[x], E != 0, 2 nmid D(0), and 2 nmid tilde E(0) where
  E(x) = x^(e_0) tilde E(x). There exist explicit constants M_0(F) >= 1,
  c_+(F) >= c_-(F) > 0, and K_1(F), K_2(F) > 0 depending only on F such
  that for every distinct equal-slope pair U != V in {0, 1}^lambda,
  every M >= M_0(F), and every x_0 in Z_(2) realizing the first
  N = M lambda bits of phi_(U,V)(f), log_2 H(x_0) >= c(F, o/lambda) N -
  (e_0/(b - 1)) lambda - K_1(F) log_2 M - K_2(F) - K_0(F, U, V), with
  c(F, o/lambda) = (O_* - max(1, alpha o/lambda) D_*)/(b^2 O_*) >= c_-(F) > 0
  at all densities o/lambda in [0, 1]. Hence no x_0 in Z_(2) has an
  infinite parity word ending in phi_(U,V)(f). In particular, this
  excludes every non-periodic binary complementing b-uniform morphism
  on every equal-slope pair (including L9960 and L9400), and every
  non-periodic balanced complementing morphism (such as Thue-Morse) on
  every non-commuting pair A, B in {0, 1}^+ (including L1206).
  (c) EXPLICIT ZERO-O(.) FLOORS FOR TM, PD, AND PF: in the +-1
  convention (p_R = -3^o(2(3^o - 2^lambda)(p + s) + (J_U + J_V) s),
  q_R = (J_U - J_V)(3^o - 2^lambda) s): (1) Thue-Morse, every M >= 12:
  log_2(|p_R| + |q_R|) > ((2 - max(1, alpha o/lambda))/8) N - log_2(M/2)
  (slope 1/8 for v >= 1, > 0.05187 for all v; > 0.11791 on L9960,
  > 0.10848 on L9400, > 0.12148 on L1206); (2) Period-Doubling, every
  M >= 23: log_2(|p_R| + |q_R|) > ((2 - max(1, alpha o/lambda))/8) N -
  log_2((M + 25)/6); (3) Regular Paperfolding, every M >= 19:
  log_2(|p_R| + |q_R|) > ((10 - 6 max(1, alpha o/lambda))/40) N -
  log_2((2M + 12)/5) (slope 1/10 for v >= 1, > 0.01225 for all v;
  > 0.09150 on L9960, > 0.08017 on L9400).
  (d) F_2 HANKEL NONVANISHING: for every n >= 1, the Thue-Morse Hankel
  matrix H_n^TM = ((-1)^(s_2(i+j))) satisfies 2^(n-1) | det(H_n^TM) and
  det(H_n^TM)/2^(n-1) == 1 (mod 2), and the {0, 1} Period-Doubling
  Hankel matrix O_n = ((1 + v_2(i+j+1)) mod 2) satisfies
  det(O_n) == 1 (mod 2). [map: two-block automatic exclusions]
status: proved
tier: 0
depends_on: []
created: 2026-12-07T09:42:30Z
updated: 2026-12-09T08:08:24Z
---

# theory/g2_divergence/L13605_rank1_mahler_two_block_exclusions_and_hankel_f2

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13605_rank1_mahler_two_block_exclusions_and_hankel_f2/_proof|_proof]]: Self-contained proof of L13605: Collatz word identities, two-block
2-adic reduction, universal rank-1 b-Mahler Padé lifting and
Rational Root Theorem Wronskian nonvanishing, complementing morphism
corollaries, explicit TM/PD/PF floors, and F_2 Hankel block induction.

[[theory/g2_divergence/L13605_rank1_mahler_two_block_exclusions_and_hankel_f2/evidence/_index|evidence/]]: Exact symbolic, integer, rational, F_2, and 256-bit arb verification
for L13605: Collatz word identities, 7 rank-1 b-Mahler lifts plus
odd-constant necessity control, explicit TM/PD/PF Padé pairs,
Wronskians, and Collatz replays (pos/neg/rat, L9960, L1206), and
exact integer and F_2 Hankel block recurrences.

***

**Elementary zero-import exclusion and linear height floors for every
non-rational rank-1 `b`-Mahler two-block Collatz parity sequence at all
densities (subcritical, critical `c_0`, and supercritical) and for all
odd-denominator rationals of either sign, with explicit `zero-O(.)`
floors for Thue–Morse, Period-Doubling, and Regular Paperfolding and a
self-contained `F_2` proof of Hankel nonvanishing.**

## Statement

Let `T` be the shortcut Collatz map on `Z_(2)`, `alpha = log_2 3`,
`alpha_+ = 485/306`, and `H(p/s) = max(|p|, s)` for `p/s in Z_(2)` in
lowest terms (`2 nmid s`, `s >= 1`). For `W in {0, 1}^lambda` with `o`
ones, `T_W^sh(z) = (3^o z + J_W) / 2^lambda` (`z = x + 1`).

- **(a) Collatz word identities and two-block `2`-adic reduction.**
  `0 <= J_W <= 3^o (2^(lambda - o) - 1)` (equality iff
  `W = 0^(lambda - o) 1^o`); distinct equal-slope words `U != V` have
  `J_U != J_V`; for any nonempty `A, B`, `J_(AB) != J_(BA) iff AB != BA`;
  and any `x_0 = p/s in Z_(2)` realizing `W_0 ... W_(M-1)` (`W_m in {U, V}`
  governed by `f_m in {a_0, a_1}`) satisfies the exact `2`-adic
  congruence `q_R F_(<M)(v) - p_R in 2^(M lambda) Z_(2)` (`v = 2^lambda / 3^o`,
  `q_R != 0`).
- **(b) Universal rank-1 `b`-Mahler exclusion and complementing
  morphisms.** For any non-rational integer formal power series
  `F(x) = sum_(m>=0) f_m x^m` taking two distinct integer values and
  satisfying `D(x) F(x) = N(x) + E(x) F(x^b)` (`b >= 2`, `2 nmid D(0)`,
  `2 nmid tilde E(0)`), every distinct equal-slope pair `U != V` and
  every `x_0 in Z_(2)` realizing the first `N = M lambda` bits of
  `phi_(U,V)(f)` (`M >= M_0(F)`) satisfies a linear height floor with
  positive slope
  `c(F, o/lambda) = (O_* - max(1, alpha o/lambda) D_*) / (b^2 O_*) >= c_-(F) > 0`
  at all densities `o/lambda in [0, 1]`. No `x_0 in Z_(2)` has an
  infinite orbit ending in `phi_(U,V)(f)`. Consequently, every
  non-periodic binary complementing `b`-uniform morphism is excluded on
  every equal-slope pair (including
  [[theory/models_computation/burst_compression/L9960_three_step_binary_macro_exclusion/_index|L9960]]
  and
  [[theory/g2_divergence/L9400_binary_macro_ordinary_exclusion/_index|L9400]]),
  and every non-periodic balanced complementing morphism (such as
  Thue–Morse) is excluded on every non-commuting pair `(A, B)` of
  arbitrary lengths and odd counts (including
  [[theory/models_computation/guarded_mod8/L1206_two_block_positive_integrality/_index|L1206]]).
- **(c) Explicit zero-`O(.)` floors for TM, PD, and PF.** Using
  cancelled-denominator Padé lifts with constant-bounded coefficients
  and factored Wronskians, explicit floors hold from `M >= 12` (TM),
  `M >= 23` (PD), and `M >= 19` (PF), with slopes `1/8` (`v >= 1`) and
  `> 0.05187` (all `v`) for TM/PD (`> 0.11791` on `L9960`, `> 0.10848`
  on `L9400`, `> 0.12148` for TM on `L1206`), and `1/10` (`v >= 1`) and
  `> 0.01225` (all `v`) for PF (`> 0.09150` on `L9960`, `> 0.08017` on
  `L9400`).
- **(d) `F_2` Hankel nonvanishing.** For every `n >= 1`,
  `2^(n-1) | det(H_n^TM)`, `det(H_n^TM) / 2^(n-1) == 1 (mod 2)`, and
  `det(O_n) == 1 (mod 2)`.

The complete proof is on [the proof page](_proof.md).

## What it says

This result extends
[[theory/g2_divergence/L4903_thue_morse_depth_word_exclusion/_index|L4903]]
and
[[theory/g2_divergence/L4783_thue_morse_macro_exclusion/_index|L4783]]
to arbitrary non-rational rank-1 `b`-Mahler sequences, all densities
(subcritical, critical `c_0 = 0.369070...`, and supercritical), all
odd-denominator rationals of either sign, and arbitrary non-commuting
word pairs `(A, B)` for balanced complementing morphisms. Because
diagonal Padé approximation attains order-to-degree ratio approaching
`2 > log_2 3 = 1.584962...`, the `2`-adic valuation strictly beats the
archimedean clearing factor at every density `o/lambda in [0, 1]` (by
contrast, in `5x + 1` where `log_2 5 = 2.321928... > 2`, the same
method reaches only densities `< 2 / log_2 5`). The same lifted Padé
pairs give the aperiodic two-block cone-clause floor on
[[theory/g2_divergence/L13606_aperiodic_automatic_two_block_cone_clause/_index|L13606]].

## Standing

**Proved, tier 0.** Completely self-contained (`depends_on: []`; zero
external theorem imports).

## Scope

Excludes prescribed non-rational rank-1 `b`-Mahler two-block words for
all `x_0 in Z_(2)` (periodic orbits have rational `F in Q(x)` with
identically vanishing Wronskian seed `Delta = 0`, and `2 nmid tilde E(0)`
is necessary since `F(x) = 1 + x(2 - 3x) F(x^2)` evaluates to `1 in Q`
at `x = 2/3`). Does not resolve the full two-block problems `L9960`,
`L9400`, or `L1206` over arbitrary non-automatic words.

## Evidence

[The evidence script](evidence/main.py) verifies the word identities,
7 diverse rank-1 `b`-Mahler families and the `2 | tilde E(0)` necessity
control, the explicit TM/PD/PF lifted Padé pairs, factored Wronskians,
and Collatz replays on positive, negative, and odd-denominator rational
starts (including `L9960` and `L1206`), exact integer and `F_2` Hankel
determinants and block recurrences, and the periodic and `5x + 1`
barrier controls.

## Roadmap

- [ ] Independent adversarial verification under `docs/verification.md` for tier-1 promotion (zero-import).
- [ ] Extend two-block orbit exclusions beyond rank-1 `b`-Mahler automatic words toward arbitrary non-automatic schedules in `L9960`, `L9400`, and `L1206`.
