import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Mixing.UniformLift

/-!
# L715 support: Mixing.AdjacentOneStep

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/Tao/Section6/AdjacentOneStep.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# One-Step Projective Oscillation

This leaf rewrites Syracuse oscillation as an L1 distance to a normalized
lower-level lift and proves the lossless one-step triangle inequality.  The
finite adjacent telescope and all rate summation remain separate consumers.
-/

open scoped BigOperators

namespace Collatz.L715
namespace Tao

noncomputable section

/-- Syracuse oscillation is the L1 distance from the ambient law to the
normalized lift of its projective lower-level marginal. -/
theorem syracFineScaleOscillation_eq_sum_abs_sub_uniformLift
    {m n : ℕ} (hmn : m ≤ n) :
    syracFineScaleOscillation m n =
      ∑ y : ZMod (3 ^ n),
        |syracPMFMassVector n y -
          taoZModPowUniformLift hmn (syracPMFMassVector m) y| := by
  unfold syracFineScaleOscillation taoZModPowOscillation
  change
    (∑ y : ZMod (3 ^ n),
      |syracPMFMassVector n y -
        zmodPowFiberAverage m n (syracPMFMassVector n) y|) = _
  rw [zmodPowFiberAverage_syracPMFMassVector_eq_uniformLift hmn]

/-- Oscillation between one level and itself vanishes. -/
@[simp] theorem syracFineScaleOscillation_self (n : ℕ) :
    syracFineScaleOscillation n n = 0 := by
  rw [syracFineScaleOscillation_eq_sum_abs_sub_uniformLift (le_refl n)]
  rw [taoZModPowUniformLift_refl]
  simp

/-- Signed differences decompose exactly through one normalized intermediate
level. -/
theorem sub_uniformLift_trans_pointwise
    {r s n : ℕ} (hrs : r ≤ s) (hsn : s ≤ n)
    (c : ZMod (3 ^ n) → ℝ)
    (d : ZMod (3 ^ s) → ℝ)
    (e : ZMod (3 ^ r) → ℝ) (y : ZMod (3 ^ n)) :
    c y - taoZModPowUniformLift (hrs.trans hsn) e y =
      (c y - taoZModPowUniformLift hsn d y) +
        taoZModPowUniformLift hsn
          (fun x => d x - taoZModPowUniformLift hrs e x) y := by
  rw [congrFun (taoZModPowUniformLift_sub hsn d
    (taoZModPowUniformLift hrs e)) y]
  rw [congrFun (taoZModPowUniformLift_trans hrs hsn e) y]
  ring

/-- Exact lift isometry and pointwise triangle give the lossless projective
L1 triangle through an intermediate level. -/
theorem sum_abs_sub_uniformLift_trans_le
    {r s n : ℕ} (hrs : r ≤ s) (hsn : s ≤ n)
    (c : ZMod (3 ^ n) → ℝ)
    (d : ZMod (3 ^ s) → ℝ)
    (e : ZMod (3 ^ r) → ℝ) :
    (∑ y : ZMod (3 ^ n),
      |c y - taoZModPowUniformLift (hrs.trans hsn) e y|) ≤
      (∑ x : ZMod (3 ^ s),
        |d x - taoZModPowUniformLift hrs e x|) +
        ∑ y : ZMod (3 ^ n),
          |c y - taoZModPowUniformLift hsn d y| := by
  calc
    (∑ y : ZMod (3 ^ n),
        |c y - taoZModPowUniformLift (hrs.trans hsn) e y|) =
      ∑ y : ZMod (3 ^ n),
        |(c y - taoZModPowUniformLift hsn d y) +
          taoZModPowUniformLift hsn
            (fun x => d x - taoZModPowUniformLift hrs e x) y| := by
      apply Finset.sum_congr rfl
      intro y hy
      rw [sub_uniformLift_trans_pointwise hrs hsn c d e y]
    _ ≤ ∑ y : ZMod (3 ^ n),
        (|c y - taoZModPowUniformLift hsn d y| +
          |taoZModPowUniformLift hsn
            (fun x => d x - taoZModPowUniformLift hrs e x) y|) := by
      apply Finset.sum_le_sum
      intro y hy
      exact abs_add_le _ _
    _ = (∑ y : ZMod (3 ^ n),
          |c y - taoZModPowUniformLift hsn d y|) +
        ∑ y : ZMod (3 ^ n),
          |taoZModPowUniformLift hsn
            (fun x => d x - taoZModPowUniformLift hrs e x) y| := by
      rw [Finset.sum_add_distrib]
    _ = (∑ y : ZMod (3 ^ n),
          |c y - taoZModPowUniformLift hsn d y|) +
        ∑ x : ZMod (3 ^ s),
          |d x - taoZModPowUniformLift hrs e x| := by
      rw [taoZModPowUniformLift_sum_abs]
    _ = (∑ x : ZMod (3 ^ s),
          |d x - taoZModPowUniformLift hrs e x|) +
        ∑ y : ZMod (3 ^ n),
          |c y - taoZModPowUniformLift hsn d y| := by
      rw [add_comm]

/-- Projective Syracuse oscillations satisfy the lossless three-level
triangle inequality. -/
theorem syracFineScaleOscillation_le_add
    {r s n : ℕ} (hrs : r ≤ s) (hsn : s ≤ n) :
    syracFineScaleOscillation r n ≤
      syracFineScaleOscillation r s +
        syracFineScaleOscillation s n := by
  rw [syracFineScaleOscillation_eq_sum_abs_sub_uniformLift
      (hrs.trans hsn),
    syracFineScaleOscillation_eq_sum_abs_sub_uniformLift hrs,
    syracFineScaleOscillation_eq_sum_abs_sub_uniformLift hsn]
  exact sum_abs_sub_uniformLift_trans_le hrs hsn
    (syracPMFMassVector n) (syracPMFMassVector s)
      (syracPMFMassVector r)

/-- One adjacent projective step.  This is the induction step for the later
finite telescope. -/
theorem syracFineScaleOscillation_succ_le_add
    {m n : ℕ} (hmn : m ≤ n) :
    syracFineScaleOscillation m (n + 1) ≤
      syracFineScaleOscillation m n +
        syracFineScaleOscillation n (n + 1) :=
  syracFineScaleOscillation_le_add hmn (Nat.le_succ n)


end

end Tao
end Collatz.L715
