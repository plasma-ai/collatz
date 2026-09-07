import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.Restart.EndpointFreshLaw
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.FreshEndpoint.EStarMass

/-!
# L715 support: Renewal.FreshEndpoint.EStarFiber

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/Tao/Renewal/QEndpointFreshEStarFiber.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Canonical Endpoint/Fresh EStar Fibers

This leaf transfers a uniform event bound on every supported fresh-list fiber
to the actual countable independent endpoint/fresh carrier.  It is the native
Tonelli bridge needed before applying fixed-fresh horizontal-kernel estimates.
-/

namespace Collatz.L715
namespace Tao

noncomputable section

/-- A uniform event-mass bound on every supported right fiber transfers to an
independent PMF pair.  No countability or finite-carrier instance is needed. -/
theorem taoSection7PMFBindPair_eventMass_le_of_fiber
    {α β : Type*} (π : PMF α) (τ : PMF β)
    (Event : Set (α × β)) (B : ENNReal)
    (hfiber : ∀ b ∈ τ.support,
      π.toOuterMeasure {a | (a, b) ∈ Event} ≤ B) :
    (π.bind fun a => τ.map fun b => (a, b)).toOuterMeasure Event ≤ B := by
  have hcomm :
      π.bind (fun a => τ.map fun b => (a, b)) =
        τ.bind (fun b => π.map fun a => (a, b)) := by
    simpa only [PMF.map, Function.comp_def] using
      (PMF.bind_comm π τ (fun a b => PMF.pure (a, b)))
  rw [hcomm, PMF.toOuterMeasure_bind_apply]
  calc
    (∑' b, τ b * (π.map fun a => (a, b)).toOuterMeasure Event) ≤
        ∑' b, τ b * B := by
      apply ENNReal.tsum_le_tsum
      intro b
      by_cases hb : b ∈ τ.support
      · apply mul_le_mul_right
        rw [PMF.toOuterMeasure_map_apply]
        exact hfiber b hb
      · have hτb : τ b = 0 := (τ.apply_eq_zero_iff b).2 hb
        simp [hτb]
    _ = B := by
      rw [ENNReal.tsum_mul_right, PMF.tsum_coe, one_mul]

open TaoSection7Lemma77

namespace TaoSection7Case3SourceStoppingRun
namespace Lemma79TailExpectation

/-- The endpoint section of a fixed-offset EStar slice after the fresh list is
fixed, written in explicit translated relative-endpoint coordinates. -/
noncomputable def lemma79CanonicalEndpointFreshEStarEndpointSection
    (entry : TaoSection7RenewalPoint)
    (family : Set TaoSection7Triangle)
    (base Kcut p : ℕ) (fresh : List TaoSection7RenewalPoint) :
    Set (ℕ × ℤ) :=
  {endpoint |
    ∃ Delta : TaoSection7Triangle,
      Delta ∈ family ∧
      Delta.Mem
        (lemma77RenewalPointOfRelativeEndpoint entry
          (endpoint.1 + lemma77HoldPrefixHorizontalDelta p fresh,
            endpoint.2 +
              lemma77HoldPrefixVerticalIncrement entry p fresh)).toPoint ∧
      taoSection7Case3LargeTriangleBoundWithBase
          (base : ℝ) Kcut p ≤ Delta.size}

/-- Membership in a fixed EStar slice is exactly membership in its explicit
endpoint section after fixing the fresh list. -/
theorem lemma79CanonicalEndpointFreshEStarAt_mem_iff_endpointSection
    (entry : TaoSection7RenewalPoint)
    (family : Set TaoSection7Triangle)
    (base Kcut p : ℕ) (endpoint : ℕ × ℤ)
    (fresh : List TaoSection7RenewalPoint) :
    (endpoint, fresh) ∈
        lemma79CanonicalEndpointFreshEStarAt entry family base Kcut p ↔
      endpoint ∈ lemma79CanonicalEndpointFreshEStarEndpointSection
        entry family base Kcut p fresh := by
  simp only [lemma79CanonicalEndpointFreshEStarAt,
    taoSection7Case3LargeTriangleEvent, Set.mem_setOf_eq,
    lemma79CanonicalEndpointFreshEStarEndpointSection,
    lemma79EndpointFreshPointAt, lemma79EndpointFreshOrigin]
  rw [lemma79EndpointFresh_pathPoint_eq_relativeEndpoint]


end Lemma79TailExpectation
end TaoSection7Case3SourceStoppingRun

end
end Tao
end Collatz.L715
