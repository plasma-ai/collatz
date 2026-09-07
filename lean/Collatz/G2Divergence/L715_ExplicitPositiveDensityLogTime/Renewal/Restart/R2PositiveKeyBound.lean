import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.FirstPassage.ExpMoment
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.Restart.CanonicalExitWhite
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.Restart.FirstEntryFiberLaw
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.Restart.FirstExit
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.Restart.R2Aggregation
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.Restart.R2EndpointContraction
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.Restart.R2MasterTransport
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.Restart.R2PositiveKey

/-!
# L715 support: Renewal.Restart.R2PositiveKeyBound

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/Tao/Renewal/Lemma79R2PositiveKeyBound.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Lemma 7.9 Killed R=2 Positive-Key Bound

This proof leaf composes the positive-key source witness, a key-dependent iid
Hold master, the pointwise first-exit recurrence, and the native canonical
endpoint contraction.  Both the weighted expectation and key mass are pulled
back to the original cutoff law before countable aggregation.
-/

namespace Collatz.L715
namespace Tao

noncomputable section

open TaoSection7Lemma77

namespace TaoSection7Case3SourceStoppingRun
namespace Lemma79TailExpectation

/-- A zero-mass PMF event contributes zero to every native nonnegative
indicator-weighted expectation. -/
theorem lemma79PMFENNExpectation_indicator_eq_zero_of_mass_eq_zero
    {Omega : Type*} (mu : PMF Omega) (Event : Set Omega)
    (F : Omega -> ENNReal)
    (hmass : mu.toOuterMeasure Event = 0) :
    lemma79PMFENNExpectation mu (Event.indicator F) = 0 := by
  have hdisjoint : Disjoint mu.support Event :=
    (PMF.toOuterMeasure_apply_eq_zero_iff mu Event).1 hmass
  unfold lemma79PMFENNExpectation
  rw [ENNReal.tsum_eq_zero]
  intro omega
  by_cases hEvent : omega ∈ Event
  · have hmu : mu omega = 0 := by
      by_contra hne
      exact (Set.disjoint_left.1 hdisjoint) hne hEvent
    simp [hmu]
  · simp [Set.indicator, hEvent]


end Lemma79TailExpectation
end TaoSection7Case3SourceStoppingRun

end

end Tao
end Collatz.L715
