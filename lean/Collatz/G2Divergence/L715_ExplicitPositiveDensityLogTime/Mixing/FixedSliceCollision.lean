import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Mixing.AmbientTailDecay
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Mixing.FiniteFourierCollision
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Mixing.GatedSourceConvolution
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Mixing.HeadSubmass

/-!
# L715 support: Mixing.FixedSliceCollision

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/Tao/Section6/FixedSliceCollision.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Section 6 Fixed-Slice Collision

This leaf combines the exact gated source convolution, reduced-conductor tail
decay, and the fixed-head collision cap.  It proves the squared oscillation
bound for one fixed `k,l` slice and leaves concentration and slice summation
to later modules.
-/

open scoped BigOperators

namespace Collatz.L715
namespace Tao

noncomputable section

/-- Exact fixed-slice Fourier collision bound from an explicit head L2 cap.
There is exactly one ambient factor `3^n`. -/
theorem taoSection6FixedSliceOscillation_sq_le
    {B : ℕ} {C : ℝ}
    (hdecay : syracPMFPrimitivePolynomialDecayAt B C)
    (hC : 0 ≤ C)
    {CA : ℝ} {T k l m : ℕ}
    (hmn : m ≤ T + (k + 1))
    (hhead : k + 1 ≤ m)
    (hm : 9 * (T + (k + 1)) ≤ 10 * m)
    (hk : 20 * k ≤ 17 * (T + (k + 1)))
    (hheadL2 :
      (∑ y : ZMod (3 ^ (T + (k + 1))),
        (taoSection6HeadSubmass CA (T + (k + 1)) k l y) ^ 2) ≤
          (1 / 2 : ℝ) ^ l) :
    taoZModPowOscillation m (T + (k + 1))
        (taoSection6GatedSourceSubmass CA T k l) ^ 2 ≤
      (taoSection6TailDecayDelta C B (T + (k + 1))) ^ 2 *
        (((3 ^ (T + (k + 1)) : ℕ) : ℝ)) *
        (1 / 2 : ℝ) ^ l := by
  let tau : ZMod (3 ^ (T + (k + 1))) → ℝ := fun z =>
    (taoSection6AmbientTailPMF (k + 1) T l z).toReal
  have hsource :
      taoSection6GatedSourceSubmass CA T k l =
        taoZModRawConvolution
          (taoSection6HeadSubmass CA (T + (k + 1)) k l) tau := by
    funext x
    simpa [tau] using
      taoSection6GatedSourceSubmass_eq_rawConvolution CA T k l x
  rw [hsource]
  have htail : ∀ xi : ZMod (3 ^ (T + (k + 1))),
      ¬zmodThreePowMultiple
          (T + (k + 1)) (T + (k + 1) - m) xi →
        ‖ZMod.dft (fun x => ((tau x : ℝ) : ℂ)) xi‖ ≤
          taoSection6TailDecayDelta C B (T + (k + 1)) := by
    intro xi hxi
    exact hdecay.dft_taoSection6AmbientTailPMF_le
        hC hhead hm hk xi hxi
  have hcollision :=
    taoZModPowOscillation_rawConvolution_sq_le
      hmn
      (taoSection6HeadSubmass CA (T + (k + 1)) k l)
      tau
      (taoSection6TailDecayDelta_nonneg hC B (T + (k + 1)))
      htail
  calc
    taoZModPowOscillation m (T + (k + 1))
        (taoZModRawConvolution
          (taoSection6HeadSubmass CA (T + (k + 1)) k l)
          tau) ^ 2 ≤
      (taoSection6TailDecayDelta C B (T + (k + 1))) ^ 2 *
        (((3 ^ (T + (k + 1)) : ℕ) : ℝ)) *
        ∑ y : ZMod (3 ^ (T + (k + 1))),
          (taoSection6HeadSubmass CA (T + (k + 1)) k l y) ^ 2 :=
      hcollision
    _ ≤ (taoSection6TailDecayDelta C B (T + (k + 1))) ^ 2 *
        (((3 ^ (T + (k + 1)) : ℕ) : ℝ)) *
        (1 / 2 : ℝ) ^ l := by
      exact mul_le_mul_of_nonneg_left hheadL2
        (mul_nonneg (sq_nonneg _) (by positivity))


end

end Tao
end Collatz.L715
