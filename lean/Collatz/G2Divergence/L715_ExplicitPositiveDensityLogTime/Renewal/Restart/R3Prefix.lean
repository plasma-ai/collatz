import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.FirstPassage.ExpMoment
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.Restart.CanonicalExitWhite
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.Restart.ClockDeath
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.Restart.FirstEntryFiberLaw
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.Restart.FirstExit
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.Restart.PostExitFreshTail
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.Restart.R2Aggregation
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.Restart.R2EndpointContraction

/-!
# L715 support: Renewal.Restart.R3Prefix

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/Tao/Renewal/Lemma79R3Prefix.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Lemma 7.9 Killed R=3 Prefix Contraction

This proof leaf transports the canonical two-valued endpoint contraction to
the stopped-prefix marginal used by the post-exit fresh-tail tower.
-/

namespace Collatz.L715
namespace Tao

noncomputable section

open TaoSection7Lemma77

namespace TaoSection7Case3SourceStoppingRun
namespace Lemma79TailExpectation

/-- The stopped-prefix marginal has the same native two-valued endpoint
contraction as its canonical endpoint pushforward. -/
theorem lemma79_rawHoldFirstPassagePrefix_r2EndpointWeight_le_contraction
    {n : ℕ} {xi : ZMod (3 ^ n)} {epsilon : ℝ}
    (hxi : zmodThreePrimitive n xi)
    (hscalar : TaoSection7ClaimStarScalarPacket epsilon)
    {Delta : TaoSection7Triangle}
    (hDelta : Delta ∈ taoSection7CanonicalTriangleFamily hxi hscalar)
    {entry : TaoSection7RenewalPoint} {gap L J : ℕ}
    (hentry : Delta.Mem entry.toPoint)
    (hgap : lemma79EntryVerticalGap Delta entry.toPoint = gap)
    (hlocalizedMass :
      (1 / 2 : ℝ) ≤
        ((lemma77CanonicalFirstPassageEndpointPMF entry gap).toOuterMeasure
          (lemma77CanonicalLocalizedEndpointEvent gap L)).toReal)
    (hcollar : taoSection7Case2HorizontalCollar L ^ 2 + (L : ℝ) ^ 2 ≤
      taoSection7TriangleSeparation epsilon ^ 2) :
    let White : Set (ℕ × ℤ) :=
      {x | taoSection7SourceActualW n xi epsilon
        (lemma77RenewalPointOfRelativeEndpoint entry x)}
    lemma79PMFENNExpectation
        (lemma79RawHoldFirstPassagePrefixPMF J entry gap)
        (fun pre =>
          lemma79R2EndpointWeight White
            (lemma77EndpointOfPrefix entry pre)) ≤
      ENNReal.ofReal lemma79R2ContractionFactor := by
  dsimp only
  let White : Set (ℕ × ℤ) :=
    {x | taoSection7SourceActualW n xi epsilon
      (lemma77RenewalPointOfRelativeEndpoint entry x)}
  have hdepth : Delta.verticalDepth entry.toPoint = (gap : ℤ) := by
    rw [← hgap]
    exact lemma79EntryVerticalGap_coe_of_mem hentry
  have hwhiteMass :
      (1 / 2 : ℝ) ≤
        ((lemma77CanonicalFirstPassageEndpointPMF entry gap).toOuterMeasure
          White).toReal :=
    lemma79CanonicalFirstPassage_localizedExitWhite_mass_ge_half
      hxi hscalar hDelta hentry hdepth hlocalizedMass hcollar
  rw [lemma79_rawHoldFirstPassagePrefixPMF_eq_canonical]
  calc
    lemma79PMFENNExpectation
        (lemma77CanonicalFirstPassagePrefixPMF entry gap)
        (fun pre =>
          lemma79R2EndpointWeight White
            (lemma77EndpointOfPrefix entry pre)) =
        lemma79PMFENNExpectation
          (lemma77CanonicalFirstPassageEndpointPMF entry gap)
          (lemma79R2EndpointWeight White) := by
      unfold lemma77CanonicalFirstPassageEndpointPMF
      exact (lemma79PMFENNExpectation_map
        (lemma77CanonicalFirstPassagePrefixPMF entry gap)
        (lemma77EndpointOfPrefix entry)
        (lemma79R2EndpointWeight White)).symm
    _ ≤ ENNReal.ofReal lemma79R2ContractionFactor :=
      lemma79PMFENNExpectation_r2EndpointWeight_le_contraction
        (lemma77CanonicalFirstPassageEndpointPMF entry gap)
        White hwhiteMass

end Lemma79TailExpectation
end TaoSection7Case3SourceStoppingRun

end

end Tao
end Collatz.L715
