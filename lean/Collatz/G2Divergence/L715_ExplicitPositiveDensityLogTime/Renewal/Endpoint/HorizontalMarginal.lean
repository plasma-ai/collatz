import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Fourier.Geometry
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Probability.Finite
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.Window.EprimeProbability
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.Window.KernelWindow
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.Window.PostStoppedKernel
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.Endpoint.PotentialCore
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Mixing.Corollary63

/-!
# L715 support: Renewal.Endpoint.HorizontalMarginal

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/Tao/Renewal/Lemma77HorizontalMarginal.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Lemma 7.7 Horizontal-Marginal Event Bound Surface

This module names the horizontal marginal event used by the Lemma 7.7
canonical-bin source-fiber route and proves the finite summation step from
vertical endpoint fibers to that horizontal marginal.

It names the relative vertical overshoot coordinate, but does not prove Tao's
relative first-passage endpoint law, the vertical overshoot estimates, or the
positive-side/rounding comparison to the exact kernel summand.  Those remain
explicit inputs to the checked summation consumer below.
-/

namespace Collatz.L715
namespace Tao

open scoped BigOperators

noncomputable section

namespace TaoSection7Lemma77


/--
Vertical overshoot above Tao's first-passage threshold in relative
coordinates.

If `s = l_Delta - l` and `ell = l' - l`, then this is `l' - l_Delta`.
-/
def relativeVerticalOvershoot (s : ℕ) (ell : ℤ) : ℤ :=
  ell - (s : ℤ)


/-- Positivity of the overshoot is the shifted support condition `s < ell`. -/
theorem relativeVerticalOvershoot_pos_of_lt
    {s : ℕ} {ell : ℤ} (hlt : (s : ℤ) < ell) :
    0 < relativeVerticalOvershoot s ell := by
  exact sub_pos.mpr hlt


end TaoSection7Lemma77

end

end Tao
end Collatz.L715
