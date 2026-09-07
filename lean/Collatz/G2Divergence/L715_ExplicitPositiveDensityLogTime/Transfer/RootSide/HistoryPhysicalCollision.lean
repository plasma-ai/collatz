import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Transfer.RootSide.CapSchedule

/-!
# L715 support: Transfer.RootSide.HistoryPhysicalCollision

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/ND/PositiveDensity/Geom2ShiftedWideSymmetricRootSideHistoryPhysicalCollision.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Physical collision rigidity for root-side stopped histories

The root-side parser becomes a source-counting statement once its exposed
word is identified with the actual Syracuse valuation history.  This file
assembles that physical path without quotienting the nested labels.

For every finite root-side history, the current numerical root is an odd
Syracuse source, its chronological valuation word is the reverse of the
complete outward-exposed word, and it reaches the unchanged generation-zero
root at the accumulated depth.  Determinism of the Syracuse valuation word
then gives an exact all-generation rigidity theorem: within one frozen seed
label, equal public source and equal accumulated depth imply equality of the
entire decorated history.

The theorem removes proper collision at one fixed clock.  It does not bound
the number of possible accumulated depths, identify distinct seed labels, or
estimate either signed covariance current.
-/

namespace Collatz.L715
namespace ND
namespace PositiveDensity

noncomputable section

/-! ## A lightweight source-faithful path -/

/-- A literal Syracuse path between two odd states. -/
structure NDGeom2RootSideSyracusePath (source terminal : ℕ) where
  sourceOdd : Odd source
  depth : ℕ
  word : List ℕ+
  word_length : word.length = depth
  valuation_eq :
    Tao.syracuseValuationPNatList depth source sourceOdd = word
  terminal_eq : (Tao.syracuse^[depth]) source = terminal

/-- Empty physical path at a seed root. -/
def NDGeom2RootSideSyracusePath.nil (N : ℕ) (hN : Odd N) :
    NDGeom2RootSideSyracusePath N N where
  sourceOdd := hN
  depth := 0
  word := []
  word_length := rfl
  valuation_eq := rfl
  terminal_eq := by simp

private theorem rootSideSyracuseValuationPNatList_congr_source
    {n M N : ℕ} (hM : Odd M) (hN : Odd N) (hMN : M = N) :
    Tao.syracuseValuationPNatList n M hM =
      Tao.syracuseValuationPNatList n N hN := by
  subst N
  rfl

/-- Append the first (seed-side) root-side incidence after a physical path
which already runs from the final source back to that incidence's source. -/
noncomputable def NDGeom2RootSideSyracusePath.appendRootSideIncidence
    {Label : Type*} {root base shift : Label → ℕ} {K source : ℕ}
    (hrootOdd : ∀ i, Odd (root i))
    (hbaseNine : ∀ i, 9 ≤ base i)
    (hrootLower : ∀ i, 16 ^ base i ≤ root i)
    (z : NDGeom2PredictableRootSideBoundedOvershootIncidence
      Label root base shift K)
    (p : NDGeom2RootSideSyracusePath source
      (ndGeom2PredictableRootSideBoundedOvershootIncidenceSource z)) :
    NDGeom2RootSideSyracusePath source
      (root (ndGeom2PredictableRootSideBoundedOvershootIncidenceLabel z)) where
  sourceOdd := p.sourceOdd
  depth := p.depth +
    ndGeom2PredictableRootSideBoundedOvershootIncidenceDepth z
  word := p.word ++
    ndGeom2PredictableRootSideBoundedOvershootIncidenceChronologicalWord z
  word_length := by
    rw [List.length_append, p.word_length,
      ndGeom2PredictableRootSideBoundedOvershootIncidence_chronologicalWord_length]
  valuation_eq := by
    have htail :
        Tao.syracuseValuationPNatList
            (ndGeom2PredictableRootSideBoundedOvershootIncidenceDepth z)
            ((Tao.syracuse^[p.depth]) source)
            (Tao.syracuse_iterate_odd_trajectory
              p.depth source p.sourceOdd) =
          ndGeom2PredictableRootSideBoundedOvershootIncidenceChronologicalWord z := by
      exact
        (rootSideSyracuseValuationPNatList_congr_source
          (Tao.syracuse_iterate_odd_trajectory p.depth source p.sourceOdd)
          (ndGeom2PredictableRootSideBoundedOvershootIncidenceSource_odd
            hrootOdd hbaseNine hrootLower z)
          p.terminal_eq).trans
            (ndGeom2PredictableRootSideBoundedOvershootIncidenceSource_valuation
              hrootOdd hbaseNine hrootLower z)
    rw [Tao.syracuseValuationPNatList_add, p.valuation_eq, htail]
  terminal_eq := by
    rw [Nat.add_comm, Function.iterate_add_apply, p.terminal_eq,
      ndGeom2PredictableRootSideBoundedOvershootIncidenceSource_iterate
        hrootOdd hbaseNine hrootLower z]

@[simp] theorem NDGeom2RootSideSyracusePath.appendRootSideIncidence_depth
    {Label : Type*} {root base shift : Label → ℕ} {K source : ℕ}
    (hrootOdd : ∀ i, Odd (root i))
    (hbaseNine : ∀ i, 9 ≤ base i)
    (hrootLower : ∀ i, 16 ^ base i ≤ root i)
    (z : NDGeom2PredictableRootSideBoundedOvershootIncidence
      Label root base shift K)
    (p : NDGeom2RootSideSyracusePath source
      (ndGeom2PredictableRootSideBoundedOvershootIncidenceSource z)) :
    (p.appendRootSideIncidence hrootOdd hbaseNine hrootLower z).depth =
      p.depth + ndGeom2PredictableRootSideBoundedOvershootIncidenceDepth z :=
  rfl

@[simp] theorem NDGeom2RootSideSyracusePath.appendRootSideIncidence_word
    {Label : Type*} {root base shift : Label → ℕ} {K source : ℕ}
    (hrootOdd : ∀ i, Odd (root i))
    (hbaseNine : ∀ i, 9 ≤ base i)
    (hrootLower : ∀ i, 16 ^ base i ≤ root i)
    (z : NDGeom2PredictableRootSideBoundedOvershootIncidence
      Label root base shift K)
    (p : NDGeom2RootSideSyracusePath source
      (ndGeom2PredictableRootSideBoundedOvershootIncidenceSource z)) :
    (p.appendRootSideIncidence hrootOdd hbaseNine hrootLower z).word =
      p.word ++
        ndGeom2PredictableRootSideBoundedOvershootIncidenceChronologicalWord z :=
  rfl

/-- Fixed source and accumulated depth determine the physical chronological
valuation word. -/
theorem NDGeom2RootSideSyracusePath.word_eq_of_source_depth_eq
    {source₁ source₂ terminal₁ terminal₂ : ℕ}
    (p : NDGeom2RootSideSyracusePath source₁ terminal₁)
    (q : NDGeom2RootSideSyracusePath source₂ terminal₂)
    (hsource : source₁ = source₂) (hdepth : p.depth = q.depth) :
    p.word = q.word := by
  have hp := p.valuation_eq
  have hq := q.valuation_eq
  subst source₂
  rw [hdepth] at hp
  exact hp.symm.trans hq

/-! ## Physical path of a forward-presented history -/


/-! ## Fixed-clock proper-collision rigidity -/


/-! ## Successful-seed source rigidity -/


end

end PositiveDensity
end ND
end Collatz.L715
