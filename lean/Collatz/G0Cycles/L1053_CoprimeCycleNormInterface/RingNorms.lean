/-
Collatz/G0Cycles/L1053_CoprimeCycleNormInterface/RingNorms.lean -- helper module of the
proof of claim L1053: norms of elements of R.

Wiki claim: wiki/theory/g0_cycles/L1053_coprime_cycle_norm_interface.
-/
import Collatz.G0Cycles.L1053_CoprimeCycleNormInterface.NormalizeF

open Polynomial

namespace Collatz.L1053

theorem aeval_int_mem_adjoin {α : ℝ} (p : ℤ[X]) : aeval α p ∈ IntermediateField.adjoin ℚ {α} := by
  rw [← aeval_map_algebraMap ℚ]
  exact aeval_mem_adjoin _

theorem ringR_mem_adjoin {α x : ℝ} (hx : x ∈ ringR α) : x ∈ IntermediateField.adjoin ℚ {α} := by
  obtain ⟨s, p, rfl⟩ := (mem_ringR_iff α x).mp hx
  refine div_mem (aeval_int_mem_adjoin p) ?_
  exact_mod_cast pow_mem (IntermediateField.algebraMap_mem (IntermediateField.adjoin ℚ {α}) (2 : ℚ)) s

theorem isIntegral_aeval_int {K : ℕ} (hK : 0 < K) {α : ℝ} (hαK : α ^ K = 2) (p : ℤ[X]) :
    IsIntegral ℤ (aeval α p) := by
  have hα : IsIntegral ℤ α := ⟨X ^ K - C 2, monic_X_pow_sub_C _ hK.ne', by simp [hαK, map_ofNat]⟩
  exact adjoin_le_integralClosure hα (Polynomial.aeval_mem_adjoin_singleton (R := ℤ) (x := α) (p := p))

theorem normQ_ringR_dyadic {K : ℕ} (hK : 0 < K) {α : ℝ} (hαK : α ^ K = 2) {x : ℝ}
    (hx : x ∈ ringR α) : ∃ (s : ℕ) (M : ℤ), normQ α x * 2 ^ s = M := by
  obtain ⟨s, p, rfl⟩ := (mem_ringR_iff α x).mp hx
  obtain ⟨M, hM⟩ := normQ_int_of_isIntegral (aeval_int_mem_adjoin p) (isIntegral_aeval_int hK hαK p)
  refine ⟨s * K, M, ?_⟩
  have h : aeval α p / 2 ^ s = aeval α p * (((1 / 2 ^ s : ℚ)) : ℝ) := by
    push_cast; ring
  have hr : (((1 / 2 ^ s : ℚ)) : ℝ) ∈ IntermediateField.adjoin ℚ {α} :=
    IntermediateField.algebraMap_mem _ _
  rw [h, normQ_mul (aeval_int_mem_adjoin p) hr, hM, normQ_rat hK hαK]
  rw [pow_mul]
  have : ((2 : ℚ) ^ s) ^ K ≠ 0 := by positivity
  rw [div_pow, one_pow, mul_assoc, one_div, inv_mul_cancel₀ this, mul_one]

end Collatz.L1053
