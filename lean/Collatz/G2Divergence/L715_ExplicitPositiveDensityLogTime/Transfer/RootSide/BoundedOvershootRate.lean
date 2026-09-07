import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Transfer.BoundedOvershootPhysicalIncidence

/-!
# L715 support: Transfer.RootSide.BoundedOvershootRate

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/ND/PositiveDensity/Geom2ShiftedWideSymmetricRootSideBoundedOvershootRate.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Root-side shifted-wide bounded-overshoot rate

The existing shifted-wide physical packet tests least crossing on the
chronological valuation word from a new source back to its retained root.
That orientation is excellent for physical decoding, but it is not a
stopping rule when a complete history is exposed outwards from the frozen
root: legal terminal cuts are suffixes of the chronological word and need
not be unique.

This file tests the same shifted-wide event on the root-side word and decodes
the physical chronological word as its reverse.  Fixed-length Geom(2) mass
and total valuation are invariant under reversal.  The root residue is now
the Section-7 offset of the exposed root-side word, equivalently the affine
offset of its chronological reverse.

The result is rate-bearing.  Its Haar mean is the same explicit near-one
bounded-overshoot probability, and arbitrary outer labels retain one common
denominator with a separate signed root-sampling covariance.  Every selected
atom also decodes to an actual odd Syracuse source in the same fixed-aspect
physical shell.  No covariance bound, iteration, history injectivity, public
count, or density conclusion is asserted here.
-/

namespace Collatz.L715
namespace ND
namespace PositiveDensity

open scoped BigOperators

noncomputable section

/-! ## Root-side affine density -/


/-! ## Original-denominator selected/reference split -/


/-! ## Actual physical source of one root-side atom -/

/-- Reversing a complete root-side word preserves the shifted hit at its full
depth.  Earlier prefix behavior is intentionally not claimed to be reversal
invariant. -/
theorem ndGeom2ShiftedWideSymmetricHit_reverse_of_length
    {b a s : ℕ} {rootSide : List ℕ+}
    (hlen : rootSide.length = s)
    (hhit : ndGeom2ShiftedWideSymmetricHit b a s rootSide) :
    ndGeom2ShiftedWideSymmetricHit b a s rootSide.reverse := by
  have htake : rootSide.take s = rootSide := by
    rw [← hlen]
    exact List.take_length
  have htakeReverse : rootSide.reverse.take s = rootSide.reverse := by
    rw [← hlen, ← List.length_reverse]
    exact List.take_length
  unfold ndGeom2ShiftedWideSymmetricHit at hhit ⊢
  rw [htake] at hhit
  rw [htakeReverse, Tao.taoTupleWeight_reverse]
  exact hhit

/-- Reversal preserves the full-word bounded-overshoot inequality. -/
theorem ndGeom2ShiftedWideSymmetricBoundedOvershoot_reverse
    (b a s K : ℕ) (rootSide : List ℕ+) :
    ndGeom2ShiftedWideSymmetricBoundedOvershoot b a s K rootSide.reverse ↔
      ndGeom2ShiftedWideSymmetricBoundedOvershoot b a s K rootSide := by
  unfold ndGeom2ShiftedWideSymmetricBoundedOvershoot
  rw [Tao.taoTupleWeight_reverse]


end

end PositiveDensity
end ND
end Collatz.L715
