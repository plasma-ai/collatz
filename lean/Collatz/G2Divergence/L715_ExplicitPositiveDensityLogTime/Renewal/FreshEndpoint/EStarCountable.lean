import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.FirstPassage.Tails
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.Holds.ListVerticalTail
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.Cases.Three.BaseKcutFiniteSum
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.FreshEndpoint.EStarEprime
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.FreshEndpoint.EStarMass
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.FreshEndpoint.EprimeHorizontalTail
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.FreshEndpoint.EprimeMarginalMass
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.FreshEndpoint.EprimeMasterWidth
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.FreshEndpoint.OutsideEprimeNative

/-!
# L715 support: Renewal.FreshEndpoint.EStarCountable

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/Tao/Renewal/QEndpointFreshEStarCountable.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Canonical Countable EStar Budget

This leaf sums the scheduled fixed-offset Lemma 7.10 bounds over the exact
inclusive survival envelope.  The scalar absorption uses no probability
carrier, and the event theorem stays on the canonical countable
endpoint/fresh law.

The survival-envelope union is sufficient for the stored stopping trace; it
is not asserted to equal Tao's larger printed union through every admissible
offset.
-/

namespace Collatz.L715
namespace Tao

open scoped BigOperators

noncomputable section

/-- The separated polynomial and exponential row estimates imply the final
scalar budget directly, without passing through a finite probability-space
packet. -/
theorem TaoSection7Case3BaseKcutFiniteSumAbsorptionInputs.sum_canonicalTerms_le
    {allowed : Finset ℕ}
    {Aweight base Kcut : ℕ}
    {constants : TaoSection7Lemma710Constants}
    (h :
      TaoSection7Case3BaseKcutFiniteSumAbsorptionInputs
        allowed Aweight base Kcut constants) :
    allowed.sum
        (fun p =>
          taoSection7Case3BaseKcutPolynomialBudgetTerm
              constants Aweight base Kcut p +
            taoSection7Case3BaseKcutExponentialBudgetTerm
              constants Aweight p) ≤
      (Aweight : ℝ) ^ 2 / ((4 : ℝ) ^ Kcut) := by
  rw [Finset.sum_add_distrib]
  exact
    (add_le_add h.polynomial_sum_le h.exponential_sum_le).trans
      h.scalar_tail_budget

open TaoSection7Lemma77
open TaoSection7Lemma710

namespace TaoSection7Case3SourceStoppingRun
namespace Lemma79TailExpectation

/-- The fixed-offset budget from the canonical probability theorem is
definitionally the sum of the existing base-`Kcut` scalar row terms. -/
theorem lemma79FixedOffsetBudget_eq_baseKcutTerms
    (constants : TaoSection7Lemma710Constants)
    (Aweight base Kcut p : ℕ) :
    constants.C710 * lemma79OutsideEprimeScale Aweight p /
          taoSection7Case3LargeTriangleBoundWithBase
            (base : ℝ) Kcut p +
        constants.C710 * Real.exp
          (-(constants.c710 * lemma79OutsideEprimeScale Aweight p)) =
      taoSection7Case3BaseKcutPolynomialBudgetTerm
          constants Aweight base Kcut p +
        taoSection7Case3BaseKcutExponentialBudgetTerm
          constants Aweight p := by
  simp only [lemma79OutsideEprimeScale,
    lemma79OutsideEprimeScaleNat,
    taoSection7Case3BaseKcutPolynomialBudgetTerm,
    taoSection7Case3BaseKcutExponentialBudgetTerm]
  push_cast
  ring_nf


end Lemma79TailExpectation
end TaoSection7Case3SourceStoppingRun

end

end Tao
end Collatz.L715
