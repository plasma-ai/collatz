import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.Cases.Two.EndpointSplit
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.Cases.Two.Geometry

/-!
# L715 support: Renewal.Cases.Two.Pointwise

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/Tao/Renewal/Prop78Case2Pointwise.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Proposition 7.8 Case 2 Pointwise Endpoint Bounds

This leaf gives every supported canonical endpoint the ordinary previous-tail
bound.  On the strict localized window, the active-cover collar and endpoint
split improve that bound by the required half-discount.
-/

namespace Collatz.L715
namespace Tao

noncomputable section

open TaoSection7Lemma77

/-- Ordinary previous-tail bound for every positive relative endpoint.

This includes endpoints with horizontal displacement at least `m`: saturated
subtraction makes their inverse-power factor equal to one.
-/
theorem taoSection7SourceActualQ_relativeEndpoint_le_case1InvPow_mul_qmPrev
    {n A m : ℕ} {xi : ZMod (3 ^ n)} {epsilon : ℝ}
    (hepsilon : 0 ≤ epsilon)
    {start : TaoSection7RenewalPoint} {r : ℕ+} {ell : ℤ}
    (hstart : taoSection7QmBoundary (n / 2) m start) :
    taoSection7SourceActualQ n xi epsilon
        (lemma77RenewalPointOfRelativeEndpoint start ((r : ℕ), ell)) ≤
      taoSection7Case1InvPow A m r *
        taoSection7SourceActualQmAtCutoff n A (m - 1) xi epsilon := by
  let h : TaoSection7RenewalPoint := { j := r, l := ell }
  have habs :
      lemma77RenewalPointOfRelativeEndpoint start ((r : ℕ), ell) =
        start + h := by
    ext
    · apply PNat.eq
      simp [h]
    · simp [h]
  rw [habs]
  simpa [h] using
    (taoSection7SourceActualQ_add_hold_le_case1InvPow_mul_qmPrev
      (n := n) (A := A) (m := m) (xi := xi)
      (epsilon := epsilon) hepsilon hstart h)


end

end Tao
end Collatz.L715
