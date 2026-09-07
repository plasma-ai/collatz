import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Section8.ExactSeedConductor
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Section8.LogarithmicConductorRoom
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Section8.LogarithmicFrozenSeed
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Section8.OnePeriodSuccessfulRoot
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Section8.DensityFloor
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Section8.SeedToCount
import Mathlib.Analysis.SpecialFunctions.Pow.NthRootLemmas

/-!
# L715 support: Section8.OnePeriodSeedToCount

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/ND/PositiveDensity/ExplicitOnePeriodSeedToCount.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-! # The one-period successful seed on the SAME quarter mark and full count -/

namespace Collatz.L715.ND.PositiveDensity
noncomputable section

theorem explicitBackwardConductor_ge (b k n : ℕ) :
    k ≤ ndRootCoreBackwardConductor b k n := by
  induction n generalizing b with
  | zero => simp [ndRootCoreBackwardConductor]
  | succ n ih =>
    have h := ih (b + b / 100)
    simp only [ndRootCoreBackwardConductor]
    omega


@[irreducible] def explicitOnePeriodSeedRootBound (b N : ℕ) : ℕ :=
  explicitOnePeriodSuccessfulRootBound b (explicitExactSeedConductor b N)

theorem explicitOnePeriodSeedRootBound_pos (b N : ℕ) :
    0 < explicitOnePeriodSeedRootBound b N := by
  unfold explicitOnePeriodSeedRootBound
  exact explicitOnePeriodSuccessfulRootBound_pos _ _


end
end Collatz.L715.ND.PositiveDensity
