import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.FirstPassage.LocalizedMass
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.Cases.ActiveCover
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.Cases.One.White
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.Cases.Two.Expectation
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.Cases.Two.Geometry
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.Cases.Three.EventualScale
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.Cases.Three.PriorityScalar
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.FreshEndpoint.Closeout
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.FreshEndpoint.EStarUniform
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.FreshEndpoint.MiddleMass
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.FreshEndpoint.OuterBadJ
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.FreshEndpoint.OutsideEprimeBoundary
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.FreshEndpoint.PriorityPartition
import Mathlib.Analysis.SpecialFunctions.Pow.Asymptotics

/-!
# L715 support: Renewal.Cases.Pointwise737

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/Tao/Renewal/Prop78Pointwise737.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Zero-Safe Qm Induction and Pointwise (7.37)

This leaf extends the positive-index `Q_m ≤ m^A` estimate to the totalized
zero index through `max m 1`, consumes canonical Proposition 7.8 by strong
induction, and evaluates the full cutoff supremum to obtain pointwise decay.
-/

namespace Collatz.L715
namespace Tao

noncomputable section

/-- The supplied-`Q` supremum inherits the zero-safe pointwise
`max(m,1)^A` bound. -/
theorem taoSection7SourceQm_le_max_pow_of_bounded01
    {J A m : ℕ} {Q : TaoSection7Q}
    (hQ : TaoSection7QBounded01 Q) :
    taoSection7SourceQm J A Q m ≤
      ((max m 1 : ℕ) : ℝ) ^ A := by
  unfold taoSection7SourceQm
  exact csSup_le
    (taoSection7QmValueSet_nonempty J A Q m)
    (by
      intro x hx
      rcases hx with ⟨p, hp, rfl⟩
      exact taoSection7QmWeightedValue_le_max_pow_of_bounded01
        (J := J) (A := A) (m := m) (Q := Q) hQ hp)

/-- Zero-safe source-actual cutoff bound, including `m = 0`. -/
theorem taoSection7SourceActualQmAtCutoff_le_max_pow
    {n A m : ℕ} {xi : ZMod (3 ^ n)} {epsilon : ℝ}
    (hepsilon : 0 ≤ epsilon) :
    taoSection7SourceActualQmAtCutoff n A m xi epsilon ≤
      ((max m 1 : ℕ) : ℝ) ^ A := by
  unfold taoSection7SourceActualQmAtCutoff taoSection7SourceActualQm
  exact taoSection7SourceQm_le_max_pow_of_bounded01
    (J := n / 2) (A := A) (m := m)
    (Q := taoSection7SourceActualQ n xi epsilon)
    (taoSection7SourceActualQ_bounded01
      (n := n) (xi := xi) hepsilon)

/-- Evaluate the actual weighted value at any point of the cutoff tail. -/
theorem taoSection7SourceActualQ_weighted_le_QmAtCutoff
    {n A m : ℕ} {xi : ZMod (3 ^ n)} {epsilon : ℝ}
    (hepsilon : 0 ≤ epsilon)
    {p : TaoSection7RenewalPoint}
    (hp : taoSection7QmTail (n / 2) m p) :
    (taoSection7QDistanceToCutoff (n / 2) p : ℝ) ^ A *
        taoSection7SourceActualQ n xi epsilon p ≤
      taoSection7SourceActualQmAtCutoff n A m xi epsilon := by
  have hbdd := taoSection7QmValueSet_bddAbove_of_bounded01
    (J := n / 2) (A := A) (m := m)
    (Q := taoSection7SourceActualQ n xi epsilon)
    (taoSection7SourceActualQ_bounded01
      (n := n) (xi := xi) hepsilon)
  have hweighted := taoSection7QmWeightedValue_le_sourceQm
    (J := n / 2) (A := A) (k := m)
    (Q := taoSection7SourceActualQ n xi epsilon) hbdd hp
  simpa [taoSection7QmWeightedValue,
    taoSection7SourceActualQmAtCutoff,
    taoSection7SourceActualQm] using hweighted

/-- Strong-induction consumer for a thresholded Proposition 7.8
monotonicity theorem.  The `m ≤ C` branch uses the zero-safe base bound. -/
theorem
    taoSection7SourceActualQmAtCutoff_le_threshold_pow_of_monotonicity
    {n A C : ℕ} {xi : ZMod (3 ^ n)} {epsilon : ℝ}
    (hepsilon : 0 ≤ epsilon)
    (hC : TaoSection7Prop78Threshold A epsilon C)
    (hmono : ∀ m : ℕ, C ≤ m → m ≤ n / 2 →
      taoSection7SourceActualQmAtCutoff n A m xi epsilon ≤
        taoSection7SourceActualQmAtCutoff n A (m - 1) xi epsilon) :
    ∀ m : ℕ, m ≤ n / 2 →
      taoSection7SourceActualQmAtCutoff n A m xi epsilon ≤
        (C : ℝ) ^ A := by
  have honeC : 1 ≤ C := by
    simpa [taoSection7Prop78LowerThreshold] using hC.lowerThreshold_le
  intro m
  induction m using Nat.strong_induction_on with
  | h m ih =>
      intro hm_hi
      by_cases hmC : m ≤ C
      · have hmaxC : max m 1 ≤ C := max_le hmC honeC
        calc
          taoSection7SourceActualQmAtCutoff n A m xi epsilon ≤
              ((max m 1 : ℕ) : ℝ) ^ A :=
            taoSection7SourceActualQmAtCutoff_le_max_pow hepsilon
          _ ≤ (C : ℝ) ^ A :=
            pow_le_pow_left₀ (Nat.cast_nonneg _)
              (Nat.cast_le.mpr hmaxC) A
      · have hCm : C ≤ m := by omega
        exact
          (hmono m hCm hm_hi).trans
            (ih (m - 1) (by omega) (by omega))


end

end Tao
end Collatz.L715
