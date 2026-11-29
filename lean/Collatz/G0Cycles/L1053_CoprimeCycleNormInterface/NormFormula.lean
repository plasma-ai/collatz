/-
Collatz/G0Cycles/L1053_CoprimeCycleNormInterface/NormFormula.lean -- helper module of the
proof of claim L1053: the norm of a polynomial expression in alpha.

Wiki claim: wiki/theory/g0_cycles/L1053_coprime_cycle_norm_interface.
-/
import Collatz.G0Cycles.L1053_CoprimeCycleNormInterface.Embeddings

open Polynomial

namespace Collatz.L1053

theorem aeval_mem_adjoin {α : ℝ} (p : ℚ[X]) : aeval α p ∈ IntermediateField.adjoin ℚ {α} := by
  have := (aeval (IntermediateField.AdjoinSimple.gen ℚ α) p).2
  convert this using 1
  simp [IntermediateField.AdjoinSimple.coe_aeval_gen_apply]

theorem normQ_of_mem {α x : ℝ} (hx : x ∈ IntermediateField.adjoin ℚ {α}) :
    normQ α x = Algebra.norm ℚ (⟨x, hx⟩ : IntermediateField.adjoin ℚ {α}) := by
  unfold normQ
  simp [hx]

theorem normQ_mul {α x y : ℝ} (hx : x ∈ IntermediateField.adjoin ℚ {α})
    (hy : y ∈ IntermediateField.adjoin ℚ {α}) : normQ α (x * y) = normQ α x * normQ α y := by
  rw [normQ_of_mem (mul_mem hx hy), normQ_of_mem hx, normQ_of_mem hy, ← map_mul]
  rfl

section Norm

variable {K : ℕ} (hK : 0 < K) {α : ℝ} (hα0 : 0 < α) (hαK : α ^ K = 2)
include hK hα0 hαK

theorem normQ_aeval (p : ℚ[X]) :
    ((normQ α (aeval α p) : ℚ) : ℂ) =
      ∏ l ∈ Finset.range K, (p.map (algebraMap ℚ ℂ)).eval (α * zetaK K ^ l) := by
  have hint := isIntegral_alpha hK hαK
  have : FiniteDimensional ℚ (IntermediateField.adjoin ℚ {α}) :=
    IntermediateField.adjoin.finiteDimensional hint
  have hmem := aeval_mem_adjoin (α := α) p
  rw [normQ_of_mem hmem]
  have h1 : (⟨aeval α p, hmem⟩ : IntermediateField.adjoin ℚ {α}) =
      aeval (IntermediateField.AdjoinSimple.gen ℚ α) p := by
    apply Subtype.ext
    simp [IntermediateField.AdjoinSimple.coe_aeval_gen_apply]
  rw [h1]
  have h2 := Algebra.norm_eq_prod_embeddings ℚ ℂ (aeval (IntermediateField.AdjoinSimple.gen ℚ α) p)
  rw [eq_ratCast] at h2
  rw [h2]
  have h3 : ∀ σ : (IntermediateField.adjoin ℚ {α}) →ₐ[ℚ] ℂ,
      σ (aeval (IntermediateField.AdjoinSimple.gen ℚ α) p) =
        (p.map (algebraMap ℚ ℂ)).eval (σ (IntermediateField.AdjoinSimple.gen ℚ α)) := by
    intro σ
    rw [← aeval_algHom_apply, aeval_def, eval₂_eq_eval_map]
  simp_rw [h3]
  exact prod_embeddings hK hα0 hαK (fun y => (p.map (algebraMap ℚ ℂ)).eval y)

theorem abs_normQ_aeval (p : ℚ[X]) :
    (((|normQ α (aeval α p)| : ℚ)) : ℝ) =
      ∏ l ∈ Finset.range K, ‖(p.map (algebraMap ℚ ℂ)).eval (α * zetaK K ^ l)‖ := by
  have h := congrArg (fun z : ℂ => ‖z‖) (normQ_aeval hK hα0 hαK p)
  simp only [norm_prod] at h
  rw [← h, ← Complex.ofReal_ratCast, Complex.norm_real, Real.norm_eq_abs, Rat.cast_abs]

omit hα0 hαK in
theorem norm_zeta_pow (l : ℕ) : ‖zetaK K ^ l‖ = 1 := by
  rw [norm_pow, (zetaK_prim hK).norm'_eq_one hK.ne', one_pow]

end Norm

end Collatz.L1053
