import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Mixing.AdjacentOneStep
import Mathlib.Algebra.BigOperators.Intervals

/-!
# L715 support: Mixing.AdjacentTelescope

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/Tao/Section6/AdjacentTelescope.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Finite Adjacent Oscillation Telescope

This leaf iterates the lossless one-step projective triangle over a finite
interval.  High-regime estimates and reciprocal-power summation remain in
separate consumers.
-/

open scoped BigOperators

namespace Collatz.L715
namespace Tao

noncomputable section

/-- Syracuse oscillation across two levels is bounded by the sum of all
adjacent oscillations between them. -/
theorem syracFineScaleOscillation_le_sum_adjacent
    {m n : ℕ} (hmn : m ≤ n) :
    syracFineScaleOscillation m n ≤
      ∑ r ∈ Finset.Ico m n,
        syracFineScaleOscillation r (r + 1) := by
  induction n, hmn using Nat.le_induction with
  | base =>
      simp
  | succ n hmn ih =>
      calc
        syracFineScaleOscillation m (n + 1) ≤
            syracFineScaleOscillation m n +
              syracFineScaleOscillation n (n + 1) :=
          syracFineScaleOscillation_succ_le_add hmn
        _ ≤ (∑ r ∈ Finset.Ico m n,
              syracFineScaleOscillation r (r + 1)) +
              syracFineScaleOscillation n (n + 1) :=
          add_le_add ih (le_refl _)
        _ = ∑ r ∈ Finset.Ico m (n + 1),
              syracFineScaleOscillation r (r + 1) := by
          rw [Finset.sum_Ico_succ_top hmn]


end

end Tao
end Collatz.L715
