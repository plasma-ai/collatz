/-
Collatz/G0Cycles/L1053_CoprimeCycleNormInterface/RingExpansion.lean -- helper module of the
proof of claim L1053: expansions of elements of R and norms of rational scalars.

Wiki claim: wiki/theory/g0_cycles/L1053_coprime_cycle_norm_interface.
-/
import Collatz.G0Cycles.L1053_CoprimeCycleNormInterface.RingMembership

open Polynomial

namespace Collatz.L1053

section R

variable {K : ℕ} (hK : 0 < K) {α : ℝ} (hαK : α ^ K = 2)
include hK hαK

theorem exists_expansionInt_of_aeval (p : ℤ[X]) : ∃ n : ℕ → ℤ, aeval α p = expansionInt K α n := by
  have hmon : (X ^ K - C (2 : ℤ)).Monic := monic_X_pow_sub_C _ hK.ne'
  have hq : aeval α (X ^ K - C (2 : ℤ)) = 0 := by simp [hαK, map_ofNat]
  have hdeg : (p %ₘ (X ^ K - C (2 : ℤ))).natDegree < K := by
    by_cases hr : p %ₘ (X ^ K - C (2 : ℤ)) = 0
    · rw [hr]; simpa using hK
    · have := degree_modByMonic_lt p hmon
      rw [degree_X_pow_sub_C hK] at this
      exact (natDegree_lt_iff_degree_lt hr).mpr this
  refine ⟨fun i => (p %ₘ (X ^ K - C (2 : ℤ))).coeff i, ?_⟩
  have h1 : aeval α p = aeval α (p %ₘ (X ^ K - C (2 : ℤ))) := by
    conv_lhs => rw [← modByMonic_add_div p (X ^ K - C (2 : ℤ))]
    rw [map_add, map_mul, hq, zero_mul, add_zero]
  rw [h1, expansionInt_eq_aeval]
  congr 1
  rw [intPoly]
  conv_lhs => rw [(p %ₘ (X ^ K - C (2 : ℤ))).as_sum_range' K hdeg]
  exact Finset.sum_congr rfl fun i _ => (C_mul_X_pow_eq_monomial).symm

theorem ringR_expansion {x : ℝ} (hx : x ∈ ringR α) :
    ∃ (s : ℕ) (n : ℕ → ℤ), x = expansionInt K α n / 2 ^ s := by
  obtain ⟨s, p, rfl⟩ := (mem_ringR_iff α x).mp hx
  obtain ⟨n, hn⟩ := exists_expansionInt_of_aeval hK hαK p
  exact ⟨s, n, by rw [hn]⟩

theorem normQ_rat (q : ℚ) : normQ α (q : ℝ) = q ^ K := by
  have hint := isIntegral_alpha hK hαK
  have : FiniteDimensional ℚ (IntermediateField.adjoin ℚ {α}) :=
    IntermediateField.adjoin.finiteDimensional hint
  have hmem : (q : ℝ) ∈ IntermediateField.adjoin ℚ {α} := IntermediateField.algebraMap_mem _ q
  rw [normQ_of_mem hmem]
  have : (⟨(q : ℝ), hmem⟩ : IntermediateField.adjoin ℚ {α}) =
      algebraMap ℚ (IntermediateField.adjoin ℚ {α}) q := by
    apply Subtype.ext; simp
  rw [this, Algebra.norm_algebraMap, IntermediateField.adjoin.finrank hint,
    minpoly_alpha hK hαK, natDegree_X_pow_sub_C]

omit hK hαK in
theorem normQ_int_of_isIntegral {x : ℝ} (hx : x ∈ IntermediateField.adjoin ℚ {α})
    (hint : IsIntegral ℤ x) : ∃ N : ℤ, normQ α x = N := by
  rw [normQ_of_mem hx]
  have hy : IsIntegral ℤ (⟨x, hx⟩ : IntermediateField.adjoin ℚ {α}) := by
    rw [← isIntegral_algHom_iff (RingHom.toIntAlgHom (IntermediateField.adjoin ℚ {α}).val.toRingHom)
      Subtype.val_injective]
    simpa using hint
  have h2 := Algebra.isIntegral_norm (K := ℚ) (R := ℤ) hy
  obtain ⟨N, hN⟩ := IsIntegrallyClosed.isIntegral_iff.mp h2
  exact ⟨N, by simpa using hN.symm⟩

end R

end Collatz.L1053
