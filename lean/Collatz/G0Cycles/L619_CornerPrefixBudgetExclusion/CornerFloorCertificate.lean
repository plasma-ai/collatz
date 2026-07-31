/-
Kernel certificate for the L619 corner floor.

The proof never evaluates either enormous integer power.  Mathlib's explicit
atanh partial-sum bounds bracket `log 2` and `log 3`; `norm_num` checks the
finite rational certificate (80 and 130 terms), and monotonicity of `log`
transfers the three strict logarithmic inequalities to natural-power
inequalities.
-/
import Collatz.G0Cycles.L619_CornerPrefixBudgetExclusion.Constants
import Mathlib.Analysis.SpecialFunctions.Log.Deriv

open Finset

namespace Collatz.CornerPrefixBudget

noncomputable section

set_option maxRecDepth 100000

/-- The first `n` terms in the atanh series, without the outer factor `2`. -/
def atanhPartial (x : ℝ) (n : ℕ) : ℝ :=
  ∑ i ∈ Finset.range n, x ^ (2 * i + 1) / (2 * i + 1)

/-- Mathlib's explicit geometric remainder majorant for `atanhPartial`. -/
def atanhError (x : ℝ) (n : ℕ) : ℝ :=
  x ^ (2 * n + 1) / (1 - x ^ 2)

theorem log_two_lower :
    2 * atanhPartial (1 / 3 : ℝ) 80 ≤ Real.log 2 := by
  have h := Real.sum_range_le_log_div (x := (1 / 3 : ℝ)) (by norm_num) (by norm_num) 80
  have h' := mul_le_mul_of_nonneg_left h (by norm_num : (0 : ℝ) ≤ 2)
  have hratio : ((1 + (1 / 3 : ℝ)) / (1 - 1 / 3)) = 2 := by norm_num
  rw [hratio] at h'
  simpa [atanhPartial] using h'

theorem log_two_upper :
    Real.log 2 ≤
      2 * (atanhPartial (1 / 3 : ℝ) 80 + atanhError (1 / 3 : ℝ) 80) := by
  have h := Real.log_div_le_sum_range_add (x := (1 / 3 : ℝ))
    (by norm_num) (by norm_num) 80
  have h' := mul_le_mul_of_nonneg_left h (by norm_num : (0 : ℝ) ≤ 2)
  have hratio : ((1 + (1 / 3 : ℝ)) / (1 - 1 / 3)) = 2 := by norm_num
  rw [hratio] at h'
  simpa [atanhPartial, atanhError] using h'

theorem log_three_lower :
    2 * atanhPartial (1 / 2 : ℝ) 130 ≤ Real.log 3 := by
  have h := Real.sum_range_le_log_div (x := (1 / 2 : ℝ))
    (by norm_num) (by norm_num) 130
  have h' := mul_le_mul_of_nonneg_left h (by norm_num : (0 : ℝ) ≤ 2)
  have hratio : ((1 + (1 / 2 : ℝ)) / (1 - 1 / 2)) = 3 := by norm_num
  rw [hratio] at h'
  simpa [atanhPartial] using h'

theorem log_three_upper :
    Real.log 3 ≤
      2 * (atanhPartial (1 / 2 : ℝ) 130 + atanhError (1 / 2 : ℝ) 130) := by
  have h := Real.log_div_le_sum_range_add (x := (1 / 2 : ℝ))
    (by norm_num) (by norm_num) 130
  have h' := mul_le_mul_of_nonneg_left h (by norm_num : (0 : ℝ) ≤ 2)
  have hratio : ((1 + (1 / 2 : ℝ)) / (1 - 1 / 2)) = 3 := by norm_num
  rw [hratio] at h'
  simpa [atanhPartial, atanhError] using h'

/-- Natural-log defect `A log 2 - K log 3`; positivity is equivalent to
`2^A > 3^K`. -/
def logDefect : ℝ := cornerA * Real.log 2 - cornerK * Real.log 3

private theorem rational_cert_pos :
    (0 : ℝ) <
      cornerA * (2 * atanhPartial (1 / 3 : ℝ) 80) -
        cornerK *
          (2 * (atanhPartial (1 / 2 : ℝ) 130 + atanhError (1 / 2 : ℝ) 130)) := by
  norm_num [cornerA, cornerK, atanhPartial, atanhError, Finset.sum_range_succ]
  all_goals norm_num [div_pow, pow_succ]

private theorem rational_cert_lo :
    (1 : ℝ) / (cornerT0 + 1) <
      cornerA * (2 * atanhPartial (1 / 3 : ℝ) 80) -
        cornerK *
          (2 * (atanhPartial (1 / 2 : ℝ) 130 + atanhError (1 / 2 : ℝ) 130)) := by
  norm_num [cornerA, cornerK, cornerT0, atanhPartial, atanhError,
    Finset.sum_range_succ]
  all_goals norm_num [div_pow, pow_succ]

private theorem rational_cert_hi :
    cornerA *
          (2 * (atanhPartial (1 / 3 : ℝ) 80 + atanhError (1 / 3 : ℝ) 80)) -
        cornerK * (2 * atanhPartial (1 / 2 : ℝ) 130) <
      (1 : ℝ) / cornerT0 - 1 / (2 * cornerT0 ^ 2) := by
  norm_num [cornerA, cornerK, cornerT0, atanhPartial, atanhError,
    Finset.sum_range_succ]
  all_goals norm_num [div_pow, pow_succ]

theorem logDefect_pos : 0 < logDefect := by
  have h2 := log_two_lower
  have h3 := log_three_upper
  have hr := rational_cert_pos
  dsimp [logDefect, cornerA, cornerK] at *
  nlinarith

theorem one_div_t0_succ_lt_logDefect :
    (1 : ℝ) / (cornerT0 + 1) < logDefect := by
  have h2 := log_two_lower
  have h3 := log_three_upper
  have hr := rational_cert_lo
  dsimp [logDefect, cornerA, cornerK] at *
  exact lt_of_lt_of_le hr (sub_le_sub
    (mul_le_mul_of_nonneg_left h2 (by positivity))
    (mul_le_mul_of_nonneg_left h3 (by positivity)))

theorem logDefect_lt_t0_quadratic_lower :
    logDefect < (1 : ℝ) / cornerT0 - 1 / (2 * cornerT0 ^ 2) := by
  have h2 := log_two_upper
  have h3 := log_three_lower
  have hr := rational_cert_hi
  dsimp [logDefect, cornerA, cornerK] at *
  exact lt_of_le_of_lt (sub_le_sub
    (mul_le_mul_of_nonneg_left h2 (by positivity))
    (mul_le_mul_of_nonneg_left h3 (by positivity))) hr

theorem log_one_add_inv_t0_succ_lt_logDefect :
    Real.log (1 + (1 : ℝ) / (cornerT0 + 1)) < logDefect := by
  have hlog := Real.log_lt_sub_one_of_pos
    (show (0 : ℝ) < 1 + 1 / (cornerT0 + 1) by positivity)
    (show (1 + (1 : ℝ) / (cornerT0 + 1)) ≠ 1 by
      have : (0 : ℝ) < 1 / (cornerT0 + 1) := by positivity
      linarith)
  have hrat := one_div_t0_succ_lt_logDefect
  have hlog' :
      Real.log (1 + (1 : ℝ) / (cornerT0 + 1)) <
        (1 : ℝ) / (cornerT0 + 1) := by
    simpa only [add_sub_cancel_left] using hlog
  exact lt_trans hlog' hrat

theorem logDefect_lt_log_one_add_inv_t0 :
    logDefect < Real.log (1 + (1 : ℝ) / cornerT0) := by
  have hquad := logDefect_lt_t0_quadratic_lower
  have hcompare :
      (1 : ℝ) / cornerT0 - 1 / (2 * cornerT0 ^ 2) <
        2 * ((1 : ℝ) / cornerT0) / ((1 : ℝ) / cornerT0 + 2) := by
    norm_num [cornerT0]
  have hlog := Real.le_log_one_add_of_nonneg
    (show (0 : ℝ) ≤ 1 / cornerT0 by positivity)
  exact lt_of_lt_of_le (lt_trans hquad hcompare) hlog

private theorem logDefect_eq_log_pow_div :
    logDefect = Real.log (((2 : ℝ) ^ cornerA) / ((3 : ℝ) ^ cornerK)) := by
  rw [Real.log_div (by positivity) (by positivity), Real.log_pow, Real.log_pow]
  rfl

/-- **CERT-POS.** The corner denominator is positive, without evaluating either
power. -/
theorem corner_three_pow_lt_two_pow :
    3 ^ cornerK < 2 ^ cornerA := by
  have hreal : (3 : ℝ) ^ cornerK < (2 : ℝ) ^ cornerA := by
    rw [← Real.log_lt_log_iff (by positivity) (by positivity)]
    rw [Real.log_pow, Real.log_pow]
    simpa [logDefect] using logDefect_pos
  apply (Nat.cast_lt (α := ℝ)).mp
  simpa only [Nat.cast_pow, Nat.cast_ofNat] using hreal

/-- The rational denominator used by this module is exactly the cast of the
filed natural subtraction.  This explicit bridge prevents the computation-safe
representation from changing the statement. -/
theorem cornerDelta_eq_natCast :
    cornerDelta = (((2 ^ cornerA - 3 ^ cornerK : ℕ) : ℚ)) := by
  rw [cornerDelta, Nat.cast_sub (Nat.le_of_lt corner_three_pow_lt_two_pow)]
  simp only [Nat.cast_pow, Nat.cast_ofNat]

theorem cornerDelta_pos : 0 < cornerDelta := by
  have hcastNat :
      (((3 ^ cornerK : ℕ) : ℚ)) < (((2 ^ cornerA : ℕ) : ℚ)) :=
    (Nat.cast_lt (α := ℚ)).mpr corner_three_pow_lt_two_pow
  have hq : (3 : ℚ) ^ cornerK < (2 : ℚ) ^ cornerA := by
    simpa only [Nat.cast_pow, Nat.cast_ofNat] using hcastNat
  simpa [cornerDelta] using sub_pos.mpr hq

/-- **CERT-HI.** This is the division-free strict lower-floor inequality
`t0 < 3^K/(2^A-3^K)`. -/
theorem corner_cert_hi :
    cornerT0 * 2 ^ cornerA < (cornerT0 + 1) * 3 ^ cornerK := by
  have hlog :
      Real.log (((2 : ℝ) ^ cornerA) / ((3 : ℝ) ^ cornerK)) <
        Real.log (1 + (1 : ℝ) / cornerT0) := by
    rw [← logDefect_eq_log_pow_div]
    exact logDefect_lt_log_one_add_inv_t0
  have hratio := (Real.log_lt_log_iff (by positivity) (by positivity)).mp hlog
  have hrhs :
      (1 + (1 : ℝ) / cornerT0) = (cornerT0 + 1 : ℝ) / cornerT0 := by
    have ht0 : (cornerT0 : ℝ) ≠ 0 := by norm_num [cornerT0]
    field_simp [ht0]
  rw [hrhs, div_lt_div_iff₀ (by positivity)
    (show (0 : ℝ) < cornerT0 by norm_num [cornerT0])] at hratio
  apply (Nat.cast_lt (α := ℝ)).mp
  simpa only [Nat.cast_mul, Nat.cast_add, Nat.cast_one, Nat.cast_pow,
    Nat.cast_ofNat, mul_comm] using hratio

/-- **CERT-LO.** This is the division-free strict upper-floor inequality
`3^K/(2^A-3^K) < t0+1`. -/
theorem corner_cert_lo :
    (cornerT0 + 2) * 3 ^ cornerK < (cornerT0 + 1) * 2 ^ cornerA := by
  have hlog :
      Real.log (1 + (1 : ℝ) / (cornerT0 + 1)) <
        Real.log (((2 : ℝ) ^ cornerA) / ((3 : ℝ) ^ cornerK)) := by
    rw [← logDefect_eq_log_pow_div]
    exact log_one_add_inv_t0_succ_lt_logDefect
  have hratio := (Real.log_lt_log_iff (by positivity) (by positivity)).mp hlog
  have hlhs :
      (1 + (1 : ℝ) / (cornerT0 + 1)) =
        (cornerT0 + 2 : ℝ) / (cornerT0 + 1) := by
    have ht0 : (cornerT0 + 1 : ℝ) ≠ 0 := by norm_num [cornerT0]
    field_simp [ht0]
    ring
  rw [hlhs, div_lt_div_iff₀
    (show (0 : ℝ) < cornerT0 + 1 by norm_num [cornerT0])
    (by positivity)] at hratio
  apply (Nat.cast_lt (α := ℝ)).mp
  simpa only [Nat.cast_mul, Nat.cast_add, Nat.cast_one, Nat.cast_ofNat,
    Nat.cast_pow, mul_comm] using hratio

private theorem two_pow_cornerA_mod_three :
    (2 : ZMod 3) ^ cornerA = 2 := by
  let q : ℕ := 162959677927210984182
  have hA : cornerA = 2 * q + 1 := by
    norm_num [q, cornerA]
  rw [hA, pow_add, pow_mul]
  have hbase : (2 : ZMod 3) ^ 2 = 1 := by decide
  rw [hbase, one_pow]
  norm_num

private theorem three_pow_cornerK_mod_three :
    (3 : ZMod 3) ^ cornerK = 0 := by
  have hq : cornerK = 205632218873398596255 + 1 := by
    norm_num [cornerK]
  rw [hq, pow_succ]
  have hbase : (3 : ZMod 3) = 0 := by decide
  rw [hbase, mul_zero]

private theorem two_pow_cornerA_mod_eight :
    (2 : ZMod 8) ^ cornerA = 0 := by
  have hq : cornerA = 325919355854421968362 + 3 := by
    norm_num [cornerA]
  rw [hq, pow_add]
  have hbase : (2 : ZMod 8) ^ 3 = 0 := by decide
  rw [hbase, mul_zero]

private theorem three_pow_cornerK_mod_eight :
    (3 : ZMod 8) ^ cornerK = 1 := by
  let q : ℕ := 102816109436699298128
  have hK : cornerK = 2 * q := by
    norm_num [q, cornerK]
  rw [hK, pow_mul]
  have hbase : (3 : ZMod 8) ^ 2 = 1 := by decide
  rw [hbase, one_pow]

/-- `Delta ≡ 2 (mod 3)`, expressed in the finite ring so no enormous natural
subtraction is normalized. -/
theorem cornerDelta_mod_three :
    (2 : ZMod 3) ^ cornerA - (3 : ZMod 3) ^ cornerK = 2 := by
  rw [two_pow_cornerA_mod_three, three_pow_cornerK_mod_three]
  norm_num

/-- `Delta ≡ 7 (mod 8)`, in the same computation-safe form. -/
theorem cornerDelta_mod_eight :
    (2 : ZMod 8) ^ cornerA - (3 : ZMod 8) ^ cornerK = 7 := by
  rw [two_pow_cornerA_mod_eight, three_pow_cornerK_mod_eight]
  decide

/-- Safe finite-ring image of the filed natural `Delta`, modulo three. -/
theorem cornerNatDelta_mod_three :
    ((2 ^ cornerA - 3 ^ cornerK : ℕ) : ZMod 3) = 2 := by
  rw [Nat.cast_sub (Nat.le_of_lt corner_three_pow_lt_two_pow)]
  simpa only [Nat.cast_pow, Nat.cast_ofNat] using cornerDelta_mod_three

/-- Safe finite-ring image of the filed natural `Delta`, modulo eight. -/
theorem cornerNatDelta_mod_eight :
    ((2 ^ cornerA - 3 ^ cornerK : ℕ) : ZMod 8) = 7 := by
  rw [Nat.cast_sub (Nat.le_of_lt corner_three_pow_lt_two_pow)]
  simpa only [Nat.cast_pow, Nat.cast_ofNat] using cornerDelta_mod_eight

/-- Exact rational lower side of the certified floor. -/
theorem cornerT0_lt_threshold : (cornerT0 : ℚ) < cornerThreshold := by
  rw [cornerThreshold, lt_div_iff₀]
  · have hcast :
        (cornerT0 : ℚ) * ((2 : ℚ) ^ cornerA - (3 : ℚ) ^ cornerK) <
          (3 : ℚ) ^ cornerK := by
      have hcastNat :
          ((cornerT0 * 2 ^ cornerA : ℕ) : ℚ) <
            (((cornerT0 + 1) * 3 ^ cornerK : ℕ) : ℚ) :=
        (Nat.cast_lt (α := ℚ)).mpr corner_cert_hi
      have hcert :
          (cornerT0 : ℚ) * (2 : ℚ) ^ cornerA <
            (cornerT0 + 1 : ℚ) * (3 : ℚ) ^ cornerK := by
        simpa only [Nat.cast_mul, Nat.cast_add, Nat.cast_one, Nat.cast_pow,
          Nat.cast_ofNat] using hcastNat
      calc
        (cornerT0 : ℚ) * ((2 : ℚ) ^ cornerA - (3 : ℚ) ^ cornerK) =
            cornerT0 * (2 : ℚ) ^ cornerA - cornerT0 * (3 : ℚ) ^ cornerK := by ring
        _ < (cornerT0 + 1 : ℚ) * (3 : ℚ) ^ cornerK -
            cornerT0 * (3 : ℚ) ^ cornerK := sub_lt_sub_right hcert _
        _ = (3 : ℚ) ^ cornerK := by ring
    rwa [cornerDelta]
  · exact cornerDelta_pos

/-- Exact rational upper side of the certified floor. -/
theorem threshold_lt_cornerT0_add_one :
    cornerThreshold < (cornerT0 + 1 : ℚ) := by
  rw [cornerThreshold, div_lt_iff₀]
  · have hcast :
        (3 : ℚ) ^ cornerK <
          (cornerT0 + 1 : ℚ) * ((2 : ℚ) ^ cornerA - (3 : ℚ) ^ cornerK) := by
      have hcastNat :
          ((((cornerT0 + 2) * 3 ^ cornerK : ℕ) : ℚ)) <
            ((((cornerT0 + 1) * 2 ^ cornerA : ℕ) : ℚ)) :=
        (Nat.cast_lt (α := ℚ)).mpr corner_cert_lo
      have hcert :
          (cornerT0 + 2 : ℚ) * (3 : ℚ) ^ cornerK <
            (cornerT0 + 1 : ℚ) * (2 : ℚ) ^ cornerA := by
        simpa only [Nat.cast_mul, Nat.cast_add, Nat.cast_ofNat, Nat.cast_one,
          Nat.cast_pow] using hcastNat
      have hs := sub_lt_sub_right hcert
        ((cornerT0 + 1 : ℚ) * (3 : ℚ) ^ cornerK)
      calc
        (3 : ℚ) ^ cornerK =
            (cornerT0 + 2 : ℚ) * (3 : ℚ) ^ cornerK -
              (cornerT0 + 1 : ℚ) * (3 : ℚ) ^ cornerK := by ring
        _ < (cornerT0 + 1 : ℚ) * (2 : ℚ) ^ cornerA -
              (cornerT0 + 1 : ℚ) * (3 : ℚ) ^ cornerK := hs
        _ = (cornerT0 + 1 : ℚ) *
              ((2 : ℚ) ^ cornerA - (3 : ℚ) ^ cornerK) := by ring
    rwa [cornerDelta]
  · exact cornerDelta_pos

theorem cornerT0_le_threshold : (cornerT0 : ℚ) ≤ cornerThreshold :=
  cornerT0_lt_threshold.le

end

end Collatz.CornerPrefixBudget
