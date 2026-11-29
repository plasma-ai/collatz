/-
Collatz/G0Cycles/L1053_CoprimeCycleNormInterface/MeanInequality.lean -- helper module of the
proof of claim L1053: the arithmetic-geometric mean bound.

Wiki claim: wiki/theory/g0_cycles/L1053_coprime_cycle_norm_interface.
-/
import Collatz.G0Cycles.L1053_CoprimeCycleNormInterface.Parseval

open Polynomial

namespace Collatz.L1053

theorem amgm_sq {K : ℕ} (hK : 0 < K) (a : ℕ → ℝ) (ha : ∀ l, 0 ≤ a l) :
    ∏ l ∈ Finset.range K, a l ≤ ((∑ l ∈ Finset.range K, a l ^ 2) / K) ^ ((K : ℝ) / 2) := by
  have hKpos : (0 : ℝ) < K := by exact_mod_cast hK
  have h := Real.geom_mean_le_arith_mean (Finset.range K) (fun _ => (1 : ℝ)) (fun l => a l ^ 2)
    (fun _ _ => zero_le_one) (by simp; exact_mod_cast hK) (fun l _ => sq_nonneg _)
  simp only [Real.rpow_one, one_mul, Finset.sum_const, Finset.card_range, nsmul_eq_mul, mul_one] at h
  have hP : 0 ≤ ∏ l ∈ Finset.range K, a l := Finset.prod_nonneg fun l _ => ha l
  have hP2 : ∏ l ∈ Finset.range K, a l ^ 2 = (∏ l ∈ Finset.range K, a l) ^ 2 := by
    rw [Finset.prod_pow]
  rw [hP2] at h
  have h2 : ((∏ l ∈ Finset.range K, a l) ^ 2) ^ ((K : ℝ)⁻¹) =
      (∏ l ∈ Finset.range K, a l) ^ ((2 : ℝ) / K) := by
    rw [← Real.rpow_natCast, ← Real.rpow_mul hP]
    norm_num
    ring_nf
  rw [h2] at h
  have h3 := Real.rpow_le_rpow (Real.rpow_nonneg hP _) h (by positivity : (0 : ℝ) ≤ (K : ℝ) / 2)
  rw [← Real.rpow_mul hP] at h3
  have h4 : (2 : ℝ) / K * (K / 2) = 1 := by field_simp
  rw [h4, Real.rpow_one] at h3
  exact h3

end Collatz.L1053
