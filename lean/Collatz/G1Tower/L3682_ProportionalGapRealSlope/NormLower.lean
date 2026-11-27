/-
Collatz/G1Tower/L3682_ProportionalGapRealSlope/NormLower.lean -- the product
formula step: an element of `ℤ[t]` divisible by `t^n` has complex absolute values with
product at least `2^n`.
-/
import Collatz.G1Tower.L3667_ProportionalGapWeightedDescent.Proof

namespace Collatz.L3682

open Polynomial Collatz.L3663

theorem finrank_Fld : Module.finrank ℚ Fld = 20 := by
  have hf : (tPoly).Monic := monic_X_pow_sub_C (2 : ℚ) (by norm_num)
  rw [(AdjoinRoot.powerBasis (f := tPoly) (by exact hf.ne_zero)).finrank]
  simp [AdjoinRoot.powerBasis_dim, tPoly]

instance instFiniteDimensionalFldL3682 : FiniteDimensional ℚ Fld := by
  have hf : (tPoly).Monic := monic_X_pow_sub_C (2 : ℚ) (by norm_num)
  exact (AdjoinRoot.powerBasis (f := tPoly) (by exact hf.ne_zero)).finite

theorem card_emb : Fintype.card (Fld →ₐ[ℚ] ℂ) = 20 := by
  rw [AlgHom.card ℚ Fld ℂ, finrank_Fld]

theorem isIntegral_tt : IsIntegral ℤ (tt : Fld) := by
  refine ⟨X ^ 20 - C 2, monic_X_pow_sub_C (2 : ℤ) (by norm_num), ?_⟩
  simp [eval₂_sub, tt_pow_twenty]

theorem norm_emb_tt (σ : Fld →ₐ[ℚ] ℂ) : ‖σ tt‖ = (2 : ℝ) ^ ((1 : ℝ) / 20) := by
  have h20 : ‖σ tt‖ ^ 20 = 2 := by
    rw [← norm_pow, ← map_pow, tt_pow_twenty,
      show (2 : Fld) = ((2 : ℕ) : Fld) by norm_num, map_natCast]
    simp
  have h2 : ((2 : ℝ) ^ ((1 : ℝ) / 20)) ^ 20 = 2 := by
    rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num)]
    norm_num
  exact (pow_left_inj₀ (norm_nonneg _) (by positivity) (by norm_num)).1 (h20.trans h2.symm)

theorem prod_norm_emb_tt : ∏ σ : Fld →ₐ[ℚ] ℂ, ‖σ tt‖ = 2 := by
  simp only [norm_emb_tt]
  rw [Finset.prod_const, Finset.card_univ, card_emb, ← Real.rpow_natCast, ← Real.rpow_mul (by norm_num)]
  norm_num

theorem one_le_prod_norm {y : Fld} (hy : IsIntegral ℤ y) (hne : y ≠ 0) :
    1 ≤ ∏ σ : Fld →ₐ[ℚ] ℂ, ‖σ y‖ := by
  have hN := Algebra.norm_eq_prod_embeddings ℚ ℂ y
  obtain ⟨z, hz⟩ := IsIntegrallyClosed.isIntegral_iff.mp (Algebra.isIntegral_norm ℚ hy)
  have hne' : Algebra.norm ℚ y ≠ 0 := (Algebra.norm_ne_zero_iff).2 hne
  have hz0 : z ≠ 0 := by
    rintro rfl
    apply hne'
    rw [← hz]; simp
  have : ‖∏ σ : Fld →ₐ[ℚ] ℂ, σ y‖ = ∏ σ : Fld →ₐ[ℚ] ℂ, ‖σ y‖ := norm_prod _ _
  rw [← this, ← hN, ← hz]
  simp only [eq_intCast]
  have : (1 : ℝ) ≤ |(z : ℝ)| := by
    have : (1 : ℤ) ≤ |z| := Int.one_le_abs hz0
    exact_mod_cast this
  simpa using this

theorem norm_lower {x : Fld} (hx : x ≠ 0) {n : ℕ}
    (hc : ∀ i < 20, ∃ w : ℤ, coord x i = (2 : ℚ) ^ ((n + 19 - i) / 20) * w) :
    (2 : ℝ) ^ n ≤ ∏ σ : Fld →ₐ[ℚ] ℂ, ‖σ x‖ := by
  choose! w hw using hc
  set y : Fld := ∑ i ∈ Finset.range 20, (w i : Fld) * tt ^ (20 * ((n + 19 - i) / 20) + i - n) with hy
  have hxy : x = tt ^ n * y := by
    conv_lhs => rw [sum_coord x]
    rw [hy, Finset.mul_sum]
    refine Finset.sum_congr rfl fun i hi => ?_
    have hi' : i < 20 := Finset.mem_range.1 hi
    rw [hw i hi']
    have hle : n ≤ 20 * ((n + 19 - i) / 20) + i := by omega
    have : (tt : Fld) ^ n * ((w i : Fld) * tt ^ (20 * ((n + 19 - i) / 20) + i - n)) =
        (w i : Fld) * tt ^ (20 * ((n + 19 - i) / 20) + i) := by
      rw [← mul_assoc, mul_comm (tt ^ n), mul_assoc, ← pow_add]
      congr 2; omega
    rw [this, pow_add, pow_mul, tt_pow_twenty]
    simp only [map_mul, map_pow, map_ofNat, map_intCast]
    ring
  have hyne : y ≠ 0 := by
    rintro h0; apply hx; rw [hxy, h0, mul_zero]
  have hyint : IsIntegral ℤ y := by
    refine IsIntegral.sum _ fun i _ => ?_
    refine IsIntegral.mul ?_ (isIntegral_tt.pow _)
    have := isIntegral_algebraMap (R := ℤ) (A := Fld) (x := w i)
    simpa using this
  have h1 := one_le_prod_norm hyint hyne
  have h2 : ∏ σ : Fld →ₐ[ℚ] ℂ, ‖σ x‖ = (∏ σ : Fld →ₐ[ℚ] ℂ, ‖σ tt‖) ^ n *
      ∏ σ : Fld →ₐ[ℚ] ℂ, ‖σ y‖ := by
    rw [← Finset.prod_pow, ← Finset.prod_mul_distrib]
    refine Finset.prod_congr rfl fun σ _ => ?_
    rw [hxy, map_mul, map_pow, norm_mul, norm_pow]
  rw [h2, prod_norm_emb_tt]
  have : (0 : ℝ) ≤ 2 ^ n := by positivity
  nlinarith

end Collatz.L3682
