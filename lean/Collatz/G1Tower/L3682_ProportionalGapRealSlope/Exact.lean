/-
Collatz/G1Tower/L3682_ProportionalGapRealSlope/Exact.lean -- the exponent of the
unrounded slope `nuExact` (fourth part of claim L3682).
-/
import Collatz.G1Tower.L3682_ProportionalGapRealSlope.Statement

namespace Collatz.L3682

theorem rExact_pos : 0 < rExact := by unfold rExact; positivity

theorem logb_rExact : Real.logb 2 rExact = 13 / 10 - Real.logb 2 3 := by
  unfold rExact
  rw [Real.logb_div (by positivity) (by norm_num), Real.logb_rpow (by norm_num) (by norm_num)]

theorem logb_three_gt : 13 / 10 < Real.logb 2 3 := by
  rw [Real.lt_logb_iff_rpow_lt (by norm_num) (by norm_num)]
  have h : ((2 : ℝ) ^ ((13 : ℝ) / 10)) ^ (10 : ℕ) < (3 : ℝ) ^ (10 : ℕ) := by
    rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num)]
    norm_num
  exact lt_of_pow_lt_pow_left₀ 10 (by norm_num) h

theorem zExact_pos : 0 < zExact := by unfold zExact; positivity

theorem zExact_lt_one : zExact < 1 := by
  unfold zExact
  have h : (2 : ℝ) ^ ((295 : ℝ) / 20) ≤ 2 ^ (15 : ℝ) :=
    Real.rpow_le_rpow_of_exponent_le (by norm_num) (by norm_num)
  have h2 : (2 : ℝ) ^ (15 : ℝ) = 32768 := by
    rw [show (15 : ℝ) = ((15 : ℕ) : ℝ) by norm_num, Real.rpow_natCast]; norm_num
  rw [h2] at h
  have : (2 : ℝ) ^ ((295 : ℝ) / 20) / 3 ^ 11 * (3 / 2) ≤ 32768 / 3 ^ 11 * (3 / 2) := by gcongr
  refine this.trans_lt ?_
  norm_num

theorem part_D : ∃ C : ℝ, ∀ h : ℕ, 1 ≤ h →
    Real.logb 2 (nuExact h) ≤ -(5 / 2) * (Real.logb 2 3 - 13 / 10) * (h : ℝ) ^ 2 + C * h := by
  set K1 : ℝ := 4 / 3 ^ 10 * (1 + (3 / 2 : ℝ) ^ 10) / (1 - zExact) with hK1
  have hz1 := zExact_lt_one
  have hK1pos : 0 < K1 := by
    rw [hK1]
    have : 0 < 1 - zExact := by linarith
    positivity
  refine ⟨|Real.logb 2 K1| + 2 * Real.logb 2 (9 / 4), fun h hh => ?_⟩
  have hnu : nuExact h = K1 * ((9 / 4 : ℝ) ^ (2 * h) * (rExact ^ (5 * (h * (h + 1) / 2)) *
      zExact ^ (3 * h + 3))) := by
    unfold nuExact
    rw [hK1]
    have : 1 - zExact ≠ 0 := by linarith
    field_simp
  have hr := rExact_pos
  have hz := zExact_pos
  have hlogz : Real.logb 2 zExact ≤ 0 := Real.logb_nonpos (by norm_num) hz.le hz1.le
  rw [hnu, Real.logb_mul hK1pos.ne' (by positivity), Real.logb_mul (by positivity) (by positivity),
    Real.logb_mul (by positivity) (by positivity), Real.logb_pow, Real.logb_pow, Real.logb_pow,
    logb_rExact]
  have hN : ((5 * (h * (h + 1) / 2) : ℕ) : ℝ) = 5 / 2 * ((h : ℝ) ^ 2 + h) := by
    have : 2 * (h * (h + 1) / 2) = h * (h + 1) := Nat.two_mul_div_two_of_even (Nat.even_mul_succ_self h)
    have h2 : ((2 * (h * (h + 1) / 2) : ℕ) : ℝ) = (h : ℝ) * (h + 1) := by
      rw [this]; push_cast; ring
    push_cast at h2 ⊢
    nlinarith
  rw [hN]
  have hg := logb_three_gt
  have hh1 : (1 : ℝ) ≤ h := by exact_mod_cast hh
  have hL2 : 0 < Real.logb 2 (9 / 4 : ℝ) := Real.logb_pos (by norm_num) (by norm_num)
  have hL1 : Real.logb 2 K1 ≤ |Real.logb 2 K1| := le_abs_self _
  have hz3 : ((3 * h + 3 : ℕ) : ℝ) * Real.logb 2 zExact ≤ 0 :=
    mul_nonpos_of_nonneg_of_nonpos (by positivity) hlogz
  push_cast at hz3 ⊢
  have e1 : (0 : ℝ) ≤ 5 / 2 * ((h : ℝ) ^ 2 + h) * (Real.logb 2 3 - 13 / 10) - 5 / 2 * (h : ℝ) ^ 2 *
      (Real.logb 2 3 - 13 / 10) := by
    have : 0 ≤ (h : ℝ) * (Real.logb 2 3 - 13 / 10) := by
      have := sub_pos.2 hg; positivity
    nlinarith
  nlinarith [mul_le_mul_of_nonneg_right hL1 (by linarith : (0 : ℝ) ≤ h),
    mul_nonneg (abs_nonneg (Real.logb 2 K1)) (by linarith : (0 : ℝ) ≤ h - 1)]

end Collatz.L3682
