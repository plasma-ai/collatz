import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Section8.TernaryDivisorHeight
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Section8.UnitSupportedFrozenSeed

/-!
# L715 support: Section8.UnitSeedConductor

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/ND/PositiveDensity/ExplicitUnitSeedConductor.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-! The stronger NEW unit-supported seed pays the original square socket
with a=2/3. Keep global MIX6 unchanged and every absolute guard. -/

namespace Collatz.L715.ND.PositiveDensity
noncomputable section

theorem explicitUnitSeedSixthBudget_scaled {M C : ℝ} {m : ℕ} (hm : 1 ≤ m)
    (hbudget : 88 * M * C ≤ (m:ℝ)^6) :
    88 * M * ((2/3:ℝ) * C / (m:ℝ)^4) ≤ (2/3:ℝ) * (m:ℝ)^2 := by
  have hm0 : (0:ℝ) < m := by exact_mod_cast (by omega : 0 < m)
  rw [← mul_div_assoc]
  apply (div_le_iff₀ (by positivity : (0:ℝ) < (m:ℝ)^4)).2
  nlinarith only [hbudget]

@[irreducible] def explicitUnitSeedConductorFor (M C : ℕ) : ℕ :=
  Nat.nthRoot 6 (88 * M * C) + 1

theorem explicitUnitSeedConductorFor_budget (M C : ℕ) :
    1 ≤ explicitUnitSeedConductorFor M C ∧
      88 * M * C ≤ explicitUnitSeedConductorFor M C ^ 6 := by
  unfold explicitUnitSeedConductorFor
  exact ⟨by omega, (Nat.lt_pow_nthRoot_add_one (by decide : 6 ≠ 0) _).le⟩


end
end Collatz.L715.ND.PositiveDensity
