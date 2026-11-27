/-
Collatz/G1Tower/L3682_ProportionalGapRealSlope/Product.lean -- the product-formula
estimate (fifth part of claim L3682): the dyadic divisibility of `D C_U` against the product of
its archimedean values.
-/
import Collatz.G1Tower.L3682_ProportionalGapRealSlope.Arch
import Collatz.G1Tower.L3682_ProportionalGapRealSlope.Dyadic2

namespace Collatz.L3682

open Polynomial Collatz.L3663 Collatz.L3667 Collatz.L3650

variable {a : ℕ}

/-- The multiplicative slope of the archimedean majorant, per unit of `‖u‖_1`. -/
noncomputable def cOne (a h : ℕ) : ℝ :=
  1 / (a : ℝ) ^ 10 * ((1 + bb a) * (2 * (9 / 4 : ℝ) ^ (2 * h)) *
    (tnorm (rr a) ^ (5 * (h * (h + 1) / 2)) * (2 ^ 14 / (a : ℝ) ^ 10) ^ (3 * h + 3)) *
      (1 - 2 ^ 14 / (a : ℝ) ^ 10)⁻¹)

theorem logb_tnorm_rr (ha3 : 3 ≤ a) : Real.logb 2 (tnorm (rr a)) = 13 / 10 - Real.logb 2 a := by
  have h3 : (0 : ℝ) < a := by exact_mod_cast (by omega : 0 < a)
  rw [tnorm_rr ha3, Real.logb_div (by have := tv_pos; positivity) h3.ne', Real.logb_pow]
  have : Real.logb 2 tv = 1 / 20 := by
    unfold tv; rw [Real.logb_rpow (by norm_num) (by norm_num)]
  rw [this]; push_cast; ring

theorem logb_cOne (ha3 : 3 ≤ a) (h : ℕ) :
    Real.logb 2 (cOne a h) ≤ -(10 * Real.logb 2 a) + Real.logb 2 (1 + bb a) + 1 +
      2 * h * Real.logb 2 (9 / 4) + 5 / 2 * ((h : ℝ) ^ 2 + h) * (13 / 10 - Real.logb 2 a) +
        Real.logb 2 (3 / 2) := by
  have h3 : (3 : ℝ) ≤ a := by exact_mod_cast ha3
  have ha0 : (0 : ℝ) < a := by linarith
  have hb := bb_pos ha3
  have hr : 0 < tnorm (rr a) := by
    rw [tnorm_rr ha3]; have := tv_pos; positivity
  have hz0 := zplus_pos a ha3
  have hz1 : 2 ^ 14 / (a : ℝ) ^ 10 ≤ 1 / 3 := zplus_le ha3
  set z : ℝ := 2 ^ 14 / (a : ℝ) ^ 10 with hz
  have h1z : 0 < 1 - z := by linarith
  have e : cOne a h = ((a : ℝ) ^ 10)⁻¹ * ((1 + bb a) * (2 * ((9 / 4 : ℝ) ^ (2 * h) *
      (tnorm (rr a) ^ (5 * (h * (h + 1) / 2)) * (z ^ (3 * h + 3) * (1 - z)⁻¹))))) := by
    unfold cOne; rw [← hz]; ring
  have hN : ((5 * (h * (h + 1) / 2) : ℕ) : ℝ) = 5 / 2 * ((h : ℝ) ^ 2 + h) := by
    have : 2 * (h * (h + 1) / 2) = h * (h + 1) := Nat.two_mul_div_two_of_even (Nat.even_mul_succ_self h)
    have h2 : ((2 * (h * (h + 1) / 2) : ℕ) : ℝ) = (h : ℝ) * (h + 1) := by
      rw [this]; push_cast; ring
    push_cast at h2 ⊢
    nlinarith
  have hlz : Real.logb 2 z ≤ 0 := Real.logb_nonpos (by norm_num) hz0.le (by linarith)
  have hl1z : -Real.logb 2 (1 - z) ≤ Real.logb 2 (3 / 2) := by
    have : Real.logb 2 (2 / 3) ≤ Real.logb 2 (1 - z) :=
      Real.logb_le_logb_of_le (by norm_num) (by norm_num) (by linarith)
    have e2 : Real.logb 2 (2 / 3 : ℝ) = -Real.logb 2 (3 / 2) := by
      rw [← Real.logb_inv]; norm_num
    linarith
  rw [e, Real.logb_mul (by positivity) (by positivity), Real.logb_mul (by positivity) (by positivity),
    Real.logb_mul (by positivity) (by positivity), Real.logb_mul (by positivity) (by positivity),
    Real.logb_mul (by positivity) (by positivity), Real.logb_mul (by positivity) (by positivity),
    Real.logb_inv, Real.logb_pow, Real.logb_pow, Real.logb_pow, Real.logb_pow, Real.logb_inv,
    logb_tnorm_rr ha3, hN]
  have hlogb2 : Real.logb 2 (2 : ℝ) = 1 := Real.logb_self_eq_one (by norm_num)
  rw [hlogb2]
  have h3z : ((3 * h + 3 : ℕ) : ℝ) * Real.logb 2 z ≤ 0 :=
    mul_nonpos_of_nonneg_of_nonpos (by positivity) hlz
  push_cast at h3z ⊢
  linarith

theorem product_bound (ha : Odd a) (ha3 : 3 ≤ a) {η : ℤ} (hη : η = 1 ∨ η = -1) {h : ℕ}
    (hh : 1 ≤ h) (x : Fin 3 × Fin 20 → ℤ) (hA : AU a h (mm h) (uPoly x) = 0)
    (hC : CU a η h (mm h) (uPoly x) ≠ 0) :
    (2 : ℝ) ^ (nn h) ≤ ((DD a h : ℝ) * (cOne a h * oneNorm x)) ^ 20 := by
  have hz0 := zplus_pos a ha3
  have hz1 : 2 ^ 14 / (a : ℝ) ^ 10 < 1 := (zplus_le ha3).trans_lt (by norm_num)
  set X : Fld := algebraMap ℚ Fld (DD a h : ℚ) * CU a η h (mm h) (uPoly x) with hX
  have hDpos : (DD a h : ℚ) ≠ 0 := by
    have : 0 < DD a h := by
      unfold DD
      have : 0 < a := by omega
      positivity
    exact_mod_cast this.ne'
  have hXne : X ≠ 0 := mul_ne_zero ((_root_.map_ne_zero _).2 hDpos) hC
  have hdiv : ∀ i < 20, ∃ w : ℤ, coord X i = (2 : ℚ) ^ ((nn h + 19 - i) / 20) * w := by
    intro i hi
    rw [hX, coord_smul]
    exact DC_divisible ha hη hh x hA i hi
  have h1 := norm_lower hXne hdiv
  refine h1.trans ?_
  have hb : ∀ σ : Fld →ₐ[ℚ] ℂ, ‖σ X‖ ≤ (DD a h : ℝ) * (cOne a h * oneNorm x) := by
    intro σ
    rw [hX, map_mul, norm_mul]
    have hD : ‖σ (algebraMap ℚ Fld (DD a h : ℚ))‖ = (DD a h : ℝ) := by
      rw [AlgHom.commutes]; simp
    rw [hD]
    refine mul_le_mul_of_nonneg_left ?_ (by positivity)
    have := emb_bound ha ha3 hη x hA σ (rP := tnorm (rr a)) (zP := 2 ^ 14 / (a : ℝ) ^ 10)
      le_rfl (tnorm_rr_le_one ha3) (tnorm_zSrc_le ha3) hz1
    refine this.trans (le_of_eq ?_)
    unfold cOne; ring
  have hprod : ∏ σ : Fld →ₐ[ℚ] ℂ, ‖σ X‖ ≤ ∏ σ : Fld →ₐ[ℚ] ℂ, ((DD a h : ℝ) * (cOne a h * oneNorm x)) :=
    Finset.prod_le_prod₀ (fun σ _ => norm_nonneg _) fun σ _ => hb σ
  rw [Finset.prod_const, Finset.card_univ, card_emb] at hprod
  exact hprod

end Collatz.L3682
