import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Transfer.RootSide.UniformFloorUnitChildTerminalPrefixCode

/-!
# L715 support: Transfer.RootSide.UniformFloorTerminalHighExitAggregation

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/ND/PositiveDensity/Geom2ShiftedWideSymmetricRootSideUniformFloorTerminalHighExitAggregation.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# All-generation high-exit aggregation on the prescribed-floor carrier

The slow common-floor recurrence has a literal first-nonunit terminal history.
The prefix-code theorem makes its `(frozen owner, public source)` coordinate
injective across all generations.  This file retains the generation-local
high-killed predicate and proves the complementary weight statement: terminal
source times the complete history weight is bounded by the frozen seed source
potential.

For a finite generation horizon these two statements let all high-exit layers
be summed before taking a source image.  The intended conclusion is one frozen
seed potential times the harmonic mass of the union of public sources, rather
than a sum of stagewise products.  No source-scale localization, covariance
bound, or density conclusion is asserted here.
-/

namespace Collatz.L715
namespace ND
namespace PositiveDensity

open scoped BigOperators

noncomputable section

/-! ## One unit edge preserves source potential -/

theorem ndGeom2PredictableRootSideUnitChildIncidence_source_mul_weight_le_parent
    {Label : Type*} {Labels : Finset Label} {root : Label → ℕ}
    {b a K : ℕ} (outerWeight : Label → ℝ)
    (hweight : ∀ i ∈ Labels, 0 ≤ outerWeight i)
    (hrootOdd : ∀ i, Odd (root i))
    (hb : 9 ≤ b)
    (hrootLower : ∀ i, 16 ^ b ≤ root i)
    (z : NDGeom2PredictableRootSideUnitChildIncidence
      Labels root b a K) :
    (ndGeom2PredictableRootSideUnitChildIncidenceSource z : ℝ) *
        ndGeom2PredictableRootSideUnitChildIncidenceWeight outerWeight z ≤
      (root (ndGeom2PredictableRootSideUnitChildIncidenceLabel z) : ℝ) *
        outerWeight (ndGeom2PredictableRootSideUnitChildIncidenceLabel z) := by
  let physical :=
    ndGeom2PredictableRootSideUnitChildIncidence.toPhysical z
  let i := ndGeom2PredictableRootSideUnitChildIncidenceLabel z
  have hwi : 0 ≤ outerWeight i := hweight z.1.1 z.1.2
  have hedge :=
    ndGeom2PredictableRootSideBoundedOvershootIncidence_source_mul_atom_le_root
      hrootOdd (fun _ => hb) hrootLower physical
  change
    (ndGeom2PredictableRootSideBoundedOvershootIncidenceSource physical : ℝ) *
        (outerWeight i *
          ndGeom2PredictableRootSideBoundedOvershootIncidenceAtom physical) ≤
      (root i : ℝ) * outerWeight i
  calc
    (ndGeom2PredictableRootSideBoundedOvershootIncidenceSource physical : ℝ) *
          (outerWeight i *
            ndGeom2PredictableRootSideBoundedOvershootIncidenceAtom physical) =
        outerWeight i *
          ((ndGeom2PredictableRootSideBoundedOvershootIncidenceSource physical : ℝ) *
            ndGeom2PredictableRootSideBoundedOvershootIncidenceAtom physical) := by
      ring
    _ ≤ outerWeight i * (root i : ℝ) :=
      mul_le_mul_of_nonneg_left hedge hwi
    _ = (root i : ℝ) * outerWeight i := by ring

/-! ## Whole retained unit history -/


/-! ## Finite terminal carrier and its literal high weight -/


/-! ## Exact finite-generation Fubini -/


/-! ## Positive histories, public-source image, and cell measure -/


set_option maxHeartbeats 3000000 in

/-! ## Fixed-clock public-source image -/


set_option maxHeartbeats 3000000 in


set_option maxHeartbeats 3000000 in

end

end PositiveDensity
end ND
end Collatz.L715
