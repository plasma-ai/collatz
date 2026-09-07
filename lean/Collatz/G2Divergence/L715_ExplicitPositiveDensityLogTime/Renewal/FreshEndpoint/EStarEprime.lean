import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.Window.EprimeProbability
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.FreshEndpoint.EStarFiber

/-!
# L715 support: Renewal.FreshEndpoint.EStarEprime

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/Tao/Renewal/QEndpointFreshEStarEprime.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Canonical Endpoint/Fresh EStar-Eprime Split

This leaf states Tao's fixed-offset exceptional event `E'_p` on the actual
countable endpoint/fresh carrier and partitions the corresponding EStar slice
into its inside- and outside-`E'_p` pieces.  Both pieces retain the EStar
condition; `E'_p` itself need not imply a large-triangle hit.
-/

namespace Collatz.L715
namespace Tao

noncomputable section

open TaoSection7Lemma77
open TaoSection7Lemma710

namespace TaoSection7Case3SourceStoppingRun
namespace Lemma79TailExpectation

/-- Tao's auxiliary exceptional event `E'_p` on the canonical
endpoint/fresh carrier.  The fresh path is truncated at the fixed offset `p`.
The three source thresholds remain explicit for later `(7.61)` input. -/
noncomputable def lemma79CanonicalEndpointFreshEprimeAt
    (entry : TaoSection7RenewalPoint)
    (old : TaoSection7Triangle)
    (horizontalCenter verticalSourceThreshold
      horizontalSourceThreshold : ℝ)
    (p : ℕ) :
    Set ((ℕ × ℤ) × List TaoSection7RenewalPoint) :=
  {atom |
    EprimeSourceEvent
      (lemma77RenewalPointOfRelativeEndpoint entry atom.1)
      old horizontalCenter verticalSourceThreshold
      horizontalSourceThreshold (atom.2.take p)}

/-- The endpoint section of `E'_p` after fixing the fresh path. -/
noncomputable def lemma79CanonicalEndpointFreshEprimeEndpointSection
    (entry : TaoSection7RenewalPoint)
    (old : TaoSection7Triangle)
    (horizontalCenter verticalSourceThreshold
      horizontalSourceThreshold : ℝ)
    (p : ℕ) (fresh : List TaoSection7RenewalPoint) :
    Set (ℕ × ℤ) :=
  {endpoint |
    (endpoint, fresh) ∈
      lemma79CanonicalEndpointFreshEprimeAt entry old horizontalCenter
        verticalSourceThreshold horizontalSourceThreshold p}

/-- On a fresh list long enough to reach `p`, canonical `E'_p` membership is
exactly Tao's vertical-or-horizontal endpoint alternative. -/
theorem lemma79CanonicalEndpointFreshEprimeEndpointSection_mem_iff
    (entry : TaoSection7RenewalPoint)
    (old : TaoSection7Triangle)
    (horizontalCenter verticalSourceThreshold
      horizontalSourceThreshold : ℝ)
    (p : ℕ) (fresh : List TaoSection7RenewalPoint)
    (hp : p ≤ fresh.length) (endpoint : ℕ × ℤ) :
    endpoint ∈
        lemma79CanonicalEndpointFreshEprimeEndpointSection
          entry old horizontalCenter verticalSourceThreshold
            horizontalSourceThreshold p fresh ↔
      verticalSourceThreshold ≤
          (((lemma79EndpointFreshPointAt entry (endpoint, fresh) p).l -
            old.cornerL : ℤ) : ℝ) ∨
        horizontalSourceThreshold ≤
          |(((lemma79EndpointFreshPointAt entry (endpoint, fresh) p).j : ℕ) : ℝ) -
            horizontalCenter| := by
  simp only [lemma79CanonicalEndpointFreshEprimeEndpointSection,
    lemma79CanonicalEndpointFreshEprimeAt, EprimeSourceEvent,
    EprimeVerticalSourceEvent, EprimeHorizontalSourceEvent, Set.mem_setOf_eq]
  rw [List.length_take, Nat.min_eq_left hp]
  rw [renewalPathPoint_take_eq_of_le _ _ p p le_rfl]
  rfl

/-- The part of a fixed EStar slice lying inside `E'_p`. -/
noncomputable def lemma79CanonicalEndpointFreshEStarEprimeAt
    (entry : TaoSection7RenewalPoint)
    (family : Set TaoSection7Triangle) (old : TaoSection7Triangle)
    (base Kcut p : ℕ)
    (horizontalCenter verticalSourceThreshold
      horizontalSourceThreshold : ℝ) :
    Set ((ℕ × ℤ) × List TaoSection7RenewalPoint) :=
  lemma79CanonicalEndpointFreshEStarAt entry family base Kcut p ∩
    lemma79CanonicalEndpointFreshEprimeAt entry old horizontalCenter
      verticalSourceThreshold horizontalSourceThreshold p

/-- The part of a fixed EStar slice lying outside `E'_p`. -/
noncomputable def lemma79CanonicalEndpointFreshEStarOutsideEprimeAt
    (entry : TaoSection7RenewalPoint)
    (family : Set TaoSection7Triangle) (old : TaoSection7Triangle)
    (base Kcut p : ℕ)
    (horizontalCenter verticalSourceThreshold
      horizontalSourceThreshold : ℝ) :
    Set ((ℕ × ℤ) × List TaoSection7RenewalPoint) :=
  lemma79CanonicalEndpointFreshEStarAt entry family base Kcut p ∩
    (lemma79CanonicalEndpointFreshEprimeAt entry old horizontalCenter
      verticalSourceThreshold horizontalSourceThreshold p)ᶜ

/-- Exact source-valid partition of a fixed EStar slice. -/
theorem lemma79CanonicalEndpointFreshEStarAt_eq_eprime_union_outside
    (entry : TaoSection7RenewalPoint)
    (family : Set TaoSection7Triangle) (old : TaoSection7Triangle)
    (base Kcut p : ℕ)
    (horizontalCenter verticalSourceThreshold
      horizontalSourceThreshold : ℝ) :
    lemma79CanonicalEndpointFreshEStarAt entry family base Kcut p =
      lemma79CanonicalEndpointFreshEStarEprimeAt entry family old base Kcut p
        horizontalCenter verticalSourceThreshold horizontalSourceThreshold ∪
      lemma79CanonicalEndpointFreshEStarOutsideEprimeAt
        entry family old base Kcut p horizontalCenter
          verticalSourceThreshold horizontalSourceThreshold := by
  ext atom
  simp [lemma79CanonicalEndpointFreshEStarEprimeAt,
    lemma79CanonicalEndpointFreshEStarOutsideEprimeAt]


theorem lemma79CanonicalEndpointFreshEStarEprimeAt_subset_eprime
    (entry : TaoSection7RenewalPoint)
    (family : Set TaoSection7Triangle) (old : TaoSection7Triangle)
    (base Kcut p : ℕ)
    (horizontalCenter verticalSourceThreshold
      horizontalSourceThreshold : ℝ) :
    lemma79CanonicalEndpointFreshEStarEprimeAt
        entry family old base Kcut p horizontalCenter
          verticalSourceThreshold horizontalSourceThreshold ⊆
      lemma79CanonicalEndpointFreshEprimeAt entry old horizontalCenter
        verticalSourceThreshold horizontalSourceThreshold p := by
  intro atom hatom
  exact hatom.2

/-- Countable-carrier mass split in the source form used to combine `(7.61)`
and `(7.62)`: the inside piece is weakened to the full `E'_p` event. -/
theorem lemma79CanonicalEndpointFreshEStarAt_outerMeasure_le_eprime_add_outside
    (μ : PMF ((ℕ × ℤ) × List TaoSection7RenewalPoint))
    (entry : TaoSection7RenewalPoint)
    (family : Set TaoSection7Triangle) (old : TaoSection7Triangle)
    (base Kcut p : ℕ)
    (horizontalCenter verticalSourceThreshold
      horizontalSourceThreshold : ℝ) :
    μ.toOuterMeasure
        (lemma79CanonicalEndpointFreshEStarAt entry family base Kcut p) ≤
      μ.toOuterMeasure
          (lemma79CanonicalEndpointFreshEprimeAt entry old horizontalCenter
            verticalSourceThreshold horizontalSourceThreshold p) +
        μ.toOuterMeasure
          (lemma79CanonicalEndpointFreshEStarOutsideEprimeAt
            entry family old base Kcut p horizontalCenter
              verticalSourceThreshold horizontalSourceThreshold) := by
  rw [lemma79CanonicalEndpointFreshEStarAt_eq_eprime_union_outside]
  calc
    μ.toOuterMeasure
        (lemma79CanonicalEndpointFreshEStarEprimeAt
            entry family old base Kcut p horizontalCenter
              verticalSourceThreshold horizontalSourceThreshold ∪
          lemma79CanonicalEndpointFreshEStarOutsideEprimeAt
            entry family old base Kcut p horizontalCenter
              verticalSourceThreshold horizontalSourceThreshold) ≤
      μ.toOuterMeasure
          (lemma79CanonicalEndpointFreshEStarEprimeAt
            entry family old base Kcut p horizontalCenter
              verticalSourceThreshold horizontalSourceThreshold) +
        μ.toOuterMeasure
          (lemma79CanonicalEndpointFreshEStarOutsideEprimeAt
            entry family old base Kcut p horizontalCenter
              verticalSourceThreshold horizontalSourceThreshold) :=
        MeasureTheory.measure_union_le _ _
    _ ≤ _ := add_le_add_left
      (μ.toOuterMeasure.mono
        (lemma79CanonicalEndpointFreshEStarEprimeAt_subset_eprime
          entry family old base Kcut p horizontalCenter
            verticalSourceThreshold horizontalSourceThreshold)) _


/-- The outside-`E'_p` endpoint section obtained after fixing the fresh path. -/
noncomputable def
    lemma79CanonicalEndpointFreshEStarOutsideEprimeEndpointSection
    (entry : TaoSection7RenewalPoint)
    (family : Set TaoSection7Triangle) (old : TaoSection7Triangle)
    (base Kcut p : ℕ)
    (horizontalCenter verticalSourceThreshold
      horizontalSourceThreshold : ℝ)
    (fresh : List TaoSection7RenewalPoint) : Set (ℕ × ℤ) :=
  lemma79CanonicalEndpointFreshEStarEndpointSection
      entry family base Kcut p fresh ∩
    (lemma79CanonicalEndpointFreshEprimeEndpointSection
      entry old horizontalCenter verticalSourceThreshold
        horizontalSourceThreshold p fresh)ᶜ


end Lemma79TailExpectation
end TaoSection7Case3SourceStoppingRun

end
end Tao
end Collatz.L715
