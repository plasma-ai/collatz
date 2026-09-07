import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.Cases.One.White

/-!
# L715 support: Renewal.Cases.Two.EndpointSplit

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/Tao/Renewal/Prop78Case2EndpointSplit.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Proposition 7.8 Case 2 Endpoint Split

This proof leaf repairs the endpoint-gain step after Tao's stopped identity.
At a white endpoint with sufficiently large remaining horizontal level, the
uniform Case 1 theorem supplies the required half-discount.  The three
complementary branches are kept explicit for the later canonical
first-passage tail and white-exit estimates.
-/

namespace Collatz.L715
namespace Tao

/-- A horizontal advance below the current level produces the exact boundary
at the remaining level. -/
theorem taoSection7QmBoundary_of_horizontalAdvance
    {J m r : ℕ} {p q : TaoSection7RenewalPoint}
    (hp : taoSection7QmBoundary J m p)
    (hjq : (q.j : ℕ) = (p.j : ℕ) + r)
    (hr : r < m) :
    taoSection7QmBoundary J (m - r) q := by
  unfold taoSection7QmBoundary at *
  omega


end Tao
end Collatz.L715
