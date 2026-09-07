import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Section8.Canonical.Case3Parameters
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.Cases.Two.Geometry

/-!
# L715 support: Section8.Canonical.Collar

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/ND/PositiveDensity/ExplicitCanonicalCollar.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Numerical localized window and triangle separation

The original collar fits radius 2^80 and epsilon = 2^(-2^170).
The astronomical integer power is retained symbolically throughout.
-/

namespace Collatz.L715.ND.PositiveDensity
open Tao Tao.TaoSection7Lemma77
noncomputable section

theorem explicitRenewal_collar_bound {B : ℕ} (hB : 1 ≤ B) :
    taoSection7Case2HorizontalCollar B ≤ 6 * (B : ℝ) ^ 2 := by
  let d := taoSection7Case2TopRowDrift
  have hd : (1 / 16 : ℝ) ≤ d ∧ d ≤ 3 / 20 := by
    have h := explicitRenewal_log_margin_bounds
    dsimp [d, taoSection7Case2TopRowDrift, taoSection7Case2TopRowSlope]
    constructor <;> linarith [h.1, h.2]
  have hd0 : 0 < 4 * d := by linarith [hd.1]
  have hquot : (B : ℝ) ^ 2 / (4 * d) ≤ 4 * (B : ℝ) ^ 2 := by
    apply (div_le_iff₀ hd0).mpr
    nlinarith [mul_le_mul_of_nonneg_left hd.1 (sq_nonneg (B : ℝ))]
  have hBreal : (1 : ℝ) ≤ B := by exact_mod_cast hB
  change 1 + d + (B : ℝ) ^ 2 / (4 * d) ≤ _
  nlinarith [hd.2]

theorem explicitRenewal_separation_eq (E : ℕ) :
    taoSection7TriangleSeparation (explicitRenewalEpsilon E) =
      (E : ℝ) * Real.log 2 / 10 := by
  unfold taoSection7TriangleSeparation taoSection7TriangleLogScale explicitRenewalEpsilon
  simp only [one_div, inv_inv, Real.log_pow]
  ring

theorem explicitRenewal_collar {B E : ℕ} (hB : 1 ≤ B)
    (hE : 160 * B ^ 2 ≤ E) :
    taoSection7Case2HorizontalCollar B ^ 2 + (B : ℝ) ^ 2 ≤
      taoSection7TriangleSeparation (explicitRenewalEpsilon E) ^ 2 := by
  have hBreal : (1 : ℝ) ≤ B := by exact_mod_cast hB
  have hEreal : (160 : ℝ) * (B : ℝ) ^ 2 ≤ E := by exact_mod_cast hE
  have hlog : (1 / 2 : ℝ) ≤ Real.log 2 := by
    convert Real.one_sub_inv_le_log_of_pos (by norm_num : (0 : ℝ) < 2) using 1 <;> norm_num
  have hsep : 8 * (B : ℝ) ^ 2 ≤
      taoSection7TriangleSeparation (explicitRenewalEpsilon E) := by
    rw [explicitRenewal_separation_eq]
    nlinarith [mul_le_mul_of_nonneg_left hlog (Nat.cast_nonneg E)]
  have hC := explicitRenewal_collar_bound hB
  have hC0 := (taoSection7Case2HorizontalCollar_pos B).le
  have hCsq := mul_le_mul hC hC hC0 (by positivity : 0 ≤ 6 * (B : ℝ) ^ 2)
  have hSsq := mul_le_mul hsep hsep (by positivity : 0 ≤ 8 * (B : ℝ) ^ 2)
    (by nlinarith : 0 ≤ taoSection7TriangleSeparation (explicitRenewalEpsilon E))
  nlinarith [sq_nonneg ((B : ℝ) ^ 2 - 1)]

theorem explicitRenewal_numericalCollar :
    taoSection7Case2HorizontalCollar (2 ^ 80) ^ 2 + ((2 ^ 80 : ℕ) : ℝ) ^ 2 ≤
      taoSection7TriangleSeparation (explicitRenewalEpsilon (2 ^ 170)) ^ 2 :=
  explicitRenewal_collar (by norm_num) (by norm_num)

theorem explicitRenewal_numericalLocalizedMass (start : TaoSection7RenewalPoint) (s : ℕ) :
    (1 / 2 : ℝ) ≤
      ((lemma77CanonicalFirstPassageEndpointPMF start s).toOuterMeasure
        (lemma77CanonicalLocalizedEndpointEvent s (2 ^ 80))).toReal :=
  explicitRenewal_localized_mass (by rfl) start s

end
end Collatz.L715.ND.PositiveDensity
