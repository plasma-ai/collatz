import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Transfer.PhysicalScaleIntervalAdvance
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Transfer.RootSide.UniformFloorTerminalSourceTariff

/-!
# L715 support: Transfer.RootSide.UniformFloorGeometricIntervalStoppingGeometry

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/ND/PositiveDensity/Geom2ShiftedWideSymmetricRootSideUniformFloorGeometricIntervalStoppingGeometry.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Interval geometry for the geometric common-floor unit recurrence

The literal unit-child state already stores the certified floor
`b + b / 100`.  This file proves that complete physical intervals evaluated
at that floor still overlap their parents and advance outward by a factor of
two.  The carrier is exactly `U.next K`: no label, word, source history,
Common-Z atom, outer weight, or denominator is changed.

These statements replace only the additive-floor geometry used by
`slowNext`.  They do not estimate the unit covariance, terminal covariance,
coarse anti-spike term, or public-source multiplicity.
-/

namespace Collatz.L715
namespace ND
namespace PositiveDensity

noncomputable section

/-! ## Shell-level geometric overlap -/

/-- The exact one-percent floor update satisfies the exponent premise needed
for complete-interval overlap. -/
theorem ndGeom2ShiftedWideSymmetric_geometricIntervalOverlap_exponent
    {b K : ℕ} (hb : 600 ≤ b) (hK : K ≤ b / 200) :
    K + 1 + 2 * (b + b / 100) <
      ndGeom2ShiftedWideSymmetricShiftRadius b +
        ndGeom2ShiftedWideSymmetricShiftRadius (b + b / 100) +
          (19 * (b + b / 100)) / 12 := by
  apply ndGeom2ShiftedWideSymmetric_intervalOverlap_exponent
    hb (by omega) hK
  omega

/-- The upper prescribed-floor source shell forces overlap with the child
interval at the exact one-percent next floor. -/
theorem
    ndGeom2ShiftedWideSymmetric_geometricIntervalMin_lt_intervalMax_of_shellUpper
    {b K M N : ℕ} (hb : 600 ≤ b) (hK : K ≤ b / 200)
    (hM : 0 < M)
    (hsourceUpper :
      3 ^ b * N ≤ 2 ^ (K + 1) * 4 ^ b * M) :
    ndGeom2ShiftedWideSymmetricPhysicalIntervalMin (b + b / 100) N <
      ndGeom2ShiftedWideSymmetricPhysicalIntervalMax b M := by
  let b' := b + b / 100
  let r := ndGeom2ShiftedWideSymmetricShiftRadius b
  let r' := ndGeom2ShiftedWideSymmetricShiftRadius b'
  let L' := (19 * b') / 12
  have hexponent : K + 1 + 2 * b' < r + r' + L' := by
    simpa only [b', r, r', L'] using
      ndGeom2ShiftedWideSymmetric_geometricIntervalOverlap_exponent hb hK
  have hbalancedLower' : 2 ^ L' ≤ 3 ^ b' := by
    simpa only [L'] using
      two_pow_nineteen_mul_div_twelve_le_three_pow b'
  have hscaleExponent :
      2 ^ (K + 1) * 4 ^ b' <
        2 ^ (r + r') * 3 ^ b' := by
    calc
      2 ^ (K + 1) * 4 ^ b' = 2 ^ (K + 1 + 2 * b') := by
        rw [show (4 : ℕ) = 2 ^ 2 by norm_num, ← pow_mul, ← pow_add]
      _ < 2 ^ (r + r' + L') :=
        Nat.pow_lt_pow_right (by norm_num) hexponent
      _ = 2 ^ (r + r') * 2 ^ L' := by rw [pow_add]
      _ ≤ 2 ^ (r + r') * 3 ^ b' :=
        Nat.mul_le_mul_left (2 ^ (r + r')) hbalancedLower'
  have hcross :
      3 ^ b * (4 ^ b' * N) <
        2 ^ (r + r') * 3 ^ b' * (4 ^ b * M) := by
    calc
      3 ^ b * (4 ^ b' * N) = 4 ^ b' * (3 ^ b * N) := by ring
      _ ≤ 4 ^ b' * (2 ^ (K + 1) * 4 ^ b * M) :=
        Nat.mul_le_mul_left (4 ^ b') hsourceUpper
      _ = (2 ^ (K + 1) * 4 ^ b') * (4 ^ b * M) := by ring
      _ < (2 ^ (r + r') * 3 ^ b') * (4 ^ b * M) := by
        exact (Nat.mul_lt_mul_right (by
          exact mul_pos (pow_pos (by norm_num) _) hM)).2 hscaleExponent
  have hcrossReal :
      ((4 ^ b' * N : ℕ) : ℝ) *
          ((4 * 2 ^ r * 3 ^ b : ℕ) : ℝ) <
        ((2 ^ (2 * r) * 4 ^ b * M : ℕ) : ℝ) *
          ((4 * 2 ^ r' * 3 ^ b' : ℕ) : ℝ) := by
    exact_mod_cast (show
      (4 ^ b' * N) * (4 * 2 ^ r * 3 ^ b) <
        (2 ^ (2 * r) * 4 ^ b * M) * (4 * 2 ^ r' * 3 ^ b') by
      calc
        (4 ^ b' * N) * (4 * 2 ^ r * 3 ^ b) =
            4 * 2 ^ r * (3 ^ b * (4 ^ b' * N)) := by ring
        _ < 4 * 2 ^ r *
            (2 ^ (r + r') * 3 ^ b' * (4 ^ b * M)) := by
          exact (Nat.mul_lt_mul_left (by positivity : 0 < 4 * 2 ^ r)).2
            hcross
        _ = (2 ^ (2 * r) * 4 ^ b * M) *
            (4 * 2 ^ r' * 3 ^ b') := by
          norm_num only [pow_add]
          ring)
  unfold ndGeom2ShiftedWideSymmetricPhysicalIntervalMin
    ndGeom2ShiftedWideSymmetricPhysicalIntervalMax
    ndGeom2ShiftedWideSymmetricPhysicalLowerScale
  norm_num only [pow_zero, one_mul]
  change
    ((4 ^ b' * N : ℕ) : ℝ) /
          ((4 * 2 ^ r' * 3 ^ b' : ℕ) : ℝ) <
      ((2 ^ (2 * r) * 4 ^ b * M : ℕ) : ℝ) /
        ((4 * 2 ^ r * 3 ^ b : ℕ) : ℝ)
  exact (div_lt_div_iff₀
    (by positivity : (0 : ℝ) < ((4 * 2 ^ r' * 3 ^ b' : ℕ) : ℝ))
    (by positivity : (0 : ℝ) < ((4 * 2 ^ r * 3 ^ b : ℕ) : ℝ))).2
      hcrossReal

/-! ## Shell-level geometric advance -/


/-! ## Literal `.next` wrappers -/


end

end PositiveDensity
end ND
end Collatz.L715
