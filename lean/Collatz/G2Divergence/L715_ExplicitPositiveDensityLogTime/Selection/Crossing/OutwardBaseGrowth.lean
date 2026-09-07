import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Transfer.BoundedOvershootPhysicalIncidence

/-!
# L715 support: Selection.Crossing.OutwardBaseGrowth

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/ND/PositiveDensity/Geom2ShiftedWideSymmetricOutwardBaseGrowth.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Uniform outward base growth for shifted symmetric incidences

The shifted symmetric packet was introduced to obtain an exponentially
near-one crossing law over a linearly wide family of physical scales.  This
file records the complementary all-depth fact: every bounded-overshoot
physical incidence, even at the lowest allowed shift, increases the
root-derived dyadic base by a fixed fraction.

The proof uses the literal decoded source and the exact physical-shell
inequality.  No label, word, root, or weight is projected out, and no
probability or covariance estimate is used.  The conclusion is intended for
a regenerative height-bin consumer: along any iterated chain of such
incidences, the base grows geometrically, so exponentially small base errors
are summable.  This file does not construct that iteration or bound its
selected/reference covariance.
-/

namespace Collatz.L715
namespace ND
namespace PositiveDensity

noncomputable section

/-! ## Arithmetic room in the lowest shifted shell -/

/-- A convenient rational upper bound for the allowed signed-shift radius.
The exact asymptotic coefficient is smaller; this deliberately coarse form
is chosen so that all later power comparisons remain integral. -/
theorem ten_mul_ndGeom2ShiftedWideSymmetricShiftRadius_le_three_mul_add_five
    {b : ℕ} (hb : 200 ≤ b) :
    10 * ndGeom2ShiftedWideSymmetricShiftRadius b ≤ 3 * b + 5 := by
  let w := ndGeom2ShiftedWideSymmetricWidth b
  let m := ndGeom2ShiftedWideSymmetricMarginNat b
  let c := ndBalancedTotal w
  let g := ndGeom2ShiftedWideSymmetricGap b
  let r := ndGeom2ShiftedWideSymmetricShiftRadius b
  have hcLower : w + w / 2 ≤ c := by
    simpa only [c] using add_half_le_ndBalancedTotal w
  have hgap : g + c = 2 * w := by
    dsimp only [g, c, w]
    unfold ndGeom2ShiftedWideSymmetricGap
    exact Nat.sub_add_cancel
      (ndBalancedTotal_le_two_mul
        (ndGeom2ShiftedWideSymmetricWidth b))
  have hr : r + 2 * m = g := by
    simpa only [r, g, m] using
      ndGeom2ShiftedWideSymmetricShiftRadius_add_two_margin hb
  have hw : 5 * w ≤ 3 * b := by
    dsimp only [w]
    unfold ndGeom2ShiftedWideSymmetricWidth
    omega
  omega

/-- The elementary exponent budget behind outward growth.  It simultaneously
pays the worst allowed negative shift, the ternary denominator, rounding,
and one extra hundredth of the parent root base. -/
theorem
    ndGeom2ShiftedWideSymmetric_outwardGrowth_exponent_budget
    {b : ℕ} (hb : 200 ≤ b) :
    2 + ndGeom2ShiftedWideSymmetricShiftRadius b +
          ndBalancedTotal b + 4 * (b + b / 100) ≤
      6 * b := by
  have hr :=
    ten_mul_ndGeom2ShiftedWideSymmetricShiftRadius_le_three_mul_add_five hb
  have hc := five_mul_ndBalancedTotal_le_eight_mul_add_five b
  have hq := Nat.div_mul_le_self b 100
  omega

/-- At the bottom of the complete shifted interval, the physical-shell
denominator still leaves enough room for a `1/100` increase in root base. -/
theorem
    four_mul_twoPowShiftRadius_mul_threePow_mul_sixteenPow_base_add_oneHundredth_le_sixtyFourPow
    {b : ℕ} (hb : 200 ≤ b) :
    4 * 2 ^ ndGeom2ShiftedWideSymmetricShiftRadius b * 3 ^ b *
          16 ^ (b + b / 100) ≤
      64 ^ b := by
  let r := ndGeom2ShiftedWideSymmetricShiftRadius b
  let c := ndBalancedTotal b
  have hthree : 3 ^ b ≤ 2 ^ c := by
    simpa only [c] using three_pow_le_two_pow_ndBalancedTotal b
  have hexp : 2 + r + c + 4 * (b + b / 100) ≤ 6 * b := by
    simpa only [r, c] using
      ndGeom2ShiftedWideSymmetric_outwardGrowth_exponent_budget hb
  calc
    4 * 2 ^ r * 3 ^ b * 16 ^ (b + b / 100) ≤
        4 * 2 ^ r * 2 ^ c * 16 ^ (b + b / 100) := by
      gcongr
    _ = 2 ^ (2 + r + c + 4 * (b + b / 100)) := by
      norm_num only [pow_add, pow_mul]
    _ ≤ 2 ^ (6 * b) := Nat.pow_le_pow_right (by norm_num) hexp
    _ = 64 ^ b := by
      rw [show (64 : ℕ) = 2 ^ 6 by norm_num, pow_mul]

/-! ## Literal incidence growth -/


end

end PositiveDensity
end ND
end Collatz.L715
