import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Transfer.RegenerativeState
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Transfer.RootSide.BoundedOvershootPhysicalIncidence

/-!
# L715 support: Transfer.RootSide.CapSchedule

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/ND/PositiveDensity/Geom2ShiftedWideSymmetricRootSideHistoryInjectivity.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Cap-schedule tail

This retained excerpt defines `ndGeom2RootSideCapTail`, which drops the
first entry of a cap schedule, and its evaluation equation. The upstream
all-depth history-injectivity construction is not included in this module.
-/

namespace Collatz.L715
namespace ND
namespace PositiveDensity

noncomputable section

/-! ## Cap-schedule tail -/

/-- Drop the first entry of a cap schedule. -/
def ndGeom2RootSideCapTail (cap : ℕ → ℕ) : ℕ → ℕ :=
  fun n => cap (n + 1)

@[simp] theorem ndGeom2RootSideCapTail_apply (cap : ℕ → ℕ) (n : ℕ) :
    ndGeom2RootSideCapTail cap n = cap (n + 1) :=
  rfl











end

end PositiveDensity
end ND
end Collatz.L715
