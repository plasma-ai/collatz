import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Section8.OnePeriodSeedToCount
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Transfer.BinaryAtomHeight

/-!
# L715 support: Section8.MaximumPublicGeneration

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/ND/PositiveDensity/ExplicitMaximumGuardPositiveDensityPair.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-! Take the maximum of the three ABSOLUTE guards, not their sum.
The marked start itself, binary density, seed and all clocks stay fixed. -/

namespace Collatz.L715.ND.PositiveDensity
noncomputable section

@[irreducible] def explicitMaximumPublicGeneration (b C N m : ℕ) : ℕ :=
  max (explicitLogarithmicGoodMarkedStart b C N)
    (max (explicitLogarithmicRoomStart m) (20 * 10 ^ 9))


end
end Collatz.L715.ND.PositiveDensity
