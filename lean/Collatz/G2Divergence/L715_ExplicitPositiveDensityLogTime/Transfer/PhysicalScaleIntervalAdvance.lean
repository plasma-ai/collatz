import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Transfer.PhysicalScaleIntervalOverlap

/-!
# L715 support: Transfer.PhysicalScaleIntervalAdvance

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/ND/PositiveDensity/Geom2ShiftedWideSymmetricPhysicalScaleIntervalAdvance.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Advancement and exhaustion of complete shifted physical-scale intervals

Consecutive complete shifted intervals overlap, but overlap alone does not
show that they eventually reach a prescribed public scale.  This file proves
the complementary outward statement on the literal regenerative carrier.

For every central child, the child's complete-interval maximum is at least
twice its unchanged parent's maximum.  The proof uses the lower side of the
checked physical shell, the exact root-derived base growth, and integer power
bounds; it does not project a source, word, or history label.  Independently,
every generation-`n` interval maximum is at least `2^(b0+2*n)`, so a single
finite generation exhausts the below-`X` predicate uniformly over all
surviving labels and every cap schedule.

These are deterministic carrier theorems.  They do not assert retained mass,
covariance control, public-source multiplicity, a density bound, or a Collatz
conclusion.
-/

namespace Collatz.L715
namespace ND
namespace PositiveDensity

noncomputable section


private theorem four_mul_six_pow_le_sixtyFour_pow
    {b : ℕ} (hb : 1 ≤ b) :
    4 * 6 ^ b ≤ 64 ^ b := by
  have hsix : 6 ^ b ≤ 16 ^ b :=
    Nat.pow_le_pow_left (by norm_num) b
  have hfour : 4 ≤ 4 ^ b := by
    have hpow := Nat.pow_le_pow_right (by norm_num : 0 < (4 : ℕ)) hb
    simpa only [pow_one] using hpow
  calc
    4 * 6 ^ b ≤ 4 * 16 ^ b := Nat.mul_le_mul_left 4 hsix
    _ ≤ 4 ^ b * 16 ^ b := Nat.mul_le_mul_right (16 ^ b) hfour
    _ = 64 ^ b := by rw [← mul_pow]; norm_num

/-- The literal root room alone gives a simple absolute lower bound for the
complete interval maximum. -/
theorem twoPow_base_le_ndGeom2ShiftedWideSymmetricPhysicalIntervalMax
    {b root : ℕ} (hb : 1 ≤ b) (hroot : 16 ^ b ≤ root) :
    ((2 ^ b : ℕ) : ℝ) ≤
      ndGeom2ShiftedWideSymmetricPhysicalIntervalMax b root := by
  let r := ndGeom2ShiftedWideSymmetricShiftRadius b
  have hr : 2 ^ r ≤ 2 ^ (2 * r) :=
    Nat.pow_le_pow_right (by norm_num) (by omega)
  have hscale : 4 * 6 ^ b ≤ 64 ^ b :=
    four_mul_six_pow_le_sixtyFour_pow hb
  have hnat :
      2 ^ b * (4 * 2 ^ r * 3 ^ b) ≤
        2 ^ (2 * r) * 4 ^ b * root := by
    calc
      2 ^ b * (4 * 2 ^ r * 3 ^ b) =
          2 ^ r * (4 * 6 ^ b) := by
        rw [show 6 ^ b = 2 ^ b * 3 ^ b by
          rw [← mul_pow]
          norm_num]
        ring
      _ ≤ 2 ^ (2 * r) * 64 ^ b := Nat.mul_le_mul hr hscale
      _ = 2 ^ (2 * r) * (4 ^ b * 16 ^ b) := by
        rw [← mul_pow]
        norm_num
      _ ≤ 2 ^ (2 * r) * (4 ^ b * root) := by
        gcongr
      _ = 2 ^ (2 * r) * 4 ^ b * root := by ring
  unfold ndGeom2ShiftedWideSymmetricPhysicalIntervalMax
    ndGeom2ShiftedWideSymmetricPhysicalLowerScale
  change
    ((2 ^ b : ℕ) : ℝ) ≤
      ((2 ^ (2 * r) * 4 ^ b * root : ℕ) : ℝ) /
        ((4 * 2 ^ r * 3 ^ b : ℕ) : ℝ)
  apply (le_div_iff₀
    (by positivity : (0 : ℝ) < ((4 * 2 ^ r * 3 ^ b : ℕ) : ℝ))).2
  exact_mod_cast hnat


end

end PositiveDensity
end ND
end Collatz.L715
