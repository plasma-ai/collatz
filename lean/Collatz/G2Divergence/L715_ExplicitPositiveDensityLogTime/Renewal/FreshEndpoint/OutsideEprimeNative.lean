import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.FreshEndpoint.OutsideEprimeBudget

/-!
# L715 support: Renewal.FreshEndpoint.OutsideEprimeNative

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/Tao/Renewal/QEndpointFreshOutsideEprimeNative.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Canonical Outside-Eprime Native Fixed-Offset Bound

This leaf assembles the exact-threshold small and large branches of Tao's
canonical complementary estimate `(7.62)`.  The kernel constant is global,
the offset cap and its row-margin cutoff are fixed before all sample
parameters, and the canonical carrier remains countable.
-/

namespace Collatz.L715
namespace Tao

noncomputable section

open TaoSection7Lemma710

namespace TaoSection7Case3SourceStoppingRun
namespace Lemma79TailExpectation

/-- One native constant covers the total-mass small branch and the explicit
horizontal-kernel large branch. -/
noncomputable def lemma79OutsideEprimeNativeConstant
    (C32 c32 : ℝ) : ℝ :=
  30 + lemma79OutsideEprimeMassConstant C32 c32

theorem lemma79OutsideEprimeNativeConstant_nonneg
    {C32 c32 : ℝ} (hC32 : 0 ≤ C32) (hc32 : 0 < c32) :
    0 ≤ lemma79OutsideEprimeNativeConstant C32 c32 := by
  unfold lemma79OutsideEprimeNativeConstant
  exact add_nonneg (by norm_num)
    (lemma79OutsideEprimeMassConstant_nonneg hC32 hc32)

/-- Any nonnegative coefficient below the native constant can be enlarged
inside the common `X / sMin` budget. -/
theorem lemma79OutsideEprimeCoefficient_le_native
    {C32 c32 coefficient X sMin : ℝ}
    (hcoefficient :
      coefficient ≤ lemma79OutsideEprimeNativeConstant C32 c32)
    (hX : 0 ≤ X) (hsMin : 0 ≤ sMin) :
    ENNReal.ofReal (coefficient * X / sMin) ≤
      ENNReal.ofReal
        (lemma79OutsideEprimeNativeConstant C32 c32 * X / sMin) := by
  apply ENNReal.ofReal_le_ofReal
  calc
    coefficient * X / sMin = coefficient * (X / sMin) := by ring
    _ ≤ lemma79OutsideEprimeNativeConstant C32 c32 * (X / sMin) :=
      mul_le_mul_of_nonneg_right hcoefficient (div_nonneg hX hsMin)
    _ = lemma79OutsideEprimeNativeConstant C32 c32 * X / sMin := by
      ring


end Lemma79TailExpectation
end TaoSection7Case3SourceStoppingRun

end

end Tao
end Collatz.L715
