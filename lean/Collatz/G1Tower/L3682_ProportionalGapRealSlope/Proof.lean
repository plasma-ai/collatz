/-
Collatz/G1Tower/L3682_ProportionalGapRealSlope/Proof.lean -- proof of claim L3682.

Wiki claim: wiki/theory/g1_tower/L3682_proportional_gap_real_slope (see
Statement.lean for the statement transcription; the card's _proof.md page carries the
prose proof this module renders).

Proof route:

* `Bank`: the real bank terms are positive with consecutive ratio at most `4/7`
  (`2^(g_(i+1)) - 1 ≤ (31/15)(2^(g_i) - 1)`, `2^(g_i) (2/a)^(11+i) ≤ 2 (5/6)^(11+i)`), so the
  series converges with `15/a^10 ≤ |ρ_∞| < (5/2)(15/a^10) < 1/2` and sign `-η`
  (`rhoInf_part`); the real series `ρ_ℝ` of claim L3667 is the same number, by the
  telescoping of the clock identity over `ℝ` (`rhoR_eq_rhoInf`).
* `Tail`: claim L3667's real tail majorant (1) with free moduli `r_+ ≥ |r|`,
  `z_+ ≥ |z_s|` and the input one-norm in place of the largest coordinate
  (`tnorm_Ueval_le1`, `tnorm_ck_le'`, `value_real`).
* `Slope`: at `a = 3` the moduli `821/1000`, `234/1000` are certified by
  `(2463/1000)^10 > 2^13` and `(118098 · 234/1000)^4 > 2^59`, which gives the first part
  (`part_A`); the exclusion of the integer roots follows from `|M - ρ_∞| > 1` (`η = 1`) and
  `> 1/2` (`η = -1`) (`part_C`).
* `Exact`: the exponent of the unrounded slope (`part_D`).
* `NormLower`, `Dyadic`, `Dyadic2`, `Arch`, `Product`: the product formula for `A_U = 0`:
  the coordinates of `D C_U` are integers (the dyadic and `a`-adic filtrations of claim
  L3663), with the coordinatewise dyadic tail identity they are divisible by
  `2^((n + 19 - i)/20)`, `n = 20 d + 65 h^2 + 890 h + 625`, so `D C_U` is `t^n` times an
  algebraic integer and the product of its twenty complex absolute values is at least `2^n`
  (`norm_lower`); the tail identity at every embedding bounds each value by the real
  majorant with the exact `|r| = 2^(13/10)/a` (`emb_bound`); comparing the two
  gives the exponent (`product_bound`, `part_E`).
-/
import Collatz.G1Tower.L3682_ProportionalGapRealSlope.Statement
import Collatz.G1Tower.L3682_ProportionalGapRealSlope.Slope
import Collatz.G1Tower.L3682_ProportionalGapRealSlope.Exact
import Collatz.G1Tower.L3682_ProportionalGapRealSlope.Product

namespace Collatz.L3682

open Polynomial Collatz.L3663 Collatz.L3667 Collatz.L3650

theorem logb_DD (a h : ℕ) (ha3 : 3 ≤ a) :
    Real.logb 2 (DD a h : ℝ) = (dd h : ℝ) + (28 * h + 60 : ℕ) * Real.logb 2 a := by
  have h3 : (0 : ℝ) < a := by exact_mod_cast (by omega : 0 < a)
  unfold DD
  push_cast
  rw [Real.logb_mul (by positivity) (by positivity), Real.logb_pow, Real.logb_pow,
    Real.logb_self_eq_one (by norm_num)]
  push_cast
  ring

set_option maxHeartbeats 400000 in
theorem part_E_aux {a : ℕ} (ha : Odd a) (ha3 : 3 ≤ a) :
    ∃ C : ℝ, ∀ η : ℤ, (η = 1 ∨ η = -1) → ∀ h : ℕ, 1 ≤ h →
    ∀ x : Fin 3 × Fin 20 → ℤ, AU a h (mm h) (uPoly x) = 0 → CU a η h (mm h) (uPoly x) ≠ 0 →
      5 / 2 * Real.logb 2 a * (h : ℝ) ^ 2 - C * h ≤ Real.logb 2 (oneNorm x) := by
  have h3 : (3 : ℝ) ≤ a := by exact_mod_cast ha3
  have ha0 : (0 : ℝ) < a := by linarith
  have hla : 0 ≤ Real.logb 2 (a : ℝ) := Real.logb_nonneg (by norm_num) (by linarith)
  have hlq : 0 ≤ Real.logb 2 (9 / 4 : ℝ) := Real.logb_nonneg (by norm_num) (by norm_num)
  set la := Real.logb 2 (a : ℝ) with hla_def
  set lq := Real.logb 2 (9 / 4 : ℝ) with hlq_def
  set l1 := Real.logb 2 (1 + bb a : ℝ) with hl1
  set l32 := Real.logb 2 (3 / 2 : ℝ) with hl32
  refine ⟨26 * la + 2 * lq + 50 * la + |l1| + |l32|, fun η hη h hh x hA hC => ?_⟩
  have hprod := product_bound ha ha3 hη hh x hA hC
  have hz0 := zplus_pos a ha3
  have hz1 : 2 ^ 14 / (a : ℝ) ^ 10 ≤ 1 / 3 := zplus_le ha3
  have hb := bb_pos ha3
  have hr : 0 < tnorm (rr a) := by
    rw [tnorm_rr ha3]; have := tv_pos; positivity
  have h1z : 0 < 1 - 2 ^ 14 / (a : ℝ) ^ 10 := by linarith
  have hcpos : 0 < cOne a h := by
    unfold cOne; positivity
  have hDpos : 0 < (DD a h : ℝ) := by
    unfold DD
    have : 0 < a := by omega
    positivity
  have hLpos : 0 < oneNorm x := by
    by_contra hne
    have h0 : oneNorm x = 0 := le_antisymm (not_lt.1 hne) (oneNorm_nonneg x)
    rw [h0, mul_zero, mul_zero, zero_pow (by norm_num)] at hprod
    have : (0 : ℝ) < 2 ^ nn h := by positivity
    linarith
  have hlog := Real.logb_le_logb_of_le (b := 2) (by norm_num) (by positivity) hprod
  rw [Real.logb_pow, Real.logb_pow, Real.logb_mul hDpos.ne' (by positivity),
    Real.logb_mul hcpos.ne' hLpos.ne', Real.logb_self_eq_one (by norm_num), logb_DD a h ha3] at hlog
  have hc := logb_cOne ha3 h
  have hnn : (nn h : ℝ) = 20 * dd h + (65 * (h : ℝ) ^ 2 + 890 * h + 625) := by
    unfold nn; push_cast; ring
  rw [hnn] at hlog
  push_cast at hlog hc
  set L := Real.logb 2 (oneNorm x) with hL
  have hh1 : (1 : ℝ) ≤ h := by exact_mod_cast hh
  have e1 : la ≤ la * h := by nlinarith
  have e2 : |l1| ≤ |l1| * h := by nlinarith [abs_nonneg l1]
  have e3 : |l32| ≤ |l32| * h := by nlinarith [abs_nonneg l32]
  have e4 : l1 ≤ |l1| := le_abs_self _
  have e5 : l32 ≤ |l32| := le_abs_self _
  have e6 : 0 ≤ lq * h := mul_nonneg hlq (by linarith)
  linarith

theorem claim : statement := by
  refine ⟨fun η hη h hh x hx c hc => part_A hη hx hc,
    fun a ha3 ha η hη => rhoInf_part ha3 hη,
    fun η hη h hh x hx c hc => part_C hη hx hc, part_D,
    fun a ha3 ha => part_E_aux ha ha3⟩

end Collatz.L3682
