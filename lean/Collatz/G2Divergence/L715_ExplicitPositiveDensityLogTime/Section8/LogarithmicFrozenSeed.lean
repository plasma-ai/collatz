import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Section8.FrozenCoreSeed
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Section8.LogarithmicVariationBudgets

/-!
# L715 support: Section8.LogarithmicFrozenSeed

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/ND/PositiveDensity/ExplicitLogarithmicFrozenSeed.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# A bounded seed at the smaller logarithmic index, with honest debit budgets

The finite quarter-conductor mark is fixed before choosing the successful
root. The core drift and TWO distinct terminal majorants are paid separately.
This does not invoke the old linear-in-envelope seed theorem at a smaller index.
-/

namespace Collatz.L715.ND.PositiveDensity
noncomputable section
namespace NDGeom2ShiftedWideSymmetricRootSideUniformFloorState


end NDGeom2ShiftedWideSymmetricRootSideUniformFloorState

@[irreducible] def explicitLogarithmicGoodMarkedStart (b C N : ℕ) : ℕ :=
  N + explicitLogarithmicTerminalStart b C 0


end
end Collatz.L715.ND.PositiveDensity
