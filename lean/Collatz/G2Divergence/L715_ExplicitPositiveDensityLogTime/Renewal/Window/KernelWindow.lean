import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Fourier.Geometry
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Probability.Finite
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.Holds.StoppedTail
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.SeparatedWindow.Sum

/-!
# L715 support: Renewal.Window.KernelWindow

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/Tao/Renewal/Lemma710KernelWindow.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



namespace Collatz.L715
namespace Tao

open scoped BigOperators

noncomputable section

namespace TaoSection7Lemma710

/-!
# Lemma 7.10 One-Center Kernel Window Socket

This module names the finite probability/summation interface needed after
deterministic `NearSigma` localization in Tao Lemma 7.10.  It deliberately does
not prove the one-center kernel estimate `(7.48)` or any stopped-tail law.
-/

/--
Squared-distance proximity to a center implies membership in the horizontal
integer window around that center.  This is the deterministic projection from
the two-dimensional `NearSigma` geometry to the one-dimensional `j`-kernel
summation surface.
-/
theorem j_mem_intWindow_of_distSq_le
    {R : ℕ} {p q : TaoSection7Point}
    (h : p.distSq q ≤ (R : ℝ) ^ 2) :
    (((p.j : ℕ) : ℤ) ∈
      taoSection7IntIccWindow R (((q.j : ℕ) : ℤ))) := by
  rw [mem_taoSection7IntIccWindow]
  have hsq_horiz :
      (p.jReal - q.jReal) ^ 2 ≤ (R : ℝ) ^ 2 := by
    have hv : 0 ≤ (p.lReal - q.lReal) ^ 2 := sq_nonneg _
    dsimp [TaoSection7Point.distSq] at h
    nlinarith
  have hR : 0 ≤ (R : ℝ) := by positivity
  have hbounds := abs_le_of_sq_le_sq' hsq_horiz hR
  constructor
  · have hleft_real :
        ((q.j : ℕ) : ℝ) - (R : ℝ) ≤ ((p.j : ℕ) : ℝ) := by
      dsimp [TaoSection7Point.jReal] at hbounds
      linarith
    exact_mod_cast hleft_real
  · have hright_real :
        ((p.j : ℕ) : ℝ) ≤ ((q.j : ℕ) : ℝ) + (R : ℝ) := by
      dsimp [TaoSection7Point.jReal] at hbounds
      linarith
    exact_mod_cast hright_real


end TaoSection7Lemma710

end

end Tao
end Collatz.L715
