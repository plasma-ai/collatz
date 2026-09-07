import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.Holds.Expectation
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.Holds.IID
import Mathlib.Tactic

/-!
# L715 support: Renewal.Recursion.Expectation

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/Tao/Renewal/QExpectation.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Section 7 Q Expectation Vocabulary

This module adds finite-support and full-Hold expectation vocabulary for a
supplied Section 7 `Q` function.  It deliberately avoids proving existence of a
bounded fixed point: `Q := 0` would make such an existence theorem vacuous and
would not be Tao's actual infinite product.
-/

open scoped BigOperators

namespace Collatz.L715
namespace Tao

def TaoSection7QBounded01
    (Q : TaoSection7RenewalPoint → ℝ) : Prop :=
  ∀ p, 0 ≤ Q p ∧ Q p ≤ 1


noncomputable def taoSection7FullHoldQRecursionRHS
    (epsilon : ℝ) (W : TaoSection7RenewalPoint → Prop)
    (Q : TaoSection7RenewalPoint → ℝ)
    (p : TaoSection7RenewalPoint) : ℝ :=
  taoSection7QWhiteFactor epsilon W p *
    taoSection7HoldExpectationFull (fun h => Q (p + h))


end Tao
end Collatz.L715
