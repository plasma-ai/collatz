import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Section8.NumericalPrimitiveDecay
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Section8.Mixing.Mixing

/-!
# L715 support: Section8.NumericalSyracuseMixing

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/ND/PositiveDensity/ExplicitNumericalSyracuseMixing.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# A closed numerical all-scale Syracuse mixing coefficient

All coefficients are natural arithmetic expressions. The large primitive
coefficient is instantiated only after the parameterized cast proof.
-/

namespace Collatz.L715.ND.PositiveDensity
open Tao
noncomputable section

@[irreducible] def explicitSection6MixingCoefficientAt (C : ℕ) : ℕ :=
  2 * (C * 20 ^ 6409) + 2 + 2 ^ 481

private theorem coefficient_cast (C B W : ℕ) :
    ((2 * (C * 20 ^ B) + 2 + 2 ^ W : ℕ) : ℝ) =
      2 * ((C : ℝ) * 20 ^ B) + 2 + 2 ^ W := by
  push_cast
  rfl


theorem explicitSection6_mixing_nat (C : ℕ)
    (hdecay : syracPMFPrimitivePolynomialDecayAt 6409 (C : ℝ)) :
    syracFineScaleMixingAt 6 (explicitSection6MixingCoefficientAt C : ℝ) := by
  have h := explicitSection6_mixing hdecay (Nat.cast_nonneg C)
  delta explicitSection6MixingCoefficientAt
  exact (congrArg (syracFineScaleMixingAt 6) (coefficient_cast C 6409 481)).mpr h

@[irreducible] def explicitSyracuseMixingCoefficient : ℕ :=
  explicitSection6MixingCoefficientAt explicitRenewalPrimitiveCoefficient


theorem explicitSyracuseMixing_six :
    syracFineScaleMixingAt 6 (explicitSyracuseMixingCoefficient : ℝ) := by
  delta explicitSyracuseMixingCoefficient
  exact explicitSection6_mixing_nat _ explicitRenewal_numericalPrimitiveDecay

end
end Collatz.L715.ND.PositiveDensity
