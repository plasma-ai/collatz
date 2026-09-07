import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Section8.PolynomialGeometricTail
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.Outer.Outer736HoldExpectation

/-!
# L715 support: Section8.Canonical.Geom4Moment

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/ND/PositiveDensity/ExplicitCanonicalGeom4Moment.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Numerical moments for the literal positive-support Geom4 law

This reuses the checked negative-binomial polynomial moment, including
the original factor 1/4 and ratio 3/4. No truncated law is used.
-/

namespace Collatz.L715.ND.PositiveDensity
open Tao
open scoped BigOperators
noncomputable section

theorem explicitRenewal_geom4_moment (A : ℕ) :
    taoSection7Geom4PolynomialMoment A ≤ (A.factorial : ℝ) * 4 ^ A := by
  have hmoment := (polynomialGeometric_moment_le A
    (by norm_num : (0 : ℝ) ≤ 3 / 4) (by norm_num : (3 / 4 : ℝ) < 1)).2
  have heq : taoSection7Geom4PolynomialMoment A = (1 / 4 : ℝ) *
      ∑' k : ℕ, ((k + 1 : ℕ) : ℝ) ^ A * (3 / 4 : ℝ) ^ k := by
    unfold taoSection7Geom4PolynomialMoment
    rw [← Equiv.tsum_eq Equiv.pnatEquivNat.symm]
    rw [← tsum_mul_left]
    apply tsum_congr
    intro k
    rw [Equiv.pnatEquivNat_symm_apply]
    have hmass : (geom4PNat k.succPNat).toReal = (1 / 4 : ℝ) * (3 / 4 : ℝ) ^ k := by
      exact geom4PNat_apply_nat_succ_toReal k
    rw [hmass]
    have hk : ((k.succPNat : ℕ+) : ℕ) = k + 1 := rfl
    rw [hk]
    ring
  rw [heq]
  apply (mul_le_mul_of_nonneg_left hmoment (by norm_num : (0 : ℝ) ≤ 1 / 4)).trans
  apply le_of_eq
  norm_num only [show (1 - (3 / 4 : ℝ)) = 1 / 4 by norm_num]
  rw [div_pow, one_pow, pow_succ]
  field_simp

theorem explicitRenewal_geom4_moment_pow (A : ℕ) :
    taoSection7Geom4PolynomialMoment A ≤ (4 * (A : ℝ)) ^ A := by
  have hfact : (A.factorial : ℝ) ≤ (A : ℝ) ^ A := by
    exact_mod_cast Nat.factorial_le_pow A
  calc
    _ ≤ (A.factorial : ℝ) * 4 ^ A := explicitRenewal_geom4_moment A
    _ ≤ (A : ℝ) ^ A * 4 ^ A := mul_le_mul_of_nonneg_right hfact (by positivity)
    _ = _ := by rw [mul_pow]; ring

end
end Collatz.L715.ND.PositiveDensity
