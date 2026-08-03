/-
The quantitative logarithmic comparison in the filed L325 package.
-/
import Collatz.G2Divergence.L325_DivcloseEquivalencePackage.OrbitClauses

namespace Collatz

open scoped BigOperators

/-- The elementary small-parameter estimate named in the filed proof. -/
theorem divclose_sub_sq_half_ge_five_sixths {t : ℝ}
    (ht0 : 0 ≤ t) (ht : t ≤ 1 / 3) :
    (5 / 6) * t ≤ t - t ^ 2 / 2 := by
  nlinarith [sq_nonneg t]

/-- The lower half of the standard logarithmic bracket used in the filed
proof.  Mathlib's rational lower bound is slightly sharper and proves it
without an alternating-series import. -/
theorem divclose_sub_sq_half_le_log_one_add {t : ℝ} (ht0 : 0 ≤ t) :
    t - t ^ 2 / 2 ≤ Real.log (1 + t) := by
  have htden : 0 < t + 2 := by positivity
  have hcubic : 0 ≤ t ^ 2 * t := mul_nonneg (sq_nonneg t) ht0
  have hrat : t - t ^ 2 / 2 ≤ 2 * t / (t + 2) := by
    apply (le_div_iff₀ htden).2
    nlinarith
  exact hrat.trans (Real.le_log_one_add_of_nonneg ht0)

/-- Pointwise logarithmic bounds with the filed constants. -/
theorem divclose_log_factor_bounds {x : ℝ} (hx : 1 ≤ x) :
    3 * Real.log (1 + 1 / (3 * x)) ≤ 1 / x ∧
      1 / x ≤ (18 / 5) * Real.log (1 + 1 / (3 * x)) := by
  have hx0 : 0 < x := lt_of_lt_of_le zero_lt_one hx
  let t : ℝ := 1 / (3 * x)
  have ht0 : 0 ≤ t := by dsimp [t]; positivity
  have htpos : 0 < t := by dsimp [t]; positivity
  have ht13 : t ≤ 1 / 3 := by
    dsimp [t]
    apply (div_le_div_iff_of_pos_left zero_lt_one (by positivity)
      (by norm_num : (0 : ℝ) < 3)).2
    nlinarith
  have hscale : 3 * t = 1 / x := by
    dsimp [t]
    field_simp
  constructor
  · have hlog := Real.log_le_sub_one_of_pos (show 0 < 1 + t by positivity)
    change Real.log (1 + t) ≤ (1 + t) - 1 at hlog
    rw [show 1 / (3 * x) = t by rfl]
    nlinarith
  · have hquad := divclose_sub_sq_half_ge_five_sixths ht0 ht13
    have hlog : (5 / 6 : ℝ) * t ≤ Real.log (1 + t) :=
      hquad.trans (divclose_sub_sq_half_le_log_one_add ht0)
    rw [show 1 / (3 * x) = t by rfl]
    have hscaled : 1 / x = (18 / 5 : ℝ) * ((5 / 6 : ℝ) * t) := by
      rw [← hscale]
      ring
    rw [hscaled]
    gcongr

/-- Logarithm of the finite correction product is the sum of the logarithms
of its factors. -/
theorem divclose_log_P {n : ℕ} (hn : 1 ≤ n) (p : ℕ) :
    Real.log (divcloseP n p) =
      ∑ j ∈ Finset.range p,
        Real.log (1 + 1 / (3 * oddPointValue n j)) := by
  unfold divcloseP
  rw [Real.log_prod]
  intro j hj
  have hx := oddPointValue_pos hn j
  positivity

/-- Exact finite comparison from the reciprocal odd-point sum to the
correction product. -/
theorem divclose_finite_log_bounds {n : ℕ} (hn : 1 ≤ n) (p : ℕ) :
    3 * Real.log (divcloseP n p) ≤
        ∑ j ∈ Finset.range p, (oddPointValue n j)⁻¹ ∧
      (∑ j ∈ Finset.range p, (oddPointValue n j)⁻¹) ≤
        (18 / 5) * Real.log (divcloseP n p) := by
  rw [divclose_log_P hn p]
  constructor
  · rw [Finset.mul_sum]
    apply Finset.sum_le_sum
    intro j hj
    simpa [one_div] using
      (divclose_log_factor_bounds (show (1 : ℝ) ≤ oddPointValue n j by
        change (1 : ℝ) ≤ (oddPointNat n j : ℝ)
        exact_mod_cast oddPointNat_pos hn j)).1
  · rw [Finset.mul_sum]
    apply Finset.sum_le_sum
    intro j hj
    simpa [one_div] using
      (divclose_log_factor_bounds (show (1 : ℝ) ≤ oddPointValue n j by
        change (1 : ℝ) ≤ (oddPointNat n j : ℝ)
        exact_mod_cast oddPointNat_pos hn j)).2

end Collatz
