import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Probability.FullL1
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Probability.Geom2CenteredMoment
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Probability.Geom2ListProjectivity

/-!
# L715 support: Basic.Probability.Geom2FiniteTwoEventTail

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/ND/Probability/Geom2FiniteTwoEventTail.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Finite two-event tails for Geom(2) lists

This ND-local probability leaf bounds a finite exact-length carrier that is
covered by a full-list upper event and a predecessor-prefix lower event.  It
keeps the two event charges separate, so no additional union factor appears.
-/

namespace Collatz.L715
namespace ND

open scoped BigOperators

noncomputable section


/-- Taking the first `r` entries of a length-`m` iid Geom(2) list transports
arbitrary event mass exactly to the length-`r` law. -/
theorem geom2PNatListPMF_take_event_outerMeasure_toReal
    {r m : ℕ} (hrm : r ≤ m) (A : Set (List ℕ+)) :
    ((Tao.geom2PNatListPMF m).toOuterMeasure
      ((fun bs => bs.take r) ⁻¹' A)).toReal =
    ((Tao.geom2PNatListPMF r).toOuterMeasure A).toReal := by
  rw [← Tao.geom2PNatListPMF_map_take_low_eq_of_le hrm]
  rw [PMF.toOuterMeasure_map_apply]


end
end ND
end Collatz.L715
