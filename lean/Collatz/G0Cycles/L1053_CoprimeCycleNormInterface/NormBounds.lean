/-
Collatz/G0Cycles/L1053_CoprimeCycleNormInterface/NormBounds.lean -- helper module of the
proof of claim L1053: norm bounds in terms of the coefficients.

Wiki claim: wiki/theory/g0_cycles/L1053_coprime_cycle_norm_interface.
-/
import Collatz.G0Cycles.L1053_CoprimeCycleNormInterface.MeanInequality

open Polynomial

namespace Collatz.L1053

theorem alpha_mem_adjoin (α : ℝ) : α ∈ IntermediateField.adjoin ℚ {α} :=
  IntermediateField.mem_adjoin_simple_self ℚ α

theorem normQ_one (α : ℝ) : normQ α 1 = 1 := by
  rw [normQ_of_mem (one_mem _)]
  exact map_one (Algebra.norm ℚ)

section Norm

variable {K : ℕ} (hK : 0 < K) {α : ℝ} (hα0 : 0 < α) (hαK : α ^ K = 2)
include hK hα0 hαK

theorem abs_normQ_alpha_zpow (m : ℤ) : |normQ α (α ^ m)| = 2 ^ m := by
  have hpos : ∀ n : ℕ, |normQ α (α ^ n)| = 2 ^ n := by
    intro n
    induction n with
    | zero => simp [normQ_one]
    | succ n ih =>
      rw [pow_succ, normQ_mul (pow_mem (alpha_mem_adjoin α) n) (alpha_mem_adjoin α), abs_mul, ih,
        abs_normQ_alpha hK hα0 hαK, pow_succ]
  rcases Int.eq_nat_or_neg m with ⟨n, rfl | rfl⟩
  · simpa using hpos n
  · have h1 : normQ α (α ^ (-(n : ℤ))) * normQ α (α ^ n) = 1 := by
      rw [← normQ_mul (zpow_mem (alpha_mem_adjoin α) _) (pow_mem (alpha_mem_adjoin α) n),
        ← normQ_one α]
      congr 1
      rw [← zpow_natCast, ← zpow_add₀ hα0.ne']; simp
    have h2 := congrArg abs h1
    rw [abs_mul, hpos n, abs_one] at h2
    rw [zpow_neg (2 : ℚ) (n : ℤ), zpow_natCast]
    exact eq_inv_of_mul_eq_one_left h2

theorem abs_normQ_zpow_mul {x : ℝ} (hx : x ∈ IntermediateField.adjoin ℚ {α}) (m : ℤ) :
    |normQ α (α ^ m * x)| = 2 ^ m * |normQ α x| := by
  rw [normQ_mul (zpow_mem (alpha_mem_adjoin α) m) hx, abs_mul, abs_normQ_alpha_zpow hK hα0 hαK]

theorem abs_normQ_le (c : ℕ → ℚ) :
    (((|normQ α (expansion K α c)| : ℚ)) : ℝ) ≤
      (∑ j ∈ Finset.range K, (c j : ℝ) ^ 2 * α ^ (2 * j)) ^ ((K : ℝ) / 2) := by
  rw [expansion_eq_aeval, abs_normQ_aeval hK hα0 hαK]
  have heval : ∀ l : ℕ, eval ((α : ℂ) * zetaK K ^ l) ((expPoly K c).map (algebraMap ℚ ℂ)) =
      ∑ j ∈ Finset.range K, (c j : ℂ) * ((α : ℂ) * zetaK K ^ l) ^ j := by
    intro l
    simp [expPoly, Polynomial.map_sum, eval_finsetSum]
  simp_rw [heval]
  have h := amgm_sq hK (fun l => ‖∑ j ∈ Finset.range K, (c j : ℂ) * ((α : ℂ) * zetaK K ^ l) ^ j‖)
    (fun l => norm_nonneg _)
  rw [parseval hK α c] at h
  have hKpos : (K : ℝ) ≠ 0 := by exact_mod_cast hK.ne'
  rwa [mul_div_cancel_left₀ _ hKpos] at h

end Norm

end Collatz.L1053
