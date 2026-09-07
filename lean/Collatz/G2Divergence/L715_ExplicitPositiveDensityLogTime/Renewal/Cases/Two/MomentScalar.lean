import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.Cases.Boundary
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.Cases.One.Scalar

/-!
# L715 support: Renewal.Cases.Two.MomentScalar

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/Tao/Renewal/Prop78Case2MomentScalar.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Proposition 7.8 Case 2 Moment Absorption

This leaf proves that the exact Geom(4) MGF accumulated over a near-top
first-passage horizon is eventually at most `1 + epsilon^3 / 8`.
-/

open scoped BigOperators Topology

namespace Collatz.L715
namespace Tao

noncomputable section

private theorem one_sub_inv_le_exp_two_mul_case2
    {x : ℝ} (hx : 0 ≤ x) (hxhalf : 2 * x ≤ 1) :
    (1 - x)⁻¹ ≤ Real.exp (2 * x) := by
  have hden : 0 < 1 - x := by linarith
  calc
    (1 - x)⁻¹ ≤ 1 + 2 * x := (inv_le_iff_one_le_mul₀ hden).2 (by
      nlinarith [mul_nonneg hx (by linarith : 0 ≤ 1 - 2 * x)])
    _ = 2 * x + 1 := by ring
    _ ≤ Real.exp (2 * x) := Real.add_one_le_exp (2 * x)

/-- At a sufficiently small nonnegative rate, the Geom(4) MGF is bounded by
one exponential with a fixed absolute slope. -/
theorem taoSection7Geom4ExpMoment_le_exp_eight_mul
    {t : ℝ} (ht0 : 0 ≤ t) (htsmall : 8 * t ≤ 1) :
    3 * Real.exp t < 4 ∧
      taoSection7Geom4ExpMoment t ≤ Real.exp (8 * t) := by
  have ht1 : t < 1 := by linarith
  have hden1 : 0 < 1 - t := by linarith
  have hexpInv : Real.exp t ≤ (1 - t)⁻¹ := by
    simpa [one_div] using
      Real.exp_bound_div_one_sub_of_interval ht0 ht1
  have hinv87 : (1 - t)⁻¹ ≤ (8 / 7 : ℝ) := by
    rw [inv_le_iff_one_le_mul₀ hden1]
    nlinarith
  have hadm : 3 * Real.exp t < 4 := by
    nlinarith [hexpInv.trans hinv87]
  have hdenM : 0 < 4 - 3 * Real.exp t := by linarith
  have hden4 : 0 < 1 - 4 * t := by linarith
  have hprod : Real.exp t * (1 - t) ≤ 1 := by
    calc
      Real.exp t * (1 - t) ≤ (1 - t)⁻¹ * (1 - t) := by
        exact mul_le_mul_of_nonneg_right hexpInv hden1.le
      _ = 1 := by field_simp
  have hmgfInv :
      taoSection7Geom4ExpMoment t ≤ (1 - 4 * t)⁻¹ := by
    rw [taoSection7Geom4ExpMoment_eq hadm]
    rw [show (1 - 4 * t)⁻¹ = 1 / (1 - 4 * t) by
      rw [one_div]]
    rw [div_le_div_iff₀ hdenM hden4]
    nlinarith
  have hinvExp : (1 - 4 * t)⁻¹ ≤ Real.exp (8 * t) := by
    simpa only [show 2 * (4 * t) = 8 * t by ring] using
      one_sub_inv_le_exp_two_mul_case2
        (show 0 ≤ 4 * t by positivity) (by nlinarith)
  exact ⟨hadm, hmgfInv.trans hinvExp⟩


end

end Tao
end Collatz.L715
