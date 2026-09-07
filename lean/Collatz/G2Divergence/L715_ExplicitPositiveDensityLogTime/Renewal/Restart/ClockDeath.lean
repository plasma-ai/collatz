import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.Restart.CutoffStatistic
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.Restart.FirstExit

/-!
# L715 support: Renewal.Restart.ClockDeath

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/Tao/Renewal/Lemma79ClockDeath.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Lemma 7.9 Clock-Death Branch

This deterministic proof leaf closes the killed `R=2` branch when the first
exit from the entry triangle occurs at or beyond the bounded trace cutoff.
Every second stopping transition must occur at or after that first exit, while
every retained stop lies strictly before the cutoff.
-/

namespace Collatz.L715
namespace Tao

noncomputable section

namespace TaoSection7Case3SourceStoppingRun
namespace Lemma79TailExpectation

/-- A later stopping transition cannot precede the certified first-exit clock. -/
theorem Lemma79FirstExitCertificate.exit_le_of_stoppingTransition
    {pointAt : ℕ -> TaoSection7Point}
    {family : Set TaoSection7Triangle}
    {old Gamma : TaoSection7Triangle}
    {p k1 t : ℕ}
    (hexit : Lemma79FirstExitCertificate pointAt old p k1)
    (hstep :
      TaoSection7Case3StoppingTransition
        pointAt family p old t Gamma) :
    k1 ≤ t := by
  by_contra hnot
  have htk1 : t < k1 := Nat.lt_of_not_ge hnot
  exact hexit.no_afterTriangleHit_before
    hstep.first_after_exit.1 htk1 hstep.first_after_exit.2.1

/-- If the first exit is not before the cutoff, a bounded trace beginning at
the entry step has fewer than two stops. -/
theorem Lemma79BoundedInclusiveTrace.r_lt_two_of_cutoff_le_firstExit
    {pointAt : ℕ -> TaoSection7Point}
    {family : Set TaoSection7Triangle}
    {old : TaoSection7Triangle}
    {C p k1 : ℕ}
    {rest : List (ℕ × TaoSection7Triangle)}
    (htrace :
      Lemma79BoundedInclusiveTrace
        pointAt family C ((p, old) :: rest))
    (hexit : Lemma79FirstExitCertificate pointAt old p k1)
    (hcut : C ≤ k1) :
    r ((p, old) :: rest) < 2 := by
  cases rest with
  | nil =>
      simp [r]
  | cons step rest =>
      rcases step with ⟨t, Gamma⟩
      have hstep :
          TaoSection7Case3StoppingTransition
            pointAt family p old t Gamma :=
        TaoSection7Case3StoppingTail.head_step
          htrace.toBoundedStoppingTail.trace_tail
      have hexit_le : k1 ≤ t :=
        hexit.exit_le_of_stoppingTransition hstep
      have htC : t < C :=
        htrace.all_stop_lt (t, Gamma) (by simp)
      omega

/-- Every repaired cutoff statistic with `R ≥ 2` vanishes when the first exit
from its entry triangle occurs at or beyond the cutoff. -/
theorem lemma79CutoffTailMoment_eq_zero_of_cutoff_le_firstExit
    {pointAt : ℕ -> TaoSection7Point}
    {family : Set TaoSection7Triangle}
    {n C p k1 R : ℕ}
    {xi : ZMod (3 ^ n)} {epsilon : ℝ}
    {old : TaoSection7Triangle}
    {rest : List (ℕ × TaoSection7Triangle)}
    (hR : 2 ≤ R)
    (hpair : TaoSection7TriangleFamilyPairwiseDisjoint family)
    (htrace :
      Lemma79BoundedInclusiveTrace
        pointAt family C ((p, old) :: rest))
    (hexit : Lemma79FirstExitCertificate pointAt old p k1)
    (hcut : C ≤ k1) :
    lemma79CutoffTailMoment pointAt family n xi epsilon C R = 0 := by
  have hcanonical :=
    lemma79CutoffTrace_spec pointAt family C
  have hsteps :
      (p, old) :: rest = lemma79CutoffTrace pointAt family C :=
    htrace.steps_eq_of_pairwiseDisjoint hpair hcanonical
  apply lemma79CutoffTailMoment_eq_zero_of_r_lt
  rw [← hsteps]
  exact (htrace.r_lt_two_of_cutoff_le_firstExit hexit hcut).trans_le hR


end Lemma79TailExpectation
end TaoSection7Case3SourceStoppingRun

end

end Tao
end Collatz.L715
