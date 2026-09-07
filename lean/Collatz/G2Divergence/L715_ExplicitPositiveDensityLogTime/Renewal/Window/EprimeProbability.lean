import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.Window.PostStoppedKernel

/-!
# L715 support: Renewal.Window.EprimeProbability

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/Tao/Renewal/Lemma710EprimeProbability.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Lemma 7.10 Exceptional-Event Probability Socket

This module records a narrow probability-budget interface for Tao's Lemma
7.10 exceptional-event estimate `(7.61)`.

The interface keeps `(7.61)` separate from the one-center kernel-window route
for `(7.62)`: the exceptional event is bounded by residual mass, the two
first-passage `(7.48)` marginals, and the two post-`k` Lemma 2.2 tail inputs.
It does not prove Lemma 2.2, Lemma 7.7, `(7.48)`, parameter absorption, or
Lemma 7.10.
-/

namespace Collatz.L715
namespace Tao

namespace TaoSection7Lemma710

/-- The source-side exceptional event `E'`, as the union of vertical and horizontal alternatives. -/
def EprimeSourceEvent
    (start : TaoSection7RenewalPoint) (old : TaoSection7Triangle)
    (horizontalCenter verticalSourceThreshold horizontalSourceThreshold : ℝ)
    (full : List TaoSection7RenewalPoint) : Prop :=
  EprimeVerticalSourceEvent start old verticalSourceThreshold full ∨
    EprimeHorizontalSourceEvent start horizontalCenter horizontalSourceThreshold full


end TaoSection7Lemma710

end Tao
end Collatz.L715
