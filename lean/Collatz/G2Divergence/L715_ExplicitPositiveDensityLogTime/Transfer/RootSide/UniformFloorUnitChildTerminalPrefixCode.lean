import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Transfer.RootSide.UniformFloorUnitChildState

/-!
# L715 support: Transfer.RootSide.UniformFloorUnitChildTerminalPrefixCode

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/ND/PositiveDensity/Geom2ShiftedWideSymmetricRootSideUniformFloorUnitChildTerminalPrefixCode.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Prescribed-floor unit histories form a terminal prefix code

The slow common-floor recurrence has a grammar that the older actual-base
first-reaching carrier does not expose: at each prescribed floor it continues
only through a unit source digit, and its complementary killed child has
source digit zero.  This file presents those unit histories from the frozen
seed outward and proves their exact prefix rigidity.

The decisive endpoint distinction is literal.  A terminal killed incidence
cannot be confused with one more unit incidence, because their decoded source
digits are respectively zero and a unit modulo `3`.  Hence a frozen seed
label and the complete outward word determine not only every decorated unit
edge but also the generation at which the first nonunit edge occurs.

No weighted aggregation, public-count lower bound, covariance estimate, or
density claim is made here.
-/

namespace Collatz.L715
namespace ND
namespace PositiveDensity

noncomputable section

/-! ## One-edge rigidity on the resolved unit and killed carriers -/

theorem ndGeom2PredictableRootSideUnitChildIncidence_ext
    {Label : Type*} {Labels : Finset Label} {root : Label → ℕ}
    {b a K : ℕ}
    {z w : NDGeom2PredictableRootSideUnitChildIncidence
      Labels root b a K}
    (hlabel :
      ndGeom2PredictableRootSideUnitChildIncidenceLabel z =
        ndGeom2PredictableRootSideUnitChildIncidenceLabel w)
    (hdepth :
      ndGeom2PredictableRootSideUnitChildIncidenceDepth z =
        ndGeom2PredictableRootSideUnitChildIncidenceDepth w)
    (hdigit :
      ndGeom2PredictableRootSideUnitChildIncidenceDigit z =
        ndGeom2PredictableRootSideUnitChildIncidenceDigit w)
    (hword :
      ndGeom2PredictableRootSideUnitChildIncidenceRootSideWord z =
        ndGeom2PredictableRootSideUnitChildIncidenceRootSideWord w) :
    z = w := by
  rcases z with ⟨i, s, u, zword⟩
  rcases w with ⟨j, t, v, wword⟩
  change i.1 = j.1 at hlabel
  have hij : i = j := Subtype.ext hlabel
  subst j
  change s.1 = t.1 at hdepth
  have hst : s = t := Subtype.ext hdepth
  subst t
  change u.1 = v.1 at hdigit
  have huv : u = v := Subtype.ext hdigit
  subst v
  change zword.1 = wword.1 at hword
  have hzw : zword = wword := Subtype.ext hword
  subst wword
  rfl

/-- Forgetting the explicit unit digit is injective once the physical source
is available: that source recovers the digit modulo `3`. -/
theorem ndGeom2PredictableRootSideUnitChildIncidence_toPhysical_injective
    {Label : Type*} {Labels : Finset Label} {root : Label → ℕ}
    {b a K : ℕ}
    (hrootOdd : ∀ i, Odd (root i))
    (hb : 9 ≤ b)
    (hrootLower : ∀ i, 16 ^ b ≤ root i) :
    Function.Injective
      (ndGeom2PredictableRootSideUnitChildIncidence.toPhysical
        (Labels := Labels) (root := root) (b := b) (a := a) (K := K)) := by
  intro z w hphysical
  have hlabel :
      ndGeom2PredictableRootSideUnitChildIncidenceLabel z =
        ndGeom2PredictableRootSideUnitChildIncidenceLabel w := by
    simpa only [ndGeom2PredictableRootSideUnitChildIncidence_toPhysical_label]
      using congrArg ndGeom2PredictableRootSideBoundedOvershootIncidenceLabel hphysical
  have hdepth :
      ndGeom2PredictableRootSideUnitChildIncidenceDepth z =
        ndGeom2PredictableRootSideUnitChildIncidenceDepth w := by
    simpa only [ndGeom2PredictableRootSideUnitChildIncidence_toPhysical_depth]
      using congrArg ndGeom2PredictableRootSideBoundedOvershootIncidenceDepth hphysical
  have hsource :
      ndGeom2PredictableRootSideBoundedOvershootIncidenceSource
          (ndGeom2PredictableRootSideUnitChildIncidence.toPhysical z) =
        ndGeom2PredictableRootSideBoundedOvershootIncidenceSource
          (ndGeom2PredictableRootSideUnitChildIncidence.toPhysical w) :=
    congrArg ndGeom2PredictableRootSideBoundedOvershootIncidenceSource hphysical
  have hdigit :
      ndGeom2PredictableRootSideUnitChildIncidenceDigit z =
        ndGeom2PredictableRootSideUnitChildIncidenceDigit w := by
    calc
      ndGeom2PredictableRootSideUnitChildIncidenceDigit z =
          (ndGeom2PredictableRootSideBoundedOvershootIncidenceSource
            (ndGeom2PredictableRootSideUnitChildIncidence.toPhysical z) :
              ZMod (3 ^ 1)) :=
        (ndGeom2PredictableRootSideUnitChildIncidence_sourceDigit_eq
          hrootOdd hb hrootLower z).symm
      _ =
          (ndGeom2PredictableRootSideBoundedOvershootIncidenceSource
            (ndGeom2PredictableRootSideUnitChildIncidence.toPhysical w) :
              ZMod (3 ^ 1)) := by rw [hsource]
      _ = ndGeom2PredictableRootSideUnitChildIncidenceDigit w :=
        ndGeom2PredictableRootSideUnitChildIncidence_sourceDigit_eq
          hrootOdd hb hrootLower w
  have hword :
      ndGeom2PredictableRootSideUnitChildIncidenceRootSideWord z =
        ndGeom2PredictableRootSideUnitChildIncidenceRootSideWord w := by
    simpa only [ndGeom2PredictableRootSideUnitChildIncidence_toPhysical_word]
      using congrArg
        ndGeom2PredictableRootSideBoundedOvershootIncidenceRootSideWord hphysical
  exact ndGeom2PredictableRootSideUnitChildIncidence_ext
    hlabel hdepth hdigit hword

/-- Least-first-crossing rigidity descends from the physical incidence to the
resolved unit-child carrier. -/
theorem
    ndGeom2PredictableRootSideUnitChildIncidence_eq_of_label_eq_of_commonPrefix
    {Label : Type*} {Labels : Finset Label} {root : Label → ℕ}
    {b a K : ℕ}
    (hrootOdd : ∀ i, Odd (root i))
    (hb : 9 ≤ b)
    (hrootLower : ∀ i, 16 ^ b ≤ root i)
    {z w : NDGeom2PredictableRootSideUnitChildIncidence
      Labels root b a K}
    (hlabel :
      ndGeom2PredictableRootSideUnitChildIncidenceLabel z =
        ndGeom2PredictableRootSideUnitChildIncidenceLabel w)
    {fullRootSide : List ℕ+}
    (hzPrefix :
      ndGeom2PredictableRootSideUnitChildIncidenceRootSideWord z =
        fullRootSide.take
          (ndGeom2PredictableRootSideUnitChildIncidenceDepth z))
    (hwPrefix :
      ndGeom2PredictableRootSideUnitChildIncidenceRootSideWord w =
        fullRootSide.take
          (ndGeom2PredictableRootSideUnitChildIncidenceDepth w)) :
    z = w := by
  apply ndGeom2PredictableRootSideUnitChildIncidence_toPhysical_injective
    hrootOdd hb hrootLower
  apply
    ndGeom2PredictableRootSideBoundedOvershootIncidence_eq_of_label_eq_of_commonPrefix
  · simpa only [ndGeom2PredictableRootSideUnitChildIncidence_toPhysical_label]
      using hlabel
  · simpa only [
      ndGeom2PredictableRootSideUnitChildIncidence_toPhysical_word,
      ndGeom2PredictableRootSideUnitChildIncidence_toPhysical_depth] using hzPrefix
  · simpa only [
      ndGeom2PredictableRootSideUnitChildIncidence_toPhysical_word,
      ndGeom2PredictableRootSideUnitChildIncidence_toPhysical_depth] using hwPrefix

theorem
    ndGeom2PredictableRootSideUnitChildIncidence_rootSideWord_length
    {Label : Type*} {Labels : Finset Label} {root : Label → ℕ}
    {b a K : ℕ}
    (z : NDGeom2PredictableRootSideUnitChildIncidence
      Labels root b a K) :
    (ndGeom2PredictableRootSideUnitChildIncidenceRootSideWord z).length =
      ndGeom2PredictableRootSideUnitChildIncidenceDepth z := by
  simpa only [
    ndGeom2PredictableRootSideUnitChildIncidence_toPhysical_word,
    ndGeom2PredictableRootSideUnitChildIncidence_toPhysical_depth] using
      (ndGeom2PredictableRootSideBoundedOvershootIncidence_word_length
        (ndGeom2PredictableRootSideUnitChildIncidence.toPhysical z))


/-! ## Forward presentation of the prescribed-floor unit iterate -/


/-! ## Frozen ancestor and complete outward word -/


/-! ## A first-nonunit terminal edge -/


/-! ## The all-generation terminal prefix code -/


/-! ## Physical path of the first-nonunit terminal history -/


end

end PositiveDensity
end ND
end Collatz.L715
