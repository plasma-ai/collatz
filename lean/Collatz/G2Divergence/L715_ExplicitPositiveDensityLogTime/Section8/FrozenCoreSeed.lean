import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Section8.TerminalVariation
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Section8.VariationBudgets
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Counting.Terminal.DepthShiftMarkedLoss

/-!
# L715 support: Section8.FrozenCoreSeed

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/ND/PositiveDensity/ExplicitFrozenCoreSeed.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# The same quarter conductor is fixed before a bounded successful seed

The common floor is a pure integer recurrence, independent of roots and
caps. Its quarter conductor is fixed at the finite seed generation before
the residue-complete one-step seed provider is used. The root envelope is
numerical and uniform over the selected seed; no root search is evaluated.
-/

namespace Collatz.L715.ND.PositiveDensity
noncomputable section

def explicitSeedFloor (b : ℕ) : ℕ → ℕ
  | 0 => b
  | n + 1 => explicitSeedFloor b n + explicitSeedFloor b n / 100

theorem explicitSeedFloor_bounds (b n : ℕ) :
    b ≤ explicitSeedFloor b n ∧ explicitSeedFloor b n ≤ b * 2 ^ n := by
  induction n with
  | zero => simp [explicitSeedFloor]
  | succ n ih =>
    have hd := Nat.div_le_self (explicitSeedFloor b n) 100
    simp only [explicitSeedFloor, pow_succ]
    constructor
    · omega
    · nlinarith [ih.2]

theorem NDGeom2ShiftedWideSymmetricRootSideUniformFloorState.explicit_forward_floor
    (U : NDGeom2ShiftedWideSymmetricRootSideUniformFloorState)
    (cap : ℕ → ℕ) (n : ℕ) :
    (U.forwardIterate cap n).floor = explicitSeedFloor U.floor n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [U.forwardIterate_succ_eq_next cap n]
    change (U.forwardIterate cap n).floor + (U.forwardIterate cap n).floor / 100 = _
    rw [ih]
    rfl


end
end Collatz.L715.ND.PositiveDensity
