/-
Collatz/G0Cycles/L1053_CoprimeCycleNormInterface/NormValues.lean -- helper module of the
proof of claim L1053: the norms of alpha and beta.

Wiki claim: wiki/theory/g0_cycles/L1053_coprime_cycle_norm_interface.
-/
import Collatz.G0Cycles.L1053_CoprimeCycleNormInterface.NormFormula

open Polynomial

namespace Collatz.L1053

section Norm

variable {K : ℕ} (hK : 0 < K) {α : ℝ} (hα0 : 0 < α) (hαK : α ^ K = 2)
include hK hα0 hαK

theorem abs_normQ_alpha : |normQ α α| = 2 := by
  have h := abs_normQ_aeval hK hα0 hαK (X : ℚ[X])
  simp only [aeval_X, Polynomial.map_X, eval_X, norm_mul, norm_zeta_pow hK, mul_one,
    Finset.prod_const, Finset.card_range] at h
  have h2 : ‖(α : ℂ)‖ = α := by
    rw [Complex.norm_real, Real.norm_eq_abs, abs_of_pos hα0]
  rw [h2, hαK] at h
  exact_mod_cast h

theorem abs_normQ_beta {A : ℕ} (hA : Nat.Coprime A K) :
    (((|normQ α (α ^ A - 3)| : ℚ)) : ℝ) = |(2 : ℝ) ^ A - 3 ^ K| := by
  have hp : α ^ A - 3 = aeval α (X ^ A - C (3 : ℚ)) := by simp
  rw [hp, abs_normQ_aeval hK hα0 hαK]
  have hprim : IsPrimitiveRoot (zetaK K ^ A) K := (zetaK_prim hK).pow_of_coprime A hA
  have hαA : ((α : ℂ) ^ A) ^ K = (2 : ℂ) ^ A := by
    rw [← pow_mul, mul_comm, pow_mul]
    have : (α : ℂ) ^ K = 2 := by exact_mod_cast hαK
    rw [this]
  have hprod := congrArg (eval (3 : ℂ)) (X_pow_sub_C_eq_prod hprim hK hαA)
  simp only [eval_sub, eval_pow, eval_X, eval_C, eval_prod] at hprod
  have h1 : ∀ l ∈ Finset.range K,
      ‖eval (↑α * zetaK K ^ l) (map (algebraMap ℚ ℂ) (X ^ A - C (3 : ℚ)))‖ =
        ‖3 - (zetaK K ^ A) ^ l * (α : ℂ) ^ A‖ := by
    intro l _
    simp only [Polynomial.map_sub, Polynomial.map_pow, Polynomial.map_X, Polynomial.map_C,
      eval_sub, eval_pow, eval_X, eval_C]
    have e : ((α : ℂ) * zetaK K ^ l) ^ A = (zetaK K ^ A) ^ l * (α : ℂ) ^ A := by
      rw [mul_pow, ← pow_mul, ← pow_mul, mul_comm A l, mul_comm]
    rw [norm_sub_rev, e]
    simp
  rw [Finset.prod_congr rfl h1, ← norm_prod, ← hprod]
  have : ‖(3 : ℂ) ^ K - (2 : ℂ) ^ A‖ = |(3 : ℝ) ^ K - 2 ^ A| := by
    have : ((3 : ℂ) ^ K - (2 : ℂ) ^ A) = (((3 : ℝ) ^ K - 2 ^ A : ℝ) : ℂ) := by push_cast; ring
    rw [this, Complex.norm_real, Real.norm_eq_abs]
  rw [this, abs_sub_comm]

end Norm

end Collatz.L1053
