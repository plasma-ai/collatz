/-
Collatz/G1Tower/L3663_ProportionalGapRationalImage/Series.lean -- identity (1):
L3650's bank equals `eta a^(-10) (sum_k proj(M_k) + b)`, with `M_k` the
difference of the two Theta coefficients, by telescoping.
-/
import Collatz.G1Tower.L3663_ProportionalGapRationalImage.Clock

namespace Collatz.L3663

open Polynomial Collatz.L3650 Filter Topology

variable {a : ℕ}

theorem clockS_succ_eq (k : ℕ) : clockS (k + 1) = T0 k + 11 * k + 10 := by
  have h1 := clockS_two (k + 1)
  have h2 := two_T0_int k
  have : (clockS (k + 1) : ℤ) = T0 k + 11 * k + 10 := by
    have h1' : (2 : ℤ) * (clockS (k + 1) : ℤ) = ((k + 1 : ℕ) : ℤ) * (((k + 1 : ℕ) : ℤ) + 19) := by
      exact_mod_cast h1
    push_cast at h1'
    nlinarith
  exact_mod_cast this

theorem clockR_succ (k : ℕ) : clockR (k + 1) = clockR k + (10 + k) + gStep k := by
  unfold clockR
  rw [clockS_succ, clockG_succ]
  unfold dStep
  omega

theorem clockS_one : clockS 1 = 10 := by decide

noncomputable def pK (a k : ℕ) : ℚ_[2] :=
  (2 : ℚ_[2]) ^ (clockR k + k) * (((a : ℚ_[2]) ^ (clockS (k + 1)))⁻¹)

noncomputable def uK (a k : ℕ) : ℚ_[2] := (((a : ℚ_[2]) / 2) ^ (10 + k)) * pK a k

theorem a_ne_zero (ha : Odd a) : (a : ℚ_[2]) ≠ 0 := by
  intro h
  have := norm_odd ha
  rw [h] at this
  simp at this

theorem proj_Mk (a k : ℕ) :
    proj (Mk a k) = proj (thetaCoeff a 0 k) * (1 - bb a * ((a : ℚ) / 2) ^ k) := by
  unfold Mk
  rw [proj_sub, mono_zero_exp, proj_smul, thetaCoeff_one_eq, mul_comm (thetaCoeff a 0 k), proj_smul]
  ring

theorem nuK_eq (ha : Odd a) (k : ℕ) :
    ((proj (Mk a k) : ℚ) : ℚ_[2]) = (a : ℚ_[2]) ^ 10 * (pK a k - uK a k) := by
  have ha' := a_ne_zero ha
  rw [proj_Mk, proj_theta0]
  unfold uK
  unfold pK bb
  rw [clockS_succ_eq]
  push_cast
  simp only [div_pow]
  field_simp
  ring

theorem uK_succ (ha : Odd a) (k : ℕ) : uK a (k + 1) = (2 : ℚ_[2]) ^ (gStep k) * pK a k := by
  have ha' := a_ne_zero ha
  unfold uK
  unfold pK
  have e1 : clockR (k + 1) + (k + 1) = (11 + k) + (gStep k + (clockR k + k)) := by
    rw [clockR_succ]; omega
  have e2 : clockS (k + 1 + 1) = clockS (k + 1) + (11 + k) := by
    rw [clockS_succ]; unfold dStep; omega
  rw [e1, e2]
  simp only [div_pow]
  field_simp
  ring

theorem uK_zero (ha : Odd a) : uK a 0 = ((2 : ℚ_[2]) ^ 10)⁻¹ := by
  have ha' := a_ne_zero ha
  unfold uK
  unfold pK
  have : clockR 0 = 0 := by decide
  rw [this, clockS_one]
  simp only [div_pow]
  field_simp
  ring

theorem bankTerm_eq (ha : Odd a) (k : ℕ) :
    bankTerm a k = (2 : ℚ_[2]) ^ 10 * (((2 : ℚ_[2]) ^ (gStep k) - 1) * pK a k) := by
  have ha' := a_ne_zero ha
  unfold bankTerm pK qRatio
  have e1 : clockR k + k + 10 = clockG k + clockS (k + 1) := by
    unfold clockR; rw [clockS_succ]; unfold dStep; omega
  have e3 : (2 : ℚ_[2]) ^ (clockG k) * 2 ^ (clockS (k + 1)) = 2 ^ 10 * 2 ^ (clockR k + k) := by
    rw [← pow_add, ← pow_add]; congr 1; omega
  simp only [div_pow]
  field_simp
  linear_combination ((2 : ℚ_[2]) ^ gStep k - 1) * e3


theorem norm_pK (ha : Odd a) (k : ℕ) : ‖pK a k‖ = ((2 : ℝ) ^ (clockR k + k))⁻¹ := by
  unfold pK
  rw [norm_mul, norm_inv, norm_pow, norm_pow, norm_odd ha, norm_two]
  simp

theorem norm_pK_le (ha : Odd a) (k : ℕ) : ‖pK a k‖ ≤ (1 / 2 : ℝ) ^ k := by
  rw [norm_pK ha, one_div, inv_pow]
  apply inv_anti₀ (by positivity)
  exact pow_le_pow_right₀ (by norm_num) (by omega)

theorem norm_uK_le (ha : Odd a) (k : ℕ) : ‖uK a k‖ ≤ 2 ^ 10 * (1 / 2 : ℝ) ^ k := by
  unfold uK
  rw [norm_mul, norm_pow, norm_div, norm_odd ha, norm_two, norm_pK ha]
  have h1 : k ≤ clockR k := by
    have := le_clockG k
    unfold clockR; omega
  have h2 : ((2 : ℝ) ^ (clockR k + k))⁻¹ ≤ ((2 : ℝ) ^ (k + k))⁻¹ :=
    inv_anti₀ (by positivity) (pow_le_pow_right₀ (by norm_num) (by omega))
  calc (1 / 2⁻¹ : ℝ) ^ (10 + k) * ((2 : ℝ) ^ (clockR k + k))⁻¹
      ≤ (1 / 2⁻¹ : ℝ) ^ (10 + k) * ((2 : ℝ) ^ (k + k))⁻¹ := by gcongr
    _ = 2 ^ 10 * (1 / 2 : ℝ) ^ k := by
      rw [pow_add, pow_add]; simp only [one_div, inv_pow, inv_inv]; field_simp

theorem summable_pK (ha : Odd a) : Summable (pK a) :=
  Summable.of_norm_bounded summable_geometric_two (norm_pK_le ha)

theorem summable_uK (ha : Odd a) : Summable (uK a) :=
  Summable.of_norm_bounded (summable_geometric_two.mul_left _) (norm_uK_le ha)

theorem rho_formula (ha : Odd a) {η : ℤ} :
    Summable (fun k => ((proj (Mk a k) : ℚ) : ℚ_[2])) ∧
    rho a η = (η : ℚ_[2]) * ((a : ℚ_[2]) ^ 10)⁻¹ *
      (∑' k, ((proj (Mk a k) : ℚ) : ℚ_[2]) + ((bb a : ℚ) : ℚ_[2])) := by
  have ha' := a_ne_zero ha
  have hp := summable_pK ha
  have hu := summable_uK ha
  have hu1 : Summable (fun k => (2 : ℚ_[2]) ^ (gStep k) * pK a k) := by
    have := (summable_nat_add_iff 1).2 hu
    simpa [uK_succ ha] using this
  have hν : (fun k => ((proj (Mk a k) : ℚ) : ℚ_[2])) =
      fun k => (a : ℚ_[2]) ^ 10 * (pK a k - uK a k) := funext (nuK_eq ha)
  rw [hν]
  refine ⟨(hp.sub hu).mul_left _, ?_⟩
  have hbk : (fun k => bankTerm a k) =
      fun k => (2 : ℚ_[2]) ^ 10 * ((2 : ℚ_[2]) ^ (gStep k) * pK a k - pK a k) :=
    funext fun k => by rw [bankTerm_eq ha]; ring
  have hT : ∑' k, uK a k = uK a 0 + ∑' k, (2 : ℚ_[2]) ^ (gStep k) * pK a k := by
    rw [hu.tsum_eq_zero_add]
    simp [uK_succ ha]
  unfold rho
  rw [hbk, tsum_mul_left, Summable.tsum_sub hu1 hp, tsum_mul_left, Summable.tsum_sub hp hu, hT,
    uK_zero ha]
  have hb : ((bb a : ℚ) : ℚ_[2]) = ((a : ℚ_[2]) / 2) ^ 10 := by unfold bb; push_cast; ring
  rw [hb]
  field_simp
  ring

end Collatz.L3663
