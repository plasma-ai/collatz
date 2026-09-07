import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.FreshEndpoint.OutsideEprimeSourceWidth
import Mathlib.Analysis.SpecialFunctions.Pow.Asymptotics

/-!
# L715 support: Renewal.FreshEndpoint.OutsideEprimeSourceMargin

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/Tao/Renewal/QEndpointFreshOutsideEprimeSourceMargin.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Canonical Outside-Eprime Source Margin

This source-facing leaf proves the remaining scalar row margin for the
canonical outside-`E'_p` estimate.  For each fixed offset scale, the
`S^(3/5)` horizontal error and fixed vertical error are eventually absorbed
by Tao's positive linear logarithmic margin.
-/

namespace Collatz.L715
namespace Tao

noncomputable section

open Filter Topology
open TaoSection7Lemma710

namespace TaoSection7Case3SourceStoppingRun
namespace Lemma79TailExpectation

/-- Two half-budget estimates combine into the exact row-margin premise used
by the canonical outside-`E'_p` mass theorem. -/
theorem lemma79OutsideEprimeErrorMargin_of_split_absorption
    {Aweight p : ℕ} {S : ℝ}
    (hJ :
      2 * S ^ (3 / 5 : ℝ) ≤
        S * (Real.log 2 / Real.log 9 - (1 / 4 : ℝ)) / 2)
    (hL :
      (Real.log 2 / Real.log 9) *
          (2 * lemma79OutsideEprimeScale Aweight p) + 1 ≤
        S * (Real.log 2 / Real.log 9 - (1 / 4 : ℝ)) / 2) :
    2 * S ^ (3 / 5 : ℝ) +
        ((Real.log 2 / Real.log 9) *
          (2 * lemma79OutsideEprimeScale Aweight p) + 1) ≤
      S * (Real.log 2 / Real.log 9 - (1 / 4 : ℝ)) := by
  linarith


end Lemma79TailExpectation
end TaoSection7Case3SourceStoppingRun

end

end Tao
end Collatz.L715
