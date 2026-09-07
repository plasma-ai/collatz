import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.PathGrowth
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.Cases.Three.CutoffAlignment
import Mathlib.Tactic

/-!
# L715 support: Renewal.Cases.Three.Stopping

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/Tao/Renewal/Prop78Case3Stopping.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Section 7 Case 3 Q-Relative First-Stopping Support

This module records the q-relative first-hit/first-stopping support for
Proposition 7.8 Case 3.  It minimizes only after
the current pivot index `q`.  That shape is closer to Tao's recursive stopping
times `t_i`, which are first hits after the previous triangle top has been
exceeded, rather than first hits from absolute time zero.

It is support-only.  It preserves the later-window facts around the produced
black-pivot candidate and makes source rebase provenance at the minimized
first hit explicit.  It does not produce source-path data, source `(7.11)`,
the source `r`/`t_R` bridge, Lemma 7.9, Lemma 7.10, Tao's many-whites
inequality, `(7.41)`, Proposition 7.8, Proposition 7.3/7.1, or Tao's theorem.
-/

namespace Collatz.L715
namespace Tao

/-- A post-exit triangle hit after the old triangle. -/
def TaoSection7Case3AfterTriangleHit
    (pointAt : ℕ → TaoSection7Point)
    (family : Set TaoSection7Triangle)
    (old : TaoSection7Triangle) (t : ℕ) : Prop :=
  old.cornerL < (pointAt t).l ∧
    ∃ Γ : TaoSection7Triangle, Γ ∈ family ∧ Γ.Mem (pointAt t)

/--
The first post-exit triangle hit after the pivot index `q`.

This is deliberately relative to `q`; it avoids treating unrelated earlier hits
in an absolute `pointAt` path as the next stop of Tao's local iteration.
-/
def TaoSection7Case3FirstAfterTriangleHitFrom
    (pointAt : ℕ → TaoSection7Point)
    (family : Set TaoSection7Triangle)
    (old : TaoSection7Triangle) (q t : ℕ) : Prop :=
  q < t ∧
    TaoSection7Case3AfterTriangleHit pointAt family old t ∧
      ∀ s : ℕ, q < s → s < t →
        ¬ TaoSection7Case3AfterTriangleHit pointAt family old s


theorem taoSection7Case3_afterTriangleHit_new_triangle
    {pointAt : ℕ → TaoSection7Point}
    {family : Set TaoSection7Triangle}
    {old : TaoSection7Triangle} {t : ℕ}
    (hhit : TaoSection7Case3AfterTriangleHit pointAt family old t) :
    ∃ Γ : TaoSection7Triangle,
      Γ ∈ family ∧ Γ.Mem (pointAt t) ∧ Γ ≠ old := by
  rcases hhit with ⟨hexit_height, Γ, hΓ, hmemΓ⟩
  refine ⟨Γ, hΓ, hmemΓ, ?_⟩
  intro hΓ_eq
  subst hΓ_eq
  exact taoSection7Case3_not_mem_of_cornerL_lt hexit_height hmemΓ


/-- Current horizontal scale for Lemma 7.10 at a Section 7 point. -/
def taoSection7Lemma710CurrentM (n : ℕ) (p : TaoSection7Point) : ℝ :=
  ((n / 2 - (p.j : ℕ) : ℕ) : ℝ)


/--
Current-`m` wrapper for Tao's `(7.52)` height bound from a named real
right-edge strip hypothesis.
-/
theorem taoSection7Lemma710_verticalDepth_le_log9_div_log2_mul_currentM_of_domain
    {n : ℕ} {old : TaoSection7Triangle} {p : TaoSection7Point}
    (hmem : old.Mem p)
    (hdomain : taoSection7SourcePointInDomain (n / 2) p)
    (hright :
      TaoSection7TriangleRightEdgeInStrip ((n / 2 : ℕ) : ℝ) old) :
    ((old.verticalDepth p : ℤ) : ℝ) ≤
      (Real.log 9 / Real.log 2) * taoSection7Lemma710CurrentM n p := by
  refine
    TaoSection7Triangle.verticalDepth_le_log9_div_log2_mul_rightGap_of_mem_rightEdge
      (old := old) (p := p) (S := ((old.verticalDepth p : ℤ) : ℝ))
      (M := taoSection7Lemma710CurrentM n p) (cutoff := ((n / 2 : ℕ) : ℝ))
      hmem rfl hright ?_
  unfold taoSection7Lemma710CurrentM
  dsimp [TaoSection7Point.jReal]
  rw [Nat.cast_sub hdomain]


/--
Current source-scale controls for Tao Lemma 7.10.

This packages the current gap `M = floor(n/2)-j`, the old crossing height `S`,
the log-domain/lower-scale hypotheses supplied by later source work, and the
checked `(7.52)` upper scale bound.  It is not endpoint production.
-/
structure TaoSection7Lemma710CurrentScaleControls
    (n : ℕ) (old : TaoSection7Triangle) (p : TaoSection7Point)
    (M S : ℝ) : Prop where
  M_def : M = taoSection7Lemma710CurrentM n p
  S_def : S = ((old.verticalDepth p : ℤ) : ℝ)
  domain : taoSection7SourcePointInDomain (n / 2) p
  M_large : 1 < M
  logM_pos : 0 < Real.log M
  S_nonneg : 0 ≤ S
  hMlower : M / (Real.log M)^2 ≤ S
  upper_752 : S ≤ (Real.log 9 / Real.log 2) * M


namespace TaoSection7Lemma710CurrentScaleControls


end TaoSection7Lemma710CurrentScaleControls


namespace TaoSection7Case3AllWindowSourceFacts


end TaoSection7Case3AllWindowSourceFacts


namespace TaoSection7Case3RecursiveEncounterChain


end TaoSection7Case3RecursiveEncounterChain


namespace TaoSection7Case3RecursiveFirstHitChain


end TaoSection7Case3RecursiveFirstHitChain

/--
A triangle hit in the restarted source process, before selecting which
triangle will be the current stopping triangle.
-/
def TaoSection7Case3TriangleHit
    (pointAt : ℕ → TaoSection7Point)
    (family : Set TaoSection7Triangle) (t : ℕ) : Prop :=
  ∃ Γ : TaoSection7Triangle, Γ ∈ family ∧ Γ.Mem (pointAt t)


/--
One later stopping transition, from a previous stopping triangle to the first
later triangle hit after strict vertical exit from that previous triangle.
-/
structure TaoSection7Case3StoppingTransition
    (pointAt : ℕ → TaoSection7Point)
    (family : Set TaoSection7Triangle)
    (q : ℕ) (old : TaoSection7Triangle)
    (first : ℕ) (Γ : TaoSection7Triangle) : Prop where
  first_after_exit :
    TaoSection7Case3FirstAfterTriangleHitFrom pointAt family old q first
  new_mem_family : Γ ∈ family
  new_mem : Γ.Mem (pointAt first)
  new_ne_old : Γ ≠ old


theorem taoSection7Case3_firstAfterTriangleHitFrom_time_eq
    {pointAt : ℕ → TaoSection7Point}
    {family : Set TaoSection7Triangle}
    {old : TaoSection7Triangle} {q first first' : ℕ}
    (hfirst :
      TaoSection7Case3FirstAfterTriangleHitFrom
        pointAt family old q first)
    (hfirst' :
      TaoSection7Case3FirstAfterTriangleHitFrom
        pointAt family old q first') :
    first = first' := by
  by_contra hne
  by_cases hlt : first < first'
  · exact hfirst'.2.2 first hfirst.1 hlt hfirst.2.1
  · have hgt : first' < first := by omega
    exact hfirst.2.2 first' hfirst'.1 hgt hfirst'.2.1

theorem taoSection7Triangle_eq_of_familyPairwiseDisjoint_mem
    {family : Set TaoSection7Triangle}
    {Δ Γ : TaoSection7Triangle} {p : TaoSection7Point}
    (hpair : TaoSection7TriangleFamilyPairwiseDisjoint family)
    (hΔ : Δ ∈ family) (hΓ : Γ ∈ family)
    (hΔ_mem : Δ.Mem p) (hΓ_mem : Γ.Mem p) :
    Δ = Γ := by
  by_contra hne
  exact
    TaoSection7TriangleFamilyPairwiseDisjoint.no_common_mem
      hpair hΔ hΓ hne hΔ_mem hΓ_mem

namespace TaoSection7Case3StoppingTransition

theorem pair_eq_of_pairwiseDisjoint
    {pointAt : ℕ → TaoSection7Point}
    {family : Set TaoSection7Triangle}
    {q : ℕ} {old Γ Γ' : TaoSection7Triangle}
    {first first' : ℕ}
    (hpair : TaoSection7TriangleFamilyPairwiseDisjoint family)
    (hstep :
      TaoSection7Case3StoppingTransition
        pointAt family q old first Γ)
    (hstep' :
      TaoSection7Case3StoppingTransition
        pointAt family q old first' Γ') :
    (first, Γ) = (first', Γ') := by
  have hfirst_eq : first = first' :=
    taoSection7Case3_firstAfterTriangleHitFrom_time_eq
      hstep.first_after_exit hstep'.first_after_exit
  subst hfirst_eq
  have hΓ_eq : Γ = Γ' :=
    taoSection7Triangle_eq_of_familyPairwiseDisjoint_mem
      hpair hstep.new_mem_family hstep'.new_mem_family
      hstep.new_mem hstep'.new_mem
  subst hΓ_eq
  rfl

end TaoSection7Case3StoppingTransition

namespace TaoSection7Case3InitialStoppingStep


end TaoSection7Case3InitialStoppingStep

namespace TaoSection7Case3FirstHitSourceProvenance


end TaoSection7Case3FirstHitSourceProvenance


namespace TaoSection7Case3FirstHitAcceptedTransition


end TaoSection7Case3FirstHitAcceptedTransition


namespace TaoSection7Case3StoppingTransition


end TaoSection7Case3StoppingTransition

/--
Tail of a Tao-style stopping trace after a current stopping triangle.

Each cons step advances from `(q, old)` to the next first post-exit triangle
hit `(first, Γ)`, then continues from that new state.
-/
inductive TaoSection7Case3StoppingTail
    (pointAt : ℕ → TaoSection7Point)
    (family : Set TaoSection7Triangle) :
    ℕ → TaoSection7Triangle → List (ℕ × TaoSection7Triangle) → Prop
  | nil (q : ℕ) (old : TaoSection7Triangle) :
      TaoSection7Case3StoppingTail pointAt family q old []
  | cons {q first : ℕ} {old Γ : TaoSection7Triangle}
      {rest : List (ℕ × TaoSection7Triangle)}
      (hstep :
        TaoSection7Case3StoppingTransition
          pointAt family q old first Γ)
      (htail :
        TaoSection7Case3StoppingTail pointAt family first Γ rest) :
      TaoSection7Case3StoppingTail
        pointAt family q old ((first, Γ) :: rest)


namespace TaoSection7Case3NoLaterBlackAfterExit


end TaoSection7Case3NoLaterBlackAfterExit

/-- Last `(time, triangle)` pair of a finite stopping trace, if nonempty. -/
def TaoSection7Case3StoppingLast? :
    List (ℕ × TaoSection7Triangle) → Option (ℕ × TaoSection7Triangle)
  | [] => none
  | [step] => some step
  | _step :: rest => TaoSection7Case3StoppingLast? rest


namespace TaoSection7Case3StoppingTerminal


end TaoSection7Case3StoppingTerminal


namespace TaoSection7Case3RecursiveEncounterChain


end TaoSection7Case3RecursiveEncounterChain

namespace TaoSection7Case3StoppingTail

theorem head_step
    {pointAt : ℕ → TaoSection7Point}
    {family : Set TaoSection7Triangle}
    {q first : ℕ} {old Γ : TaoSection7Triangle}
    {rest : List (ℕ × TaoSection7Triangle)}
    (htail :
      TaoSection7Case3StoppingTail
        pointAt family q old ((first, Γ) :: rest)) :
    TaoSection7Case3StoppingTransition pointAt family q old first Γ := by
  cases htail with
  | cons hstep _htail => exact hstep

theorem tail
    {pointAt : ℕ → TaoSection7Point}
    {family : Set TaoSection7Triangle}
    {q first : ℕ} {old Γ : TaoSection7Triangle}
    {rest : List (ℕ × TaoSection7Triangle)}
    (htail :
      TaoSection7Case3StoppingTail
        pointAt family q old ((first, Γ) :: rest)) :
    TaoSection7Case3StoppingTail pointAt family first Γ rest := by
  cases htail with
  | cons _hstep htail => exact htail


end TaoSection7Case3StoppingTail

namespace TaoSection7Case3StoppingPrefix


end TaoSection7Case3StoppingPrefix

namespace TaoSection7Case3SourceStoppingRun


/-- The finite stopping count represented by a complete run. -/
def r (steps : List (ℕ × TaoSection7Triangle)) : ℕ :=
  steps.length

/-- One-based accessor for Tao's `t_R`. -/
def tR? : List (ℕ × TaoSection7Triangle) → ℕ → Option ℕ
  | [], _ => none
  | _step :: _rest, 0 => none
  | step :: _rest, 1 => some step.1
  | _step :: rest, R + 2 => tR? rest (R + 1)

/-- The run has at least `R` constructed stopping times. -/
def HasAtLeast (steps : List (ℕ × TaoSection7Triangle)) (R : ℕ) : Prop :=
  R ≤ r steps

/--
Endpoint package needed by the Case 3 counting layer. Future source iteration
work must prove this from the complete stopping run and low-window hypotheses;
this definition itself is only bookkeeping.
-/
def HasTWithinWindow
    (steps : List (ℕ × TaoSection7Triangle)) (R P : ℕ) : Prop :=
  ∃ t : ℕ, tR? steps R = some t ∧ t < P


theorem tR?_some_length_le
    {steps : List (ℕ × TaoSection7Triangle)} {R tR : ℕ}
    (htR : tR? steps R = some tR) :
    R ≤ steps.length := by
  induction steps generalizing R tR with
  | nil =>
      cases R <;> simp [tR?] at htR
  | cons step rest ih =>
      cases R with
      | zero =>
          simp
      | succ Rpred =>
          cases Rpred with
          | zero =>
              simp
          | succ Rtail =>
              have hrest :
                  Rtail + 1 ≤ rest.length :=
                ih (R := Rtail + 1) (tR := tR) (by
                  simpa [tR?] using htR)
              simp
              omega

theorem tR?_isSome_pos
    {steps : List (ℕ × TaoSection7Triangle)} {R : ℕ}
    (h : (tR? steps R).isSome = true) :
    0 < R := by
  cases R with
  | zero =>
      cases steps <;> simp [tR?] at h
  | succ R =>
      exact Nat.succ_pos R


/--
If a finite stopping list has at least `R` entries and every recorded stopping
time lies below `P`, then the one-based `t_R` accessor lies inside the same
P-window.

This is only list bookkeeping. Future source iteration work must still prove
`0 < R`, `HasAtLeast steps R`, and the per-stop window bound.
-/
theorem hasTWithinWindow_of_hasAtLeast_all_ltP
    {steps : List (ℕ × TaoSection7Triangle)} {R P : ℕ}
    (hRpos : 0 < R)
    (hR : HasAtLeast steps R)
    (hall : ∀ step ∈ steps, step.1 < P) :
    HasTWithinWindow steps R P := by
  induction steps generalizing R with
  | nil =>
      simp [HasAtLeast, r] at hR
      omega
  | cons step rest ih =>
      cases R with
      | zero =>
          omega
      | succ Rpred =>
          cases Rpred with
          | zero =>
              refine ⟨step.1, ?_, ?_⟩
              · simp [tR?]
              · exact hall step (by simp)
          | succ Rtail =>
              have hRtail_pos : 0 < Rtail + 1 := by omega
              have hRtail :
                  HasAtLeast rest (Rtail + 1) := by
                simp [HasAtLeast, r] at hR ⊢
                omega
              have hall_tail : ∀ tailStep ∈ rest, tailStep.1 < P := by
                intro tailStep htailStep
                exact hall tailStep (by simp [htailStep])
              rcases ih hRtail_pos hRtail hall_tail with
                ⟨t, htR, htP⟩
              refine ⟨t, ?_, htP⟩
              simpa [tR?] using htR


namespace PrefixWindowData


end PrefixWindowData


end TaoSection7Case3SourceStoppingRun


namespace TaoSection7Case3ActualRunSourceIdentity


end TaoSection7Case3ActualRunSourceIdentity

namespace TaoSection7Case3ConstructedSourceStoppingRunData


end TaoSection7Case3ConstructedSourceStoppingRunData


namespace TaoSection7Case3StoppingPrefix


end TaoSection7Case3StoppingPrefix


namespace TaoSection7Case3PrefixRInputs


end TaoSection7Case3PrefixRInputs


namespace TaoSection7Case3ActualRunSourceIdentity


end TaoSection7Case3ActualRunSourceIdentity


namespace TaoSection7Case3IndexedRebasedSourceUpdateWithGap


end TaoSection7Case3IndexedRebasedSourceUpdateWithGap


namespace TaoSection7Case3OneStepRebasedSourceUpdateWithGap


end TaoSection7Case3OneStepRebasedSourceUpdateWithGap


namespace TaoSection7Case3ChosenActiveStepWithGap


end TaoSection7Case3ChosenActiveStepWithGap


namespace TaoSection7Case3ChosenActiveLocalUsedStepWithGap


end TaoSection7Case3ChosenActiveLocalUsedStepWithGap


namespace TaoSection7Case3BoundedLocalUsedTrace


end TaoSection7Case3BoundedLocalUsedTrace


namespace TaoSection7Case3ActualRunSourceIdentity


end TaoSection7Case3ActualRunSourceIdentity

namespace TaoSection7Case3StoppingTail


end TaoSection7Case3StoppingTail

namespace TaoSection7Case3StoppingPrefix


end TaoSection7Case3StoppingPrefix

namespace TaoSection7Case3SourceStoppingRun


namespace Lemma79MarkovSourceWhiteMinBound


end Lemma79MarkovSourceWhiteMinBound


namespace Lemma79RepairedTailOnRGeR


end Lemma79RepairedTailOnRGeR


namespace Lemma79SourceFSlackMomentPacket


end Lemma79SourceFSlackMomentPacket


namespace Lemma79MarkovSourceWhiteMinBoundInputs


end Lemma79MarkovSourceWhiteMinBoundInputs


end TaoSection7Case3SourceStoppingRun

namespace TaoSection7Case3ActualRunSourceIdentity


end TaoSection7Case3ActualRunSourceIdentity

namespace TaoSection7Case3SourceStoppingRun
namespace Lemma79SourceFSlackMomentPacket


end Lemma79SourceFSlackMomentPacket
end TaoSection7Case3SourceStoppingRun


namespace TaoSection7Case3ActiveSourceStateWithGap


end TaoSection7Case3ActiveSourceStateWithGap

namespace TaoSection7Case3ActiveSourceTraceWithGap


end TaoSection7Case3ActiveSourceTraceWithGap


end Tao
end Collatz.L715
