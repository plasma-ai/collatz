import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Fourier.OscillationAlgebra

/-!
# L715 support: Mixing.GlobalOscillationBound

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/Tao/Section6/GlobalOscillationBound.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Global Syracuse Oscillation Bound

This leaf bounds the complete Syracuse oscillation directly by twice its unit
mass.  It does not telescope this fallback or perform small-scale absorption.
-/

open scoped BigOperators
open scoped ZMod

namespace Collatz.L715
namespace Tao

noncomputable section

/-- Syracuse fine-scale oscillation is at most two, uniformly in both scales
whenever the lower scale projects from the upper scale. -/
theorem syracFineScaleOscillation_le_two
    {m n : ℕ} (hmn : m ≤ n) :
    syracFineScaleOscillation m n ≤ 2 := by
  have hmass :
      (∑ y : ZMod (3 ^ n), |syracPMFMassVector n y|) = 1 := by
    classical
    calc
      (∑ y : ZMod (3 ^ n), |syracPMFMassVector n y|) =
          ∑ y : ZMod (3 ^ n), (syracPMF n y).toReal := by
        apply Finset.sum_congr rfl
        intro y hy
        rw [syracPMFMassVector,
          abs_of_nonneg ENNReal.toReal_nonneg]
      _ = 1 := pmf_sum_toReal (syracPMF n)
  calc
    syracFineScaleOscillation m n =
        taoZModPowOscillation m n (syracPMFMassVector n) := rfl
    _ ≤ 2 * ∑ y : ZMod (3 ^ n), |syracPMFMassVector n y| :=
      taoZModPowOscillation_le_two_mul_sum_abs hmn _
    _ = 2 := by rw [hmass, mul_one]


end

end Tao
end Collatz.L715
