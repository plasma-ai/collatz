/-
Collatz/G0Cycles/L1053_CoprimeCycleNormInterface/Parseval.lean -- helper module of the
proof of claim L1053: Parseval for the K-th roots of unity.

Wiki claim: wiki/theory/g0_cycles/L1053_coprime_cycle_norm_interface.
-/
import Collatz.G0Cycles.L1053_CoprimeCycleNormInterface.NormValues

open Polynomial

namespace Collatz.L1053

section Parseval

variable {K : ℕ} (hK : 0 < K)
include hK

theorem sum_zeta_pow_diff {j j' : ℕ} (hj : j < K) (hj' : j' < K) :
    ∑ l ∈ Finset.range K, (zetaK K ^ j * (zetaK K)⁻¹ ^ j') ^ l = if j = j' then (K : ℂ) else 0 := by
  have hζ := zetaK_prim hK
  have hζ0 : zetaK K ≠ 0 := hζ.ne_zero hK.ne'
  by_cases h : j = j'
  · subst h
    have : zetaK K ^ j * (zetaK K)⁻¹ ^ j = 1 := by
      rw [← mul_pow, mul_inv_cancel₀ hζ0, one_pow]
    rw [this]; simp
  · simp only [h, ite_false]
    set ω := zetaK K ^ j * (zetaK K)⁻¹ ^ j' with hω
    have hω1 : ω ≠ 1 := by
      intro h1
      apply h
      have : zetaK K ^ j = zetaK K ^ j' := by
        have h2 : zetaK K ^ j = ω * zetaK K ^ j' := by
          rw [hω, mul_assoc, ← mul_pow, inv_mul_cancel₀ hζ0, one_pow, mul_one]
        rw [h2, h1, one_mul]
      exact hζ.pow_inj hj hj' this
    have hωK : ω ^ K = 1 := by
      rw [hω, mul_pow, ← pow_mul, ← pow_mul, mul_comm j, mul_comm j', pow_mul, pow_mul,
        hζ.pow_eq_one, inv_pow, hζ.pow_eq_one]
      simp
    rw [geom_sum_eq hω1, hωK]
    simp

theorem parseval (α : ℝ) (c : ℕ → ℚ) :
    ∑ l ∈ Finset.range K,
        ‖∑ j ∈ Finset.range K, (c j : ℂ) * ((α : ℂ) * zetaK K ^ l) ^ j‖ ^ 2 =
      K * ∑ j ∈ Finset.range K, (c j : ℝ) ^ 2 * α ^ (2 * j) := by
  have hζ := zetaK_prim hK
  have hnorm : ‖zetaK K‖ = 1 := hζ.norm'_eq_one hK.ne'
  have hconj : (starRingEnd ℂ) (zetaK K) = (zetaK K)⁻¹ := by
    rw [Complex.inv_eq_conj hnorm]
  apply Complex.ofReal_injective
  push_cast
  have h1 : ∀ l : ℕ, ((‖∑ j ∈ Finset.range K, (c j : ℂ) * ((α : ℂ) * zetaK K ^ l) ^ j‖ : ℝ) : ℂ) ^ 2 =
      (∑ j ∈ Finset.range K, (c j : ℂ) * ((α : ℂ) * zetaK K ^ l) ^ j) *
        ∑ j ∈ Finset.range K, (c j : ℂ) * ((α : ℂ) * (zetaK K)⁻¹ ^ l) ^ j := by
    intro l
    rw [← Complex.mul_conj', map_sum]
    congr 1
    refine Finset.sum_congr rfl fun j _ => ?_
    simp [map_mul, map_pow, hconj, Complex.conj_ofReal]
  simp_rw [h1, Finset.sum_mul_sum]
  have h2 : ∀ l j j' : ℕ,
      ((c j : ℂ) * ((α : ℂ) * zetaK K ^ l) ^ j) * ((c j' : ℂ) * ((α : ℂ) * (zetaK K)⁻¹ ^ l) ^ j') =
        ((c j : ℂ) * (c j' : ℂ) * (α : ℂ) ^ (j + j')) * (zetaK K ^ j * (zetaK K)⁻¹ ^ j') ^ l := by
    intro l j j'
    ring
  simp_rw [h2]
  rw [Finset.sum_comm]
  have h3 : ∀ j ∈ Finset.range K,
      ∑ l ∈ Finset.range K, ∑ j' ∈ Finset.range K,
          ((c j : ℂ) * (c j' : ℂ) * (α : ℂ) ^ (j + j')) * (zetaK K ^ j * (zetaK K)⁻¹ ^ j') ^ l =
        (K : ℂ) * ((c j : ℂ) ^ 2 * (α : ℂ) ^ (2 * j)) := by
    intro j hj
    rw [Finset.sum_comm]
    have h4 : ∀ j' ∈ Finset.range K,
        ∑ l ∈ Finset.range K,
          ((c j : ℂ) * (c j' : ℂ) * (α : ℂ) ^ (j + j')) * (zetaK K ^ j * (zetaK K)⁻¹ ^ j') ^ l =
        if j = j' then (K : ℂ) * ((c j : ℂ) ^ 2 * (α : ℂ) ^ (2 * j)) else 0 := by
      intro j' hj'
      rw [← Finset.mul_sum, sum_zeta_pow_diff hK (Finset.mem_range.mp hj) (Finset.mem_range.mp hj')]
      by_cases h : j = j'
      · subst h; simp only [ite_true]; ring
      · simp [h]
    rw [Finset.sum_congr rfl h4]
    simp [hj]
  rw [Finset.sum_congr rfl h3, Finset.mul_sum]

end Parseval

end Collatz.L1053
