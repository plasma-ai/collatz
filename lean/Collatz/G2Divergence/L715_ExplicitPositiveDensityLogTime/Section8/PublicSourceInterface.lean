import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Section8.UnitSeedPositiveDensityPair

/-!
# L715 support: Section8.PublicSourceInterface

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `CollatzPositiveDensity.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Explicit positive-density Collatz convergence

For the ordinary Collatz map, a fixed positive rational fraction of all positive
integers below every sufficiently large cutoff reaches one within 10.46 times
the natural logarithm of the starting value. Both the fraction and cutoff are
specified by finite arithmetic expressions. Their sizes are not practical.
This is not the assertion that every positive integer reaches one.
-/

namespace Collatz.L715.SourcePublic

/-- One ordinary Collatz step; an odd step does not include division by two. -/
def step (n : ℕ) : ℕ := if Even n then n / 2 else 3 * n + 1

/-- Positive starting values reaching one within C times their natural logarithm. -/
def fastConvergent (C : ℝ) (n : ℕ) : Prop :=
  0 < n ∧ ∃ k : ℕ, (k : ℝ) ≤ C * Real.log (n : ℝ) ∧ step^[k] n = 1

/-- The explicit positive rational coefficient in the counting theorem. -/
noncomputable def densityConstant : ℚ :=
  Collatz.L715.ND.PositiveDensity.explicitPositiveDensityUnitSeedConstant

/-- The explicit natural-number cutoff in the counting theorem. -/
noncomputable def cutoff : ℕ :=
  Collatz.L715.ND.PositiveDensity.explicitPositiveDensityUnitSeedCutoff

/-- The number of positive starting values strictly below X meeting a clock C. -/
noncomputable def countBelow (C : ℝ) (X : ℕ) : ℕ := by
  classical
  exact Nat.count (fastConvergent C) X


end Collatz.L715.SourcePublic
