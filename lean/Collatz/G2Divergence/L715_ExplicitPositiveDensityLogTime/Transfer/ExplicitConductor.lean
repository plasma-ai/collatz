import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Counting.Terminal.DepthShiftCensus

/-!
# L715 support: Transfer.ExplicitConductor

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/ND/PositiveDensity/Geom2ShiftedWideSymmetricExplicitConductor.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Supplied square-budget conductor on the literal guarded terminal carrier

This is a quantitative interface, NOT an explicit numerical density pair.
The numerical mixing bound, seed potential, positive good marked margin and
its starting generation are supplied visibly. No existential constant or
convergence threshold is selected inside these declarations.
-/

namespace Collatz.L715.ND.PositiveDensity
noncomputable section

/-- The exact full-Haar, unit-normalized quadratic mixing hypothesis at one
fixed supplied conductor, uniformly over all finer conductors. -/
def ndExplicitQuadraticMixingAt (Cmix : ℝ) (m : ℕ) : Prop :=
  ∀ k : ℕ, ∀ hmk : m ≤ k,
    ndTernaryUniformMean k (fun y => |ndSyracuseUnitReferenceDensity k y -
      ndSyracuseUnitReferenceDensity m (Tao.taoZModThreeProjection hmk y)|) ≤
        Cmix / (m : ℝ) ^ 2

/-- Integer-square certificates pay the literal unmarking error. -/
theorem explicitConductor_error_le_half {P Cmix a : ℝ} {m : ℕ}
    (hm : 1 ≤ m) (hsquare : 88 * P * Cmix ≤ a * (m : ℝ) ^ 2) :
    44 * P * (Cmix / (m : ℝ) ^ 2) ≤ a / 2 := by
  have hmPos : (0 : ℝ) < m := by exact_mod_cast (by omega : 0 < m)
  rw [← mul_div_assoc]
  apply (div_le_iff₀ (by positivity : (0 : ℝ) < (m : ℝ) ^ 2)).2
  linarith only [hsquare]


namespace NDGeom2ShiftedWideSymmetricRootSideUniformFloorState


end NDGeom2ShiftedWideSymmetricRootSideUniformFloorState
end
end Collatz.L715.ND.PositiveDensity
