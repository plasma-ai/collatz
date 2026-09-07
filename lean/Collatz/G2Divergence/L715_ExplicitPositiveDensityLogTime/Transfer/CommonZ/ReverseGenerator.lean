import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.Basic
import Mathlib.Algebra.BigOperators.Field

/-!
# L715 support: Transfer.CommonZ.ReverseGenerator

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/ND/PositiveDensity/CommonZReverseGenerator.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Labelled reverse Common-Z generator

This file records the positive one-edge algebra needed by the fine-conductor
`OCG` route.  The edge carrier is labelled: two histories which happen to
visit the same natural number remain two different summands.  This is
important for the literal A5 occupation law.

The statements here do not match the labelled carrier to the A5 source
mixture and do not prove the event-relative fine-conductor estimate.  They
only isolate the exact favorable sign and its relative defect.
-/

namespace Collatz.L715
namespace ND
namespace PositiveDensity

open scoped BigOperators

noncomputable section

/-- A labelled genuine reverse Syracuse edge.  Its affine equation says that
`source` maps to `target` after stripping exactly `exponent` powers of two.
No quotient by the natural-number value of either endpoint is taken. -/
structure NDCommonZReverseEdge where
  source : ℕ
  target : ℕ
  exponent : ℕ
  source_pos : 0 < source
  target_pos : 0 < target
  affine : 2 ^ exponent * target = 3 * source + 1

/-- Reciprocal Common-Z weight carried by the source of an edge at conductor
`q`. -/
def ndCommonZEdgeSourceWeight (q : ℕ) (e : NDCommonZReverseEdge) : ℝ :=
  (3 : ℝ) ^ q / (e.source : ℝ)

/-- The parent coefficient transported through the geometric valuation
weight on a reverse edge. -/
def ndCommonZEdgeTransportedWeight (q : ℕ)
    (e : NDCommonZReverseEdge) : ℝ :=
  (3 : ℝ) ^ (q + 1) /
    ((2 : ℝ) ^ e.exponent * (e.target : ℝ))

/-- The positive reciprocal defect left by lowering the conductor across one
reverse edge. -/
def ndCommonZEdgeDefect (q : ℕ) (e : NDCommonZReverseEdge) : ℝ :=
  (3 : ℝ) ^ q /
    ((e.source : ℝ) * (3 * (e.source : ℝ) + 1))


theorem ndCommonZEdgeDefect_nonneg
    (q : ℕ) (e : NDCommonZReverseEdge) :
    0 ≤ ndCommonZEdgeDefect q e := by
  unfold ndCommonZEdgeDefect
  positivity

/-- Exact one-edge Common-Z generator identity. -/
theorem ndCommonZEdge_source_eq_transport_add_defect
    (q : ℕ) (e : NDCommonZReverseEdge) :
    ndCommonZEdgeSourceWeight q e =
      ndCommonZEdgeTransportedWeight q e +
        ndCommonZEdgeDefect q e := by
  have haffine :
      (2 : ℝ) ^ e.exponent * (e.target : ℝ) =
        3 * (e.source : ℝ) + 1 := by
    exact_mod_cast e.affine
  unfold ndCommonZEdgeSourceWeight ndCommonZEdgeTransportedWeight
    ndCommonZEdgeDefect
  rw [haffine]
  have hsv : (e.source : ℝ) ≠ 0 := by
    exact_mod_cast (Nat.ne_of_gt e.source_pos)
  have hden : 3 * (e.source : ℝ) + 1 ≠ 0 := by positivity
  field_simp [hsv, hden]
  ring


/-- Every positive odd natural number supplies a canonical labelled reverse
edge to its actual Syracuse image. -/
def ndCommonZActualReverseEdge (v : ℕ) (hv : 0 < v) :
    NDCommonZReverseEdge where
  source := v
  target := Tao.syracuse v
  exponent := Tao.syracuseExponent v
  source_pos := hv
  target_pos := Tao.syracuse_pos v
  affine := Tao.two_pow_syracuseExponent_mul_syracuse v


end

end PositiveDensity
end ND
end Collatz.L715
