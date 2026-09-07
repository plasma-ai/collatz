import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.Cases.Three.FixedParameters
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.FreshEndpoint.EStarCountable

/-!
# L715 support: Renewal.FreshEndpoint.EStarUniform

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/Tao/Renewal/QEndpointFreshEStarUniform.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Uniform Canonical EStar Provenance

This leaf preserves the source-uniform Lemma 7.10 constants while choosing
the fixed Case 3 parameters and countable `EStar` cutoff.  Its probability
field is already specialized to base `8`, cutoff `4 * Aweight`, and the exact
fixed survival horizon; finite-sum absorption is discharged internally.
-/

namespace Collatz.L715
namespace Tao

noncomputable section

open TaoSection7Case3SourceStoppingRun.Lemma79TailExpectation

/-- The countable canonical `EStar` estimate specialized to one fixed Case 3
packet and its source-uniform depth cutoff. -/
structure TaoSection7Case3CanonicalEStarData
    {constants : TaoSection7Lemma710Constants}
    {A : ℕ} {epsilon : ℝ}
    (fixed : TaoSection7Case3FixedParameters constants A epsilon)
    (S0 : ℕ) : Prop where
  event_toReal_le :
    ∀ (n m J fpGap : ℕ)
      (entry : TaoSection7RenewalPoint)
      (family : Set TaoSection7Triangle)
      (old : TaoSection7Triangle) (M : ℝ),
      S0 ≤ fpGap →
      fixed.Pmax ≤ J →
      old.cornerL - entry.l = (fpGap : ℤ) →
      old.Mem entry.toPoint →
      TaoSection7TriangleFamilyPairwiseDisjoint family →
      old ∈ family →
      TaoSection7Lemma710CurrentScaleControls
        n old entry.toPoint M (fpGap : ℝ) →
      2 ≤ m →
      M = (m : ℝ) →
      TaoSection7Case3BaseKcutAllowedCapAdmissibility
        (Finset.range (fixed.Pmax + 1))
        8 m (4 * fixed.Aweight) fixed.Pmax →
      ((lemma79CanonicalEndpointFreshPMF J entry fpGap).toOuterMeasure
          (lemma79CanonicalEndpointFreshEStarEvent
            entry family 8 (4 * fixed.Aweight) fixed.T fixed.R)).toReal ≤
        (fixed.Aweight : ℝ) ^ 2 /
          ((4 : ℝ) ^ (4 * fixed.Aweight))


end

end Tao
end Collatz.L715
