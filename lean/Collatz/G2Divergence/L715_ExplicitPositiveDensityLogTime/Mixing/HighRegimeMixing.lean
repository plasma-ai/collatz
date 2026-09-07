import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Mixing.FixedAmbientSlice
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Mixing.Geom2IntervalConcentration

/-!
# L715 support: Mixing.HighRegimeMixing

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/Tao/Section6/HighRegimeMixing.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Section 6 High-Regime Mixing

This leaf performs the numerical Section 6 closeout in the high regime.  It
sums the fixed-ambient slice estimates, charges the global exceptional event
once, and preserves one spare power for the later adjacent-scale telescope.
-/

open scoped BigOperators

namespace Collatz.L715
namespace Tao

noncomputable section


/-- Multiplying the per-slice `n^(-(A+3))` rate by the exact box cardinality
spends precisely two powers of `n`. -/
theorem taoSection6_box_mul_div_pow_eq
    (A n : ℕ) (D : ℝ) (hn : 1 ≤ n) :
    (((n * (2 * n) : ℕ) : ℝ) *
        (D / (n : ℝ) ^ (A + 3))) =
      (2 * D) / (n : ℝ) ^ (A + 1) := by
  have hnR : (n : ℝ) ≠ 0 := by exact_mod_cast (show n ≠ 0 by omega)
  rw [show A + 3 = (A + 1) + 2 by omega, pow_add]
  push_cast
  field_simp [hnR]

/-- Uniform fixed-slice bounds sum to the expected high-regime rate. -/
theorem taoSection6FixedAmbientOscillation_sum_le
    {CA D : ℝ} {A n m : ℕ} (hn : 1 ≤ n)
    (hslice : ∀ k : Fin n, ∀ l : Fin (2 * n),
      taoZModPowOscillation m n
          (taoSection6FixedAmbientSubmass CA n k l) ≤
        D / (n : ℝ) ^ (A + 3)) :
    (∑ k : Fin n, ∑ l : Fin (2 * n),
      taoZModPowOscillation m n
        (taoSection6FixedAmbientSubmass CA n k l)) ≤
      (2 * D) / (n : ℝ) ^ (A + 1) := by
  let B : ℝ := D / (n : ℝ) ^ (A + 3)
  calc
    (∑ k : Fin n, ∑ l : Fin (2 * n),
        taoZModPowOscillation m n
          (taoSection6FixedAmbientSubmass CA n k l)) ≤
        ∑ _k : Fin n, ∑ _l : Fin (2 * n), B := by
      apply Finset.sum_le_sum
      intro k hk
      apply Finset.sum_le_sum
      intro l hl
      exact hslice k l
    _ = (((n * (2 * n) : ℕ) : ℝ) * B) := by
      simp [Nat.cast_mul]
      ring
    _ = (2 * D) / (n : ℝ) ^ (A + 1) := by
      exact taoSection6_box_mul_div_pow_eq A n D hn


end

end Tao
end Collatz.L715
