import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.FirstPassage.Tails
import Mathlib.Tactic

/-!
# L715 support: Renewal.FirstPassage.LocalizedMass

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/Tao/Renewal/CanonicalFirstPassageLocalizedMass.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Canonical First-Passage Localized Mass

This proof leaf combines the unconditional canonical horizontal and vertical
tails into one absolute central window of probability at least one half.  It
uses the same countable endpoint PMF in both coordinates.
-/

namespace Collatz.L715
namespace Tao

noncomputable section

namespace TaoSection7Lemma77

/-- A PMF gives mass at least one half to the complement of two events whose
real masses are each at most one quarter. -/
theorem pmf_compl_union_toReal_ge_half
    {α : Type*} (p : PMF α) (H V : Set α)
    (hH : (p.toOuterMeasure H).toReal ≤ 1 / 4)
    (hV : (p.toOuterMeasure V).toReal ≤ 1 / 4) :
    (1 / 2 : ℝ) ≤ (p.toOuterMeasure ((H ∪ V)ᶜ)).toReal := by
  have huniv : p.toOuterMeasure Set.univ = 1 :=
    (p.toOuterMeasure_apply_eq_one_iff Set.univ).2 (Set.subset_univ _)
  have hfinite (E : Set α) : p.toOuterMeasure E ≠ ⊤ := by
    apply ne_top_of_le_ne_top ENNReal.one_ne_top
    calc
      p.toOuterMeasure E ≤ p.toOuterMeasure Set.univ :=
        p.toOuterMeasure.mono (Set.subset_univ E)
      _ = 1 := huniv
  have hbad : (p.toOuterMeasure (H ∪ V)).toReal ≤ 1 / 2 := by
    have hu := MeasureTheory.measure_union_le (μ := p.toOuterMeasure) H V
    have hu' :
        (p.toOuterMeasure (H ∪ V)).toReal ≤
          (p.toOuterMeasure H + p.toOuterMeasure V).toReal :=
      ENNReal.toReal_mono
        (ENNReal.add_ne_top.2 ⟨hfinite H, hfinite V⟩) hu
    rw [ENNReal.toReal_add (hfinite H) (hfinite V)] at hu'
    linarith
  have hcar : p.toOuterMeasure.IsCaratheodory (H ∪ V) := by
    change @MeasurableSet α p.toOuterMeasure.caratheodory (H ∪ V)
    rw [PMF.toOuterMeasure_caratheodory]
    trivial
  have hsplitENN :
      p.toOuterMeasure Set.univ =
        p.toOuterMeasure (Set.univ ∩ (H ∪ V)) +
          p.toOuterMeasure (Set.univ \ (H ∪ V)) :=
    hcar Set.univ
  have hsplit :
      1 = (p.toOuterMeasure (H ∪ V)).toReal +
        (p.toOuterMeasure ((H ∪ V)ᶜ)).toReal := by
    have h := congrArg ENNReal.toReal hsplitENN
    simpa [huniv, ENNReal.toReal_add, hfinite, Set.diff_eq] using h
  linarith


/-- Absolute central first-passage window. -/
def lemma77CanonicalLocalizedEndpointEvent
    (s B : ℕ) : Set (ℕ × ℤ) :=
  {x |
    |lemma77CenteredHorizontalDisplacement s x.1| <
      (B : ℝ) * Real.sqrt (1 + (s : ℝ)) ∧
    x.2 < (s : ℤ) + (B : ℤ)}


end TaoSection7Lemma77

end

end Tao
end Collatz.L715
