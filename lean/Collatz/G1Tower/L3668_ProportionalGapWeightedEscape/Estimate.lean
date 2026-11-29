/-
Collatz/G1Tower/L3668_ProportionalGapWeightedEscape/Estimate.lean -- the real estimates: the comparison of the shortest vector with the Gram--Schmidt bound, the
rational majorant `R_h(B)` for a general bound `B`, and the closing numerics.
-/
import Mathlib
import Collatz.G1Tower.L3667_ProportionalGapWeightedDescent.Proof

section
namespace Collatz.L3668

theorem logb_three_gt : (19 / 12 : ℝ) < Real.logb 2 3 := by
  rw [Real.lt_logb_iff_rpow_lt (by norm_num) (by norm_num)]
  have h : ((2 : ℝ) ^ (19 / 12 : ℝ)) ^ (12 : ℕ) < (3 : ℝ) ^ (12 : ℕ) := by
    rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num)]
    norm_num
  exact lt_of_pow_lt_pow_left₀ 12 (by norm_num) h

theorem logb_fiftyfive_lt : Real.logb 2 55 < 6 := by
  rw [Real.logb_lt_iff_lt_rpow (by norm_num) (by norm_num)]
  norm_num

/-- the comparison of the shortest vector of `L_h` with the Gram--Schmidt bound of `N_h` -/
theorem norm_lt_gamma {Y γ κ T : ℝ} {e : ℕ} (hY : 0 < Y) (hγ : 0 < γ)
    (h1 : (Y ^ 2 / 55) ^ 55 * ((3 : ℝ) ^ e) ^ 2 ≤ κ ^ 2)
    (hδ : Real.logb 2 κ / 55 - Real.logb 2 γ ≤ T)
    (hT : T + 3 < (e : ℝ) * Real.logb 2 3 / 55) : Y < γ := by
  have hlog55 := logb_fiftyfive_lt
  have h2 : Real.logb 2 ((Y ^ 2 / 55) ^ 55 * ((3 : ℝ) ^ e) ^ 2) ≤ Real.logb 2 (κ ^ 2) :=
    Real.logb_le_logb_of_le (by norm_num) (by positivity) h1
  rw [Real.logb_mul (by positivity) (by positivity), Real.logb_pow, Real.logb_pow,
    Real.logb_pow, Real.logb_div (by positivity) (by norm_num), Real.logb_pow, Real.logb_pow] at h2
  push_cast at h2
  have hT' : (e : ℝ) * Real.logb 2 3 > 55 * (T + 3) := by
    have := hT
    rw [lt_div_iff₀ (by norm_num)] at this
    linarith
  have : Real.logb 2 Y < Real.logb 2 γ := by
    have hmul : (e : ℝ) * Real.logb 2 3 = e * Real.logb 2 3 := rfl
    nlinarith
  exact (Real.logb_lt_logb_iff (by norm_num) hY hγ).1 this

end Collatz.L3668
end

section
open Polynomial Collatz.L3663 Collatz.L3667 Collatz.L3650

namespace Collatz.L3668

theorem Rmaj_le_gen {h : ℕ} (hh : 1 ≤ h) {B t : ℝ} (hB : B ≤ (2 : ℝ) ^ t) :
    Rmaj 3 h B ≤ (2 : ℝ) ^ (14 + ((234 * h ^ 2 + 804 * h : ℕ) : ℝ) / 20 +
      al * ((28 * h + 60 : ℕ) : ℝ) + ((3 * h : ℕ) : ℝ) + t) := by
  have hz : (2 : ℝ) ^ 14 / (3 : ℝ) ^ 10 ≤ 1 / 2 := by norm_num
  have hz0 : (0 : ℝ) ≤ (2 : ℝ) ^ 14 / (3 : ℝ) ^ 10 := by positivity
  have h1 : (1 - (2 : ℝ) ^ 14 / (3 : ℝ) ^ 10)⁻¹ ≤ 2 := by
    rw [inv_le_comm₀ (by linarith) (by norm_num)]; linarith
  have h2 : ((5 / (2 * 3) : ℝ)) ^ (5 * (h * (h + 1) / 2)) ≤ 1 := pow_le_one₀ (by norm_num) (by norm_num)
  have h3 : ((2 : ℝ) ^ 14 / (3 : ℝ) ^ 10) ^ (3 * h + 3) ≤ 1 := pow_le_one₀ hz0 (by linarith)
  have h4 : (9 / 4 : ℝ) ^ (2 * h) ≤ 2 ^ (3 * h) := by
    rw [pow_mul, pow_mul]; exact pow_le_pow_left₀ (by norm_num) (by norm_num) h
  have hD := DD_le hh
  have hD0 : (0 : ℝ) ≤ DD 3 h := Nat.cast_nonneg _
  set F : ℝ := 240 / (3 : ℝ) ^ 10 * (1 + ((3 : ℝ) / 2) ^ 10) * (9 / 4) ^ (2 * h) *
    ((5 / (2 * 3)) ^ (5 * (h * (h + 1) / 2)) * ((2 : ℝ) ^ 14 / (3 : ℝ) ^ 10) ^ (3 * h + 3)) /
      (1 - (2 : ℝ) ^ 14 / (3 : ℝ) ^ 10) with hFdef
  have hz1 : (0 : ℝ) < 1 - (2 : ℝ) ^ 14 / (3 : ℝ) ^ 10 := by norm_num
  have hF0 : 0 ≤ F := by rw [hFdef]; positivity
  have hF : F ≤ 480 * 2 ^ (3 * h) := by
    rw [hFdef, div_eq_mul_inv]
    have hc : 240 / (3 : ℝ) ^ 10 * (1 + ((3 : ℝ) / 2) ^ 10) ≤ 240 := by norm_num
    have hq0 : (0 : ℝ) ≤ (5 / (2 * 3)) ^ (5 * (h * (h + 1) / 2)) *
        ((2 : ℝ) ^ 14 / (3 : ℝ) ^ 10) ^ (3 * h + 3) := by positivity
    have hq : (5 / (2 * 3) : ℝ) ^ (5 * (h * (h + 1) / 2)) *
        ((2 : ℝ) ^ 14 / (3 : ℝ) ^ 10) ^ (3 * h + 3) ≤ 1 := by
      have := mul_le_mul h2 h3 (by positivity) (by norm_num); linarith
    calc 240 / (3 : ℝ) ^ 10 * (1 + ((3 : ℝ) / 2) ^ 10) * (9 / 4) ^ (2 * h) *
          ((5 / (2 * 3)) ^ (5 * (h * (h + 1) / 2)) * ((2 : ℝ) ^ 14 / (3 : ℝ) ^ 10) ^ (3 * h + 3)) *
            (1 - (2 : ℝ) ^ 14 / (3 : ℝ) ^ 10)⁻¹
        ≤ 240 * 2 ^ (3 * h) * 1 * 2 := by
          refine mul_le_mul (mul_le_mul (mul_le_mul hc h4 (by positivity) (by norm_num)) hq hq0
            (by positivity)) h1 (by positivity) (by positivity)
      _ = 480 * 2 ^ (3 * h) := by ring
  have hR : Rmaj 3 h B ≤ (DD 3 h : ℝ) * ((2 : ℝ) ^ t * (480 * 2 ^ (3 * h))) := by
    have e : Rmaj 3 h B = (DD 3 h : ℝ) * (B * F) := by
      unfold Rmaj; rw [hFdef]; simp only [Nat.cast_ofNat]; ring
    rw [e]
    exact mul_le_mul_of_nonneg_left (mul_le_mul hB hF hF0 (by positivity)) hD0
  refine hR.trans ?_
  have hX2 : (2 : ℝ) ^ (3 * h) = (2 : ℝ) ^ ((3 * h : ℕ) : ℝ) := two_pow_eq _
  have h480 : (480 : ℝ) * 32 ≤ (2 : ℝ) ^ (14 : ℝ) := by norm_num
  calc (DD 3 h : ℝ) * ((2 : ℝ) ^ t * (480 * 2 ^ (3 * h)))
      ≤ (32 * (2 : ℝ) ^ (((234 * h ^ 2 + 804 * h : ℕ) : ℝ) / 20) *
          (2 : ℝ) ^ (al * (28 * h + 60 : ℕ))) * ((2 : ℝ) ^ t * (480 * 2 ^ (3 * h))) :=
        mul_le_mul_of_nonneg_right hD (by positivity)
    _ = (480 * 32) * ((2 : ℝ) ^ (((234 * h ^ 2 + 804 * h : ℕ) : ℝ) / 20) *
          (2 : ℝ) ^ (al * (28 * h + 60 : ℕ)) * (2 : ℝ) ^ t *
            (2 : ℝ) ^ ((3 * h : ℕ) : ℝ)) := by rw [hX2]; ring
    _ ≤ (2 : ℝ) ^ (14 : ℝ) * ((2 : ℝ) ^ (((234 * h ^ 2 + 804 * h : ℕ) : ℝ) / 20) *
          (2 : ℝ) ^ (al * (28 * h + 60 : ℕ)) * (2 : ℝ) ^ t *
            (2 : ℝ) ^ ((3 * h : ℕ) : ℝ)) := by gcongr
    _ = (2 : ℝ) ^ (14 + ((234 * h ^ 2 + 804 * h : ℕ) : ℝ) / 20 + al * (28 * h + 60 : ℕ) +
          ((3 * h : ℕ) : ℝ) + t) := by
        simp only [Real.rpow_add (show (0 : ℝ) < 2 by norm_num)]
        ring

end Collatz.L3668
end

section
open Polynomial Collatz.L3663 Collatz.L3667 Collatz.L3650

namespace Collatz.L3668

theorem exponent_ok {h : ℕ} (h15 : 15 ≤ h) (T : ℝ) :
    14 + ((234 * h ^ 2 + 804 * h : ℕ) : ℝ) / 20 + al * ((28 * h + 60 : ℕ) : ℝ) +
      ((3 * h : ℕ) : ℝ) + (T + 3 - ((pp h : ℕ) : ℝ)) ≤ T + 3 := by
  have hal := al_le
  have hal1 := one_le_al
  have hh : (15 : ℝ) ≤ h := by exact_mod_cast h15
  unfold pp
  push_cast
  have h28 : al * (28 * (h : ℝ) + 60) ≤ 8 / 5 * (28 * h + 60) :=
    mul_le_mul_of_nonneg_right hal (by positivity)
  nlinarith

theorem final_contra {h M : ℕ} {C₁ : ℝ} {n : ℕ} {S : ℝ} (h15 : 15 ≤ h)
    (hbig : 2 * (|C₁| + M + 6) ≤ h) (hK : (299 / 20 : ℝ) * h ^ 2 ≤ n)
    (hS : (2 : ℝ) ^ n ≤ M * S)
    (hS2 : S ≤ (2 : ℝ) ^ ((3862 / 275 : ℝ) * h ^ 2 + C₁ * h + 5)) : False := by
  have hM : (M : ℝ) < 2 ^ M := by exact_mod_cast Nat.lt_two_pow_self
  have hMr : (M : ℝ) < (2 : ℝ) ^ (M : ℝ) := by rwa [Real.rpow_natCast]
  have h1 : (2 : ℝ) ^ (n : ℝ) ≤ (2 : ℝ) ^ ((M : ℝ) + ((3862 / 275 : ℝ) * h ^ 2 + C₁ * h + 5)) := by
    rw [Real.rpow_natCast, Real.rpow_add (by norm_num)]
    calc (2 : ℝ) ^ n ≤ M * S := hS
      _ ≤ (2 : ℝ) ^ (M : ℝ) * (2 : ℝ) ^ ((3862 / 275 : ℝ) * h ^ 2 + C₁ * h + 5) := by
          apply mul_le_mul hMr.le hS2 (by
            have : S ≥ 0 := by
              by_contra hneg
              rw [not_le] at hneg
              have : (M : ℝ) * S ≤ 0 := mul_nonpos_of_nonneg_of_nonpos (by positivity) hneg.le
              have := (hS.trans this)
              have : (0 : ℝ) < 2 ^ n := by positivity
              linarith
            exact this) (by positivity)
  have h2 := (Real.rpow_le_rpow_left_iff (by norm_num : (1 : ℝ) < 2)).1 h1
  have hh : (15 : ℝ) ≤ h := by exact_mod_cast h15
  have hbig' : 2 * (|C₁| + M + 6) ≤ (h : ℝ) := by exact_mod_cast hbig
  have hC : C₁ * h ≤ |C₁| * h := mul_le_mul_of_nonneg_right (le_abs_self _) (by positivity)
  have hM0 : (0 : ℝ) ≤ M := by positivity
  nlinarith [abs_nonneg C₁]

end Collatz.L3668
end
