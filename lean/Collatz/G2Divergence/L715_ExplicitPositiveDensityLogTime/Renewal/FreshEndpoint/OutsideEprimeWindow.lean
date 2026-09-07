import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.FirstPassage.SigmaCenters
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.PMFIntWindowUnion
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.FreshEndpoint.OutsideEprimeFiber

/-!
# L715 support: Renewal.FreshEndpoint.OutsideEprimeWindow

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/Tao/Renewal/QEndpointFreshOutsideEprimeWindow.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Canonical Outside-Eprime Window Overcount

This proof leaf specializes the countable PMF integer-window bound to the
translated horizontal event produced by the canonical outside-`E'_p` fiber
reducer.  Center separation and signed-kernel estimates remain downstream;
this layer records only the exact finite-window multiplicity.
-/

namespace Collatz.L715
namespace Tao

noncomputable section

open scoped BigOperators
open TaoSection7Lemma77
open TaoSection7Lemma710

namespace TaoSection7Case3SourceStoppingRun
namespace Lemma79TailExpectation

/-- The translated `NearSigma` horizontal event is bounded by one supplied
atom bound per horizontal `Sigma` center, with exact loss `2 * R + 1`. -/
theorem
    lemma79CanonicalFirstPassageHorizontalPMF_nearSigmaEvent_outerMeasure_le_windowBounds
    (entry : TaoSection7RenewalPoint) (fpGap p R : ℕ)
    (family : Set TaoSection7Triangle) (old : TaoSection7Triangle)
    (sMin K B : ℝ) (fresh : List TaoSection7RenewalPoint)
    (centerBound : ℤ → ENNReal)
    (hpoint :
      ∀ c : sigmaHorizontalCenters family old sMin K B, ∀ r : ℕ,
        (r : ℤ) + lemma79EndpointFreshHorizontalShift entry p fresh ∈
            taoSection7IntIccWindow R c.1 →
          lemma77CanonicalFirstPassageHorizontalPMF entry fpGap r ≤
            centerBound c.1) :
    (lemma77CanonicalFirstPassageHorizontalPMF entry fpGap).toOuterMeasure
        (lemma79EndpointFreshNearSigmaHorizontalEvent
          entry family old sMin K B p R fresh) ≤
      ((2 * R + 1 : ℕ) : ENNReal) *
        ∑' c : sigmaHorizontalCenters family old sMin K B,
          centerBound c.1 := by
  let shift := lemma79EndpointFreshHorizontalShift entry p fresh
  let coord : ℕ → ℤ := fun r => (r : ℤ) + shift
  have hcoord : Function.Injective coord := by
    intro r₁ r₂ h
    have hcast : (r₁ : ℤ) = (r₂ : ℤ) := by
      exact add_right_cancel h
    exact Int.ofNat_inj.mp hcast
  have hgeneric :=
    taoSection7PMF_intIccWindowUnion_outerMeasure_le
      (lemma77CanonicalFirstPassageHorizontalPMF entry fpGap)
      coord hcoord (sigmaHorizontalCenters family old sMin K B)
      R centerBound
      (by
        intro c r hr
        exact hpoint c r (by simpa [coord, shift, sigmaHorizontalCoord] using hr))
  have hevent :
      lemma79EndpointFreshNearSigmaHorizontalEvent
          entry family old sMin K B p R fresh =
        {r |
          ∃ c : sigmaHorizontalCenters family old sMin K B,
            coord r ∈ taoSection7IntIccWindow R c.1} := by
    ext r
    simp only [lemma79EndpointFreshNearSigmaHorizontalEvent,
      Set.mem_setOf_eq, sigmaHorizontalCenters, Set.mem_image]
    constructor
    · rintro ⟨q, hq, hr⟩
      refine ⟨⟨((q.j : ℕ) : ℤ), ⟨q, hq, rfl⟩⟩, ?_⟩
      simpa [coord, shift, sigmaHorizontalCoord] using hr
    · rintro ⟨⟨c, q, hq, hc⟩, hr⟩
      subst c
      exact ⟨q, hq, by simpa [coord, shift, sigmaHorizontalCoord] using hr⟩
  rw [hevent]
  exact hgeneric

end Lemma79TailExpectation
end TaoSection7Case3SourceStoppingRun

end

end Tao
end Collatz.L715
