import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Mixing.AdjacentTelescope
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Mixing.HighRegimeMixing
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Mixing.InversePowerTail

/-!
# L715 support: Mixing.HighRegimeAllScale

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/Tao/Section6/HighRegimeAllScale.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# High-Regime To Large-Scale Mixing

This leaf combines adjacent high-regime estimates with the finite telescope
and shifted inverse-power tail.  It stops at the eventual large-lower-scale
bound, before the global small-scale fallback and Proposition 1.14 packaging.
-/

open scoped BigOperators

namespace Collatz.L715
namespace Tao

noncomputable section

/-- Coefficient-one adjacent inverse-power estimates sum to the corresponding
lower-scale inverse-power estimate. -/
theorem syracFineScaleOscillation_le_of_adjacent_inverse_power
    {A m n : ℕ} {C : ℝ}
    (hA : 0 < A) (hC : 0 ≤ C) (hm : 1 ≤ m) (hmn : m ≤ n)
    (hadj : ∀ r ∈ Finset.Ico m n,
      syracFineScaleOscillation r (r + 1) ≤
        C / (((r + 1 : ℕ) : ℝ) ^ (A + 1))) :
    syracFineScaleOscillation m n ≤ C / (m : ℝ) ^ A := by
  calc
    syracFineScaleOscillation m n ≤
        ∑ r ∈ Finset.Ico m n,
          syracFineScaleOscillation r (r + 1) :=
      syracFineScaleOscillation_le_sum_adjacent hmn
    _ ≤ ∑ r ∈ Finset.Ico m n,
        C / (((r + 1 : ℕ) : ℝ) ^ (A + 1)) := by
      exact Finset.sum_le_sum hadj
    _ = C * (∑ r ∈ Finset.Ico m n,
        1 / (((r + 1 : ℕ) : ℝ) ^ (A + 1))) := by
      rw [Finset.mul_sum]
      apply Finset.sum_congr rfl
      intro r hr
      ring
    _ ≤ C * (1 / (m : ℝ) ^ A) :=
      mul_le_mul_of_nonneg_left
        (sum_Ico_one_div_succ_pow_le hA hm hmn) hC
    _ = C / (m : ℝ) ^ A := by ring


end

end Tao
end Collatz.L715
