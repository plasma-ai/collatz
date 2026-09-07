import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.Holds.StoppedTail
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.Endpoint.HorizontalMarginal

/-!
# L715 support: Renewal.Endpoint.FirstPassageEndpoint

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/Tao/Renewal/Lemma77FirstPassageEndpoint.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Lemma 7.7 pointwise endpoint kernel

Defines the centered horizontal displacement and a pointwise endpoint kernel
for Lemma 7.7. These definitions specify comparison functions; this module
contains no probability estimate for the first-passage law.
-/

namespace Collatz.L715
namespace Tao

noncomputable section

namespace TaoSection7Lemma77

/-- Horizontal displacement from Tao's Lemma 7.7 center `s / 4`. -/
def lemma77CenteredHorizontalDisplacement (s r : ℕ) : ℝ :=
  (r : ℝ) - (s : ℝ) / 4

/--
Pointwise endpoint kernel shape for the Lemma 7.7 first-passage law.

The horizontal factor is centered at `s / 4`; the vertical factor is evaluated
at the shifted overshoot `ell - s`, supplied by `relativeVerticalOvershoot`.
This is a target kernel vocabulary, not an analytic estimate.
-/
def lemma77PointwiseEndpointKernel
    (A B C D : ℝ) (s r : ℕ) (overshoot : ℤ) : ℝ :=
  C * ((1 + (s : ℝ)) ^ (-(1 / 2 : ℝ))) *
    (Real.exp
        (-A * ((lemma77CenteredHorizontalDisplacement s r) ^ 2 /
          (1 + (s : ℝ)))) +
      Real.exp (-B * |lemma77CenteredHorizontalDisplacement s r|)) *
    Real.exp (-D * (overshoot : ℝ))


end TaoSection7Lemma77

end

end Tao
end Collatz.L715
