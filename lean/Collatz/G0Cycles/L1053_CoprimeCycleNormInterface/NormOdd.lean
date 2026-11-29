/-
Collatz/G0Cycles/L1053_CoprimeCycleNormInterface/NormOdd.lean -- helper module of the
proof of claim L1053: oddness of the norm of an element with odd constant coefficient.

Wiki claim: wiki/theory/g0_cycles/L1053_coprime_cycle_norm_interface.
-/
import Collatz.G0Cycles.L1053_CoprimeCycleNormInterface.OddDeterminant

open Polynomial

namespace Collatz.L1053

/-- The integer polynomial `sum_{j<K} n_j X^j`. -/
noncomputable def intPoly (K : ℕ) (n : ℕ → ℤ) : ℤ[X] :=
  ∑ j ∈ Finset.range K, C (n j) * X ^ j

theorem intPoly_coeff_zero {K : ℕ} (hK : 0 < K) (n : ℕ → ℤ) : (intPoly K n).coeff 0 = n 0 := by
  simp [intPoly, finsetSum_coeff, coeff_C_mul, coeff_X_pow, Finset.sum_ite_eq', hK]

theorem expansionInt_eq_aeval (K : ℕ) (α : ℝ) (n : ℕ → ℤ) :
    expansionInt K α n = aeval α (intPoly K n) := by
  simp [expansionInt, intPoly, map_sum]

section Norm

variable {K : ℕ} (hK : 0 < K) {α : ℝ} (hα0 : 0 < α) (hαK : α ^ K = 2)
include hK hα0 hαK

omit hα0 in
theorem normQ_odd (n : ℕ → ℤ) (hn : Odd (n 0)) :
    ∃ N : ℤ, normQ α (expansionInt K α n) = N ∧ Odd N := by
  have hint := isIntegral_alpha hK hαK
  have : FiniteDimensional ℚ (IntermediateField.adjoin ℚ {α}) :=
    IntermediateField.adjoin.finiteDimensional hint
  let pb := IntermediateField.adjoin.powerBasis hint
  have hmp : minpoly ℚ pb.gen = X ^ K - C 2 := by
    rw [IntermediateField.adjoin.powerBasis_gen, IntermediateField.minpoly_gen]
    exact minpoly_alpha hK hαK
  have hdim : pb.dim = K := by
    rw [← PowerBasis.natDegree_minpoly, hmp, natDegree_X_pow_sub_C]
  let Cz : Matrix (Fin pb.dim) (Fin pb.dim) ℤ := Matrix.of fun i j =>
    if (j : ℕ) + 1 = pb.dim then (if (i : ℕ) = 0 then 2 else 0)
    else if (i : ℕ) = j + 1 then 1 else 0
  have hM : Algebra.leftMulMatrix pb.basis pb.gen = Cz.map (Int.cast : ℤ → ℚ) := by
    have hcoef : ∀ i : Fin pb.dim, -pb.minpolyGen.coeff i =
        ((if (i : ℕ) = 0 then 2 else 0 : ℤ) : ℚ) := by
      intro i
      have hi : (i : ℕ) < K := hdim ▸ i.2
      rw [PowerBasis.minpolyGen_eq, hmp, coeff_sub, coeff_X_pow, coeff_C]
      by_cases h0 : (i : ℕ) = 0
      · simp [h0, hK.ne', hK.ne]
      · simp [h0, hi.ne]
    rw [PowerBasis.leftMulMatrix]
    ext i j
    simp only [Matrix.of_apply, Matrix.map_apply, Cz]
    by_cases h1 : (j : ℕ) + 1 = pb.dim
    · simp only [h1, ↓reduceIte]
      exact hcoef i
    · simp only [h1, ↓reduceIte]
      split_ifs <;> simp
  have hgen : pb.gen ^ pb.dim = 2 := by
    rw [hdim]
    apply Subtype.ext
    simp [pb, hαK]; rfl
  have hCn : Cz ^ pb.dim = (2 : Matrix (Fin pb.dim) (Fin pb.dim) ℤ) := by
    apply Matrix.map_injective (Int.cast_injective (α := ℚ))
    have h1 : (Cz ^ pb.dim).map (Int.cast : ℤ → ℚ) = (Cz.map (Int.cast : ℤ → ℚ)) ^ pb.dim := by
      have := map_pow (Int.castRingHom ℚ).mapMatrix Cz pb.dim
      simpa using this
    show (Cz ^ pb.dim).map (Int.cast : ℤ → ℚ) =
      (2 : Matrix (Fin pb.dim) (Fin pb.dim) ℤ).map (Int.cast : ℤ → ℚ)
    rw [h1, ← hM, ← map_pow, hgen, map_ofNat]
    ext i j
    simp only [Matrix.map_apply, Matrix.ofNat_apply]
    split_ifs <;> simp
  have hmem := aeval_mem_adjoin (α := α) ((intPoly K n).map (algebraMap ℤ ℚ))
  have hz : (⟨aeval α ((intPoly K n).map (algebraMap ℤ ℚ)), hmem⟩ : IntermediateField.adjoin ℚ {α}) =
      aeval pb.gen ((intPoly K n).map (algebraMap ℤ ℚ)) := by
    apply Subtype.ext
    simp [pb, IntermediateField.AdjoinSimple.coe_aeval_gen_apply]
  have hexp : expansionInt K α n = aeval α ((intPoly K n).map (algebraMap ℤ ℚ)) := by
    rw [aeval_map_algebraMap, expansionInt_eq_aeval]
  rw [hexp, normQ_of_mem hmem, hz, Algebra.norm_eq_matrix_det pb.basis,
    ← aeval_algHom_apply (Algebra.leftMulMatrix pb.basis), hM]
  have h3 : aeval (Cz.map (Int.cast : ℤ → ℚ)) ((intPoly K n).map (algebraMap ℤ ℚ)) =
      (aeval Cz (intPoly K n)).map (Int.cast : ℤ → ℚ) := by
    have := aeval_algHom_apply (R := ℤ) (RingHom.toIntAlgHom (Int.castRingHom ℚ).mapMatrix) Cz
      (intPoly K n)
    rw [aeval_map_algebraMap]
    simp at this
    exact this
  rw [h3]
  refine ⟨Matrix.det (aeval Cz (intPoly K n)), ?_, ?_⟩
  · have := RingHom.map_det (Int.castRingHom ℚ) (aeval Cz (intPoly K n))
    simpa using this.symm
  · exact odd_det_aeval Cz hCn _ (by rw [intPoly_coeff_zero hK]; exact hn)

end Norm

end Collatz.L1053
