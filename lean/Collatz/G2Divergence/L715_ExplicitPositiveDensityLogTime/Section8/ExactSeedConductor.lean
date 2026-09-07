import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Section8.LogarithmicConductorRoom
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Section8.LogarithmicFrozenSeed
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Section8.DensityFloor
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Section8.SeedToCount
import Mathlib.Analysis.SpecialFunctions.Pow.NthRootLemmas

/-!
# L715 support: Section8.ExactSeedConductor

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/ND/PositiveDensity/ExplicitExactSeedConductor.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Retain the exact backward conductor in the successful seed certificate

The quarter mark is fixed before choosing the seed. This returns the stronger
bound from the producer, not a stronger assertion about an arbitrary witness
of an older weakened existential statement. All original masks are retained.
-/

namespace Collatz.L715.ND.PositiveDensity
noncomputable section

@[irreducible] def explicitExactSeedConductor (b N : ℕ) : ℕ :=
  ndRootCoreBackwardConductor b (explicitSeedFloor b N / 4) N


end
end Collatz.L715.ND.PositiveDensity
