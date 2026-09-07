import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Section8.MaximumPublicGeneration

/-!
# L715 support: Section8.NormalizedSixthConductor

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/ND/PositiveDensity/ExplicitNormalizedSixthConductor.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-! Retain the EXACT two-thirds normalization only at the full-Haar
unmarking socket. The original global MIX6/variation C is unchanged. -/

namespace Collatz.L715.ND.PositiveDensity
noncomputable section

theorem explicitMixing_quadratic_normalized {C : ℝ}
    (hmix : Tao.syracFineScaleMixingAt 6 C) {m : ℕ} (hm : 1 ≤ m) :
    ndExplicitQuadraticMixingAt ((2/3:ℝ) * C / (m:ℝ)^4) m := by
  intro k hmk
  rw [unitReferenceDensity_fullL1_eq_twoThirds_oscillation hmk]
  calc
    _ ≤ (2/3:ℝ) * (C / (m:ℝ)^6) :=
      mul_le_mul_of_nonneg_left (hmix k m hm hmk) (by norm_num)
    _ = _ := by rw [div_div, ← pow_add]; ring


end
end Collatz.L715.ND.PositiveDensity
