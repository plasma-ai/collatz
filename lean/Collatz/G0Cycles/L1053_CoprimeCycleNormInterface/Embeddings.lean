/-
Collatz/G0Cycles/L1053_CoprimeCycleNormInterface/Embeddings.lean -- helper module of the
proof of claim L1053: products over the embeddings of Q(alpha) into C.

Wiki claim: wiki/theory/g0_cycles/L1053_coprime_cycle_norm_interface.
-/
import Collatz.G0Cycles.L1053_CoprimeCycleNormInterface.Expansion

open Polynomial

namespace Collatz.L1053

/-- The primitive `K`-th root of unity `exp(2 pi i / K)`. -/
noncomputable def zetaK (K : ℕ) : ℂ := Complex.exp (2 * Real.pi * Complex.I / K)

theorem zetaK_prim {K : ℕ} (hK : 0 < K) : IsPrimitiveRoot (zetaK K) K :=
  Complex.isPrimitiveRoot_exp K hK.ne'

section Norm

variable {K : ℕ} (hK : 0 < K) {α : ℝ} (hα0 : 0 < α) (hαK : α ^ K = 2)
include hK hα0 hαK

omit hα0 in
theorem isIntegral_alpha : IsIntegral ℚ α := by
  refine ⟨X ^ K - C 2, monic_X_pow_sub_C _ hK.ne', ?_⟩
  simp [hαK]

theorem prod_embeddings [FiniteDimensional ℚ (IntermediateField.adjoin ℚ {α})] (g : ℂ → ℂ) :
    ∏ σ : (IntermediateField.adjoin ℚ {α}) →ₐ[ℚ] ℂ,
        g (σ (IntermediateField.AdjoinSimple.gen ℚ α)) =
      ∏ l ∈ Finset.range K, g (α * zetaK K ^ l) := by
  have hint := isIntegral_alpha hK hαK
  have : NeZero K := ⟨hK.ne'⟩
  let pb := IntermediateField.adjoin.powerBasis hint
  have hmp : minpoly ℚ pb.gen = X ^ K - C 2 := by
    rw [IntermediateField.adjoin.powerBasis_gen, IntermediateField.minpoly_gen]
    exact minpoly_alpha hK hαK
  have hroot : ∀ l : ℕ, aeval (α * zetaK K ^ l : ℂ) (minpoly ℚ pb.gen) = 0 := by
    intro l
    rw [hmp]
    have h1 : ((zetaK K) ^ l) ^ K = 1 := by
      rw [← pow_mul, mul_comm, pow_mul, (zetaK_prim hK).pow_eq_one, one_pow]
    have h2 : (α : ℂ) ^ K = 2 := by exact_mod_cast hαK
    simp [mul_pow, h1, h2]
  let ε : Fin K → ((IntermediateField.adjoin ℚ {α}) →ₐ[ℚ] ℂ) :=
    fun l => pb.lift (α * zetaK K ^ (l : ℕ)) (hroot l)
  have hε : ∀ l : Fin K, ε l pb.gen = α * zetaK K ^ (l : ℕ) := fun l => by
    simp [ε]
  have hα0' : (α : ℂ) ≠ 0 := by exact_mod_cast hα0.ne'
  have hbij : Function.Bijective ε := by
    constructor
    · intro l l' h
      have := congrArg (fun σ => σ pb.gen) h
      simp only [hε] at this
      have h3 : zetaK K ^ (l : ℕ) = zetaK K ^ (l' : ℕ) := mul_left_cancel₀ hα0' this
      exact Fin.ext ((zetaK_prim hK).pow_inj l.2 l'.2 h3)
    · intro σ
      have h1 : (σ pb.gen) ^ K = 2 := by
        have : (pb.gen) ^ K = 2 := by
          apply Subtype.ext
          simp [pb, hαK]; rfl
        rw [← map_pow, this]; simp [map_ofNat]
      have h2 : (σ pb.gen / α) ^ K = 1 := by
        rw [div_pow, h1]
        have : (α : ℂ) ^ K = 2 := by exact_mod_cast hαK
        rw [this]; exact div_self (by norm_num)
      obtain ⟨l, hl, hl'⟩ := (zetaK_prim hK).eq_pow_of_pow_eq_one h2
      refine ⟨⟨l, hl⟩, ?_⟩
      apply pb.algHom_ext
      rw [hε]
      rw [hl']; field_simp
  have := Fintype.prod_bijective ε hbij (fun l => g (α * zetaK K ^ (l : ℕ)))
    (fun σ => g (σ pb.gen)) (fun l => by simp only [hε])
  rw [← Fin.prod_univ_eq_prod_range (fun l => g (α * zetaK K ^ l)) K]
  exact this.symm

end Norm

end Collatz.L1053
