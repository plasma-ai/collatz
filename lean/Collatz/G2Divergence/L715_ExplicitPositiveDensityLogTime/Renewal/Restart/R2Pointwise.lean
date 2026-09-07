import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.Restart.Recurrence

/-!
# L715 support: Renewal.Restart.R2Pointwise

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/Tao/Renewal/Lemma79R2Pointwise.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Lemma 7.9 Killed R=2 Pointwise Bounds

This proof leaf supplies the deterministic bounds consumed after the canonical
first-exit endpoint law.  It makes the restarted `R=1` estimate total and
shows that a cutoff-white first-exit endpoint forces one additional white
count in the repaired `R=2` recurrence.
-/

namespace Collatz.L715
namespace Tao

noncomputable section

namespace TaoSection7Case3SourceStoppingRun
namespace Lemma79TailExpectation

local instance (p : Prop) : Decidable p := Classical.propDecidable p

/-- A cutoff-white endpoint at positive time contributes at least one to the
positive-time white count through that endpoint. -/
theorem lemma79CutoffWhiteCount_one_le_of_white_at
    {pointAt : ℕ -> TaoSection7Point}
    {n C K : ℕ} {xi : ZMod (3 ^ n)} {epsilon : ℝ}
    (hK : 0 < K)
    (hwhite :
      taoSection7SourceWhiteWCutoff n xi epsilon C
        ((pointAt K).j : ℕ) (pointAt K).l) :
    1 ≤ lemma79CutoffWhiteCount pointAt n xi epsilon C K := by
  unfold lemma79CutoffWhiteCount
  have hmem : K ∈ Finset.Icc 1 K := by
    simp only [Finset.mem_Icc]
    omega
  have hsingle :
      (if taoSection7SourceWhiteWCutoff n xi epsilon C
          ((pointAt K).j : ℕ) (pointAt K).l then 1 else 0) ≤
        ∑ q ∈ Finset.Icc 1 K,
          if taoSection7SourceWhiteWCutoff n xi epsilon C
              ((pointAt q).j : ℕ) (pointAt q).l then 1 else 0 :=
    Finset.single_le_sum
      (f := fun q =>
        if taoSection7SourceWhiteWCutoff n xi epsilon C
            ((pointAt q).j : ℕ) (pointAt q).l then 1 else 0)
      (fun _ _ => Nat.zero_le _) hmem
  simpa [hwhite] using hsingle

/-- The repaired `R=1` statistic is bounded by `exp epsilon` on every Hold
path, including the empty-trace branch. -/
theorem lemma79HoldPathCutoffTailMoment_one_le_exp_total
    {n C : ℕ} {xi : ZMod (3 ^ n)} {epsilon : ℝ}
    {family : Set TaoSection7Triangle}
    {start : TaoSection7RenewalPoint}
    {full : List TaoSection7RenewalPoint}
    (hpair : TaoSection7TriangleFamilyPairwiseDisjoint family)
    (hcover : TaoSection7TriangleFamilyCoverBlack
      (taoSection7SourceBlackInDomain n xi epsilon C) family) :
    lemma79CutoffTailMoment
        (lemma79HoldPathPointAt start full)
        family n xi epsilon C 1 ≤ Real.exp epsilon := by
  have htrace :=
    lemma79CutoffTrace_spec
      (lemma79HoldPathPointAt start full) family C
  cases hsteps :
      lemma79CutoffTrace
        (lemma79HoldPathPointAt start full) family C with
  | nil =>
      rw [lemma79CutoffTailMoment_eq_zero_of_trace_eq_nil
        (R := 1) (by omega) hsteps]
      exact (Real.exp_pos epsilon).le
  | cons step rest =>
      rcases step with ⟨p, old⟩
      rw [hsteps] at htrace
      exact lemma79HoldPathCutoffTailMoment_one_le_exp
        hpair hcover htrace


end Lemma79TailExpectation
end TaoSection7Case3SourceStoppingRun

end

end Tao
end Collatz.L715
