/-
Collatz/G1Tower/L3682_ProportionalGapRealSlope/Bank.lean -- the real reset sum
`ρ_∞` of L3650's bank: sign and size for every odd `a ≥ 3`, and its equality with
L3667's real series `ρ_ℝ`.
-/
import Collatz.G1Tower.L3667_ProportionalGapWeightedDescent.Proof
import Collatz.G1Tower.L3682_ProportionalGapRealSlope.Statement

namespace Collatz.L3682

open Polynomial Collatz.L3663 Collatz.L3667 Collatz.L3650

variable {a : ℕ}

/-! The terms of the real bank series. -/

theorem gStep_ge_four (i : ℕ) : 4 ≤ gStep i := by
  rw [gStep_eq]; omega

theorem gStep_le_succ (i : ℕ) : gStep (i + 1) ≤ gStep i + 1 := by
  rw [gStep_eq, gStep_eq]; omega

theorem gStep_mono (i : ℕ) : gStep i ≤ gStep (i + 1) := by
  rw [gStep_eq, gStep_eq]; omega

theorem qRatio_real (a : ℕ) : qRatio ℝ a = (a : ℝ) / 2 := rfl

theorem bankTermR_pos (ha3 : 3 ≤ a) (i : ℕ) : 0 < bankTermR a i := by
  unfold bankTermR
  have h2 : (1 : ℝ) < 2 ^ gStep i :=
    one_lt_pow₀ (by norm_num) (by have := gStep_ge_four i; omega)
  have h3 : (0 : ℝ) < a := by exact_mod_cast (by omega : 0 < a)
  rw [qRatio_real]
  have : 0 < (2 : ℝ) ^ gStep i - 1 := by linarith
  positivity

theorem bankTermR_zero (ha3 : 3 ≤ a) : bankTermR a 0 = 15 * (2 / (a : ℝ)) ^ 10 := by
  have ha' : (a : ℝ) ≠ 0 := by
    have : (0 : ℝ) < a := by exact_mod_cast (by omega : 0 < a)
    exact this.ne'
  unfold bankTermR
  have e1 : gStep 0 = 4 := by rw [gStep_eq]
  have e2 : clockG 0 = 0 := by decide
  have e3 : clockS 1 = 10 := clockS_one
  rw [e1, e2, e3, qRatio_real]
  field_simp
  norm_num

theorem two_pow_gStep_mul_le (ha3 : 3 ≤ a) (i : ℕ) :
    (2 : ℝ) ^ gStep i * (2 / (a : ℝ)) ^ (11 + i) ≤ 2 * (5 / 6 : ℝ) ^ (11 + i) := by
  have h3 : (3 : ℝ) ≤ a := by exact_mod_cast ha3
  set d := 11 + i with hd
  have hg : 10 * gStep i ≤ 3 * d + 9 := by
    rw [gStep_eq]; omega
  have hx : (0 : ℝ) ≤ (2 : ℝ) ^ gStep i * (2 / (a : ℝ)) ^ d := by positivity
  have hy : (0 : ℝ) ≤ 2 * (5 / 6 : ℝ) ^ d := by positivity
  rw [← pow_le_pow_iff_left₀ hx hy (by norm_num : (10 : ℕ) ≠ 0)]
  have e1 : ((2 : ℝ) ^ gStep i * (2 / (a : ℝ)) ^ d) ^ 10 =
      ((2 : ℝ) ^ (10 * gStep i)) * (2 ^ (10 * d) / ((a : ℝ) ^ 10) ^ d) := by
    ring
  have e2 : (2 * (5 / 6 : ℝ) ^ d) ^ 10 = 2 ^ 10 * ((5 / 6 : ℝ) ^ 10) ^ d := by
    rw [mul_pow, ← pow_mul, ← pow_mul, mul_comm d 10]
  rw [e1, e2]
  have h4 : (2 : ℝ) ^ (10 * gStep i) ≤ 2 ^ (3 * d + 9) :=
    pow_le_pow_right₀ (by norm_num) hg
  have h5 : (2 : ℝ) ^ 13 / (a : ℝ) ^ 10 ≤ (5 / 6 : ℝ) ^ 10 := by
    rw [div_le_iff₀ (by positivity)]
    have : ((5 / 6 : ℝ) * 3) ^ 10 ≤ ((5 / 6 : ℝ) * a) ^ 10 :=
      pow_le_pow_left₀ (by norm_num) (by linarith) 10
    rw [mul_pow] at this
    nlinarith [this]
  have h6 : (2 : ℝ) ^ (10 * d) / ((a : ℝ) ^ 10) ^ d = ((2 : ℝ) ^ 10 / (a : ℝ) ^ 10) ^ d := by
    rw [div_pow, ← pow_mul, ← pow_mul]
  have h7 : ((2 : ℝ) ^ 13 / (a : ℝ) ^ 10) ^ d ≤ ((5 / 6 : ℝ) ^ 10) ^ d :=
    pow_le_pow_left₀ (by positivity) h5 d
  have h8 : ((2 : ℝ) ^ 13 / (a : ℝ) ^ 10) ^ d = 2 ^ (3 * d) * ((2 : ℝ) ^ 10 / (a : ℝ) ^ 10) ^ d := by
    rw [show (2 : ℝ) ^ 13 / (a : ℝ) ^ 10 = 2 ^ 3 * ((2 : ℝ) ^ 10 / (a : ℝ) ^ 10) by ring, mul_pow,
      ← pow_mul, mul_comm 3 d]
  rw [h6]
  have h9 : (0 : ℝ) ≤ ((2 : ℝ) ^ 10 / (a : ℝ) ^ 10) ^ d := by positivity
  calc (2 : ℝ) ^ (10 * gStep i) * ((2 : ℝ) ^ 10 / (a : ℝ) ^ 10) ^ d
      ≤ 2 ^ (3 * d + 9) * ((2 : ℝ) ^ 10 / (a : ℝ) ^ 10) ^ d := by gcongr
    _ = 2 ^ 9 * (2 ^ (3 * d) * ((2 : ℝ) ^ 10 / (a : ℝ) ^ 10) ^ d) := by rw [pow_add]; ring
    _ = 2 ^ 9 * ((2 : ℝ) ^ 13 / (a : ℝ) ^ 10) ^ d := by rw [h8]
    _ ≤ 2 ^ 9 * ((5 / 6 : ℝ) ^ 10) ^ d := by gcongr
    _ ≤ 2 ^ 10 * ((5 / 6 : ℝ) ^ 10) ^ d := by
        have : (0 : ℝ) ≤ ((5 / 6 : ℝ) ^ 10) ^ d := by positivity
        nlinarith

theorem bankTermR_succ (ha3 : 3 ≤ a) (i : ℕ) :
    bankTermR a (i + 1) = ((2 : ℝ) ^ gStep (i + 1) - 1) / ((2 : ℝ) ^ gStep i - 1) *
      ((2 : ℝ) ^ gStep i * (2 / (a : ℝ)) ^ (11 + i)) * bankTermR a i := by
  have h3 : (0 : ℝ) < a := by exact_mod_cast (by omega : 0 < a)
  have h2 : (1 : ℝ) < 2 ^ gStep i :=
    one_lt_pow₀ (by norm_num) (by have := gStep_ge_four i; omega)
  have hne : (2 : ℝ) ^ gStep i - 1 ≠ 0 := by linarith
  unfold bankTermR
  rw [clockG_succ, clockS_succ (i + 1), clockS_succ i]
  unfold dStep
  rw [qRatio_real]
  have e : (10 + (i + 1) : ℕ) = 11 + i := by omega
  have e2a : (2 : ℝ) / a = ((a : ℝ) / 2)⁻¹ := by rw [inv_div]
  rw [e, e2a, inv_pow, pow_add, pow_add, pow_add]
  have hq : ((a : ℝ) / 2) ≠ 0 := by positivity
  field_simp

theorem bankTermR_succ_le (ha3 : 3 ≤ a) (i : ℕ) : bankTermR a (i + 1) ≤ (4 / 7) * bankTermR a i := by
  rw [bankTermR_succ ha3]
  have hp := bankTermR_pos ha3 i
  have h2 : (15 : ℝ) ≤ 2 ^ gStep i - 1 := by
    have : (2 : ℝ) ^ 4 ≤ 2 ^ gStep i := pow_le_pow_right₀ (by norm_num) (gStep_ge_four i)
    linarith
  have h2' : (2 : ℝ) ^ gStep (i + 1) ≤ 2 * 2 ^ gStep i := by
    rw [← pow_succ']
    exact pow_le_pow_right₀ (by norm_num) (gStep_le_succ i)
  have hr : ((2 : ℝ) ^ gStep (i + 1) - 1) / ((2 : ℝ) ^ gStep i - 1) ≤ 31 / 15 := by
    rw [div_le_iff₀ (by linarith)]
    nlinarith
  have hq := two_pow_gStep_mul_le ha3 i
  have hq0 : 0 ≤ (2 : ℝ) ^ gStep i * (2 / (a : ℝ)) ^ (11 + i) := by positivity
  have hnum0 : 0 ≤ ((2 : ℝ) ^ gStep (i + 1) - 1) / ((2 : ℝ) ^ gStep i - 1) := by
    have : (1 : ℝ) ≤ 2 ^ gStep (i + 1) := one_le_pow₀ (by norm_num)
    exact div_nonneg (by linarith) (by linarith)
  have h5 : (5 / 6 : ℝ) ^ (11 + i) ≤ (5 / 6 : ℝ) ^ 11 :=
    pow_le_pow_of_le_one (by norm_num) (by norm_num) (by omega)
  have hfin : ((2 : ℝ) ^ gStep (i + 1) - 1) / ((2 : ℝ) ^ gStep i - 1) *
      ((2 : ℝ) ^ gStep i * (2 / (a : ℝ)) ^ (11 + i)) ≤ 4 / 7 := by
    calc _ ≤ (31 / 15 : ℝ) * (2 * (5 / 6 : ℝ) ^ 11) := by
          apply mul_le_mul hr (hq.trans (by linarith)) hq0 (by norm_num)
      _ ≤ 4 / 7 := by norm_num
  nlinarith

theorem bankTermR_le (ha3 : 3 ≤ a) (i : ℕ) : bankTermR a i ≤ bankTermR a 0 * (4 / 7 : ℝ) ^ i := by
  induction i with
  | zero => simp
  | succ n ih =>
    calc bankTermR a (n + 1) ≤ (4 / 7) * bankTermR a n := bankTermR_succ_le ha3 n
      _ ≤ (4 / 7) * (bankTermR a 0 * (4 / 7 : ℝ) ^ n) := by gcongr
      _ = _ := by rw [pow_succ]; ring

theorem summable_bankTermR (ha3 : 3 ≤ a) : Summable (bankTermR a) :=
  Summable.of_nonneg_of_le (fun i => (bankTermR_pos ha3 i).le) (bankTermR_le ha3)
    ((summable_geometric_of_lt_one (by norm_num) (by norm_num)).mul_left _)

theorem bankSum_bounds (ha3 : 3 ≤ a) :
    bankTermR a 0 ≤ ∑' i, bankTermR a i ∧ ∑' i, bankTermR a i ≤ 7 / 3 * bankTermR a 0 := by
  refine ⟨(summable_bankTermR ha3).le_tsum 0 (fun j _ => (bankTermR_pos ha3 j).le), ?_⟩
  calc ∑' i, bankTermR a i ≤ ∑' i : ℕ, bankTermR a 0 * (4 / 7 : ℝ) ^ i :=
        Summable.tsum_le_tsum (bankTermR_le ha3) (summable_bankTermR ha3)
          ((summable_geometric_of_lt_one (by norm_num) (by norm_num)).mul_left _)
    _ = 7 / 3 * bankTermR a 0 := by
        rw [tsum_mul_left, tsum_geometric_of_lt_one (by norm_num) (by norm_num)]
        norm_num; ring

theorem bankTermR_zero_div (a : ℕ) (ha3 : 3 ≤ a) :
    ((2 : ℝ) ^ 10)⁻¹ * bankTermR a 0 = 15 / (a : ℝ) ^ 10 := by
  have h3 : (0 : ℝ) < a := by exact_mod_cast (by omega : 0 < a)
  rw [bankTermR_zero ha3, div_pow]
  field_simp

theorem rhoInf_part (ha3 : 3 ≤ a) {η : ℤ} (hη : η = 1 ∨ η = -1) :
    Summable (bankTermR a) ∧ (η : ℝ) * rhoInf a η < 0 ∧
      15 / (a : ℝ) ^ 10 ≤ |rhoInf a η| ∧ |rhoInf a η| < 5 / 2 * (15 / (a : ℝ) ^ 10) ∧
      5 / 2 * (15 / (a : ℝ) ^ 10) < 1 / 2 := by
  have h3 : (3 : ℝ) ≤ a := by exact_mod_cast ha3
  obtain ⟨hlo, hhi⟩ := bankSum_bounds ha3
  have hz := bankTermR_zero_div a ha3
  have hη1 : (η : ℝ) * η = 1 := by rcases hη with rfl | rfl <;> simp
  have hη2 : |(η : ℝ)| = 1 := by rcases hη with rfl | rfl <;> simp
  have hS : 0 < ∑' i, bankTermR a i := lt_of_lt_of_le (bankTermR_pos ha3 0) hlo
  have ha10 : (3 : ℝ) ^ 10 ≤ (a : ℝ) ^ 10 := pow_le_pow_left₀ (by norm_num) h3 10
  have hpos : (0 : ℝ) < 15 / (a : ℝ) ^ 10 := by positivity
  refine ⟨summable_bankTermR ha3, ?_, ?_, ?_, ?_⟩
  · unfold rhoInf
    have : (η : ℝ) * (-(η : ℝ) * ((2 : ℝ) ^ 10)⁻¹ * ∑' i, bankTermR a i) =
        -(((2 : ℝ) ^ 10)⁻¹ * ∑' i, bankTermR a i) := by
      linear_combination (-(((2 : ℝ) ^ 10)⁻¹ * ∑' i, bankTermR a i)) * hη1
    rw [this]
    have : 0 < ((2 : ℝ) ^ 10)⁻¹ * ∑' i, bankTermR a i := by positivity
    linarith
  · unfold rhoInf
    rw [abs_mul, abs_mul, abs_neg, hη2, abs_of_pos hS, abs_of_pos (by positivity)]
    rw [one_mul]
    calc 15 / (a : ℝ) ^ 10 = ((2 : ℝ) ^ 10)⁻¹ * bankTermR a 0 := hz.symm
      _ ≤ _ := by gcongr
  · unfold rhoInf
    rw [abs_mul, abs_mul, abs_neg, hη2, abs_of_pos hS, abs_of_pos (by positivity)]
    rw [one_mul]
    calc ((2 : ℝ) ^ 10)⁻¹ * ∑' i, bankTermR a i ≤ ((2 : ℝ) ^ 10)⁻¹ * (7 / 3 * bankTermR a 0) := by
          gcongr
      _ = 7 / 3 * (15 / (a : ℝ) ^ 10) := by rw [← hz]; ring
      _ < _ := by linarith
  · have : (15 : ℝ) / (a : ℝ) ^ 10 ≤ 15 / 3 ^ 10 := by
      gcongr
    have h2 : (15 : ℝ) / 3 ^ 10 < 1 / 5 := by norm_num
    linarith

/-! The identification with the real series of L3667. -/

noncomputable def pKR (a k : ℕ) : ℝ :=
  (2 : ℝ) ^ (clockR k + k) * (((a : ℝ) ^ (clockS (k + 1)))⁻¹)

noncomputable def uKR (a k : ℕ) : ℝ := (((a : ℝ) / 2) ^ (10 + k)) * pKR a k

theorem a_ne_zeroR (ha3 : 3 ≤ a) : (a : ℝ) ≠ 0 := by
  have : (0 : ℝ) < a := by exact_mod_cast (by omega : 0 < a)
  exact this.ne'

theorem pKR_pos (ha3 : 3 ≤ a) (k : ℕ) : 0 < pKR a k := by
  unfold pKR
  have : (0 : ℝ) < a := by exact_mod_cast (by omega : 0 < a)
  positivity

theorem nuKR_eq (ha3 : 3 ≤ a) (k : ℕ) :
    ((proj (Mk a k) : ℚ) : ℝ) = (a : ℝ) ^ 10 * (pKR a k - uKR a k) := by
  have ha' := a_ne_zeroR ha3
  rw [proj_Mk, proj_theta0]
  unfold uKR pKR bb
  rw [clockS_succ_eq]
  push_cast
  simp only [div_pow]
  field_simp
  ring

theorem uKR_succ (ha3 : 3 ≤ a) (k : ℕ) : uKR a (k + 1) = (2 : ℝ) ^ (gStep k) * pKR a k := by
  have ha' := a_ne_zeroR ha3
  unfold uKR pKR
  have e1 : clockR (k + 1) + (k + 1) = (11 + k) + (gStep k + (clockR k + k)) := by
    rw [clockR_succ]; omega
  have e2 : clockS (k + 1 + 1) = clockS (k + 1) + (11 + k) := by
    rw [clockS_succ]; unfold dStep; omega
  rw [e1, e2]
  simp only [div_pow]
  field_simp
  ring

theorem uKR_zero (ha3 : 3 ≤ a) : uKR a 0 = ((2 : ℝ) ^ 10)⁻¹ := by
  have ha' := a_ne_zeroR ha3
  unfold uKR pKR
  have : clockR 0 = 0 := by decide
  rw [this, clockS_one]
  simp only [div_pow]
  field_simp
  ring

theorem bankTermR_eq (ha3 : 3 ≤ a) (k : ℕ) :
    bankTermR a k = (2 : ℝ) ^ 10 * (((2 : ℝ) ^ (gStep k) - 1) * pKR a k) := by
  have ha' := a_ne_zeroR ha3
  unfold bankTermR pKR qRatio
  have e1 : clockR k + k + 10 = clockG k + clockS (k + 1) := by
    unfold clockR; rw [clockS_succ]; unfold dStep; omega
  have e3 : (2 : ℝ) ^ (clockG k) * 2 ^ (clockS (k + 1)) = 2 ^ 10 * 2 ^ (clockR k + k) := by
    rw [← pow_add, ← pow_add]; congr 1; omega
  simp only [div_pow]
  field_simp
  linear_combination ((2 : ℝ) ^ gStep k - 1) * e3

theorem summable_pKR (ha3 : 3 ≤ a) : Summable (pKR a) := by
  refine Summable.of_nonneg_of_le (fun k => (pKR_pos ha3 k).le) (fun k => ?_)
    (summable_bankTermR ha3)
  have h2 : (15 : ℝ) ≤ 2 ^ gStep k - 1 := by
    have : (2 : ℝ) ^ 4 ≤ 2 ^ gStep k := pow_le_pow_right₀ (by norm_num) (gStep_ge_four k)
    linarith
  rw [bankTermR_eq ha3]
  have := pKR_pos ha3 k
  nlinarith

theorem summable_uKR (ha3 : 3 ≤ a) : Summable (uKR a) := by
  rw [← summable_nat_add_iff 1]
  refine Summable.of_nonneg_of_le (fun k => ?_) (fun k => ?_)
    ((summable_bankTermR ha3).mul_left 2)
  · rw [uKR_succ ha3]; have := pKR_pos ha3 k; positivity
  · rw [uKR_succ ha3, bankTermR_eq ha3]
    have h2 : (2 : ℝ) ^ gStep k ≤ 2 * (2 ^ gStep k - 1) := by
      have : (2 : ℝ) ^ 4 ≤ 2 ^ gStep k := pow_le_pow_right₀ (by norm_num) (gStep_ge_four k)
      linarith
    have := pKR_pos ha3 k
    have h4 : (1 : ℝ) ≤ 2 ^ 10 := by norm_num
    calc (2 : ℝ) ^ gStep k * pKR a k ≤ 2 * (2 ^ gStep k - 1) * pKR a k := by gcongr
      _ ≤ 2 * ((2 : ℝ) ^ 10 * ((2 ^ gStep k - 1) * pKR a k)) := by
          have : 0 ≤ ((2 : ℝ) ^ gStep k - 1) * pKR a k := by
            have : (0 : ℝ) ≤ 2 ^ gStep k - 1 := by linarith
            positivity
          nlinarith

theorem rhoR_eq_rhoInf (ha3 : 3 ≤ a) (η : ℤ) : rhoR a η = rhoInf a η := by
  have hp := summable_pKR ha3
  have hu := summable_uKR ha3
  have hu1 : Summable (fun k => (2 : ℝ) ^ (gStep k) * pKR a k) := by
    have := (summable_nat_add_iff 1).2 hu
    simpa [uKR_succ ha3] using this
  have hbk : (fun k => bankTermR a k) =
      fun k => (2 : ℝ) ^ 10 * ((2 : ℝ) ^ (gStep k) * pKR a k - pKR a k) :=
    funext fun k => by rw [bankTermR_eq ha3]; ring
  have hT : ∑' k, uKR a k = uKR a 0 + ∑' k, (2 : ℝ) ^ (gStep k) * pKR a k := by
    rw [hu.tsum_eq_zero_add]
    simp [uKR_succ ha3]
  have hν : (fun k => ((proj (Mk a k) : ℚ) : ℝ)) =
      fun k => (a : ℝ) ^ 10 * (pKR a k - uKR a k) := funext (nuKR_eq ha3)
  have ha' := a_ne_zeroR ha3
  have hA : ∑' k, bankTermR a k =
      (2 : ℝ) ^ 10 * (∑' k, (2 : ℝ) ^ (gStep k) * pKR a k - ∑' k, pKR a k) := by
    rw [hbk, tsum_mul_left, Summable.tsum_sub hu1 hp]
  have hB : ∑' k, ((proj (Mk a k) : ℚ) : ℝ) = (a : ℝ) ^ 10 * (∑' k, pKR a k - ∑' k, uKR a k) := by
    rw [hν, tsum_mul_left, Summable.tsum_sub hp hu]
  have hb : ((bb a : ℚ) : ℝ) = ((a : ℝ) / 2) ^ 10 := by unfold bb; push_cast; ring
  rw [rhoR_eq, hB, hb]
  unfold rhoInf
  rw [hA, hT, uKR_zero ha3]
  field_simp
  ring

end Collatz.L3682
