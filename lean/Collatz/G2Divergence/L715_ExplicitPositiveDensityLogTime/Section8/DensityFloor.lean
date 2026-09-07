import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Section8.SeedToCount
import Mathlib.Data.Nat.Sqrt

/-!
# L715 support: Section8.DensityFloor

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/ND/PositiveDensity/ExplicitPositiveDensityPair.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# One fully explicit positive-density pair at ordinary clocks523/50 and262/25

Every parameter below is a closed natural arithmetic expression. The
integer square root is the canonical total Nat.sqrt, not a chosen real
root or an existential conductor. No seed, mixing coefficient, margin or
eventual cutoff is selected in either public constant.

The astronomical expressions are deliberately not expanded. Proofs of
casts and square budgets are parameterized before these values are used.
-/

namespace Collatz.L715.ND.PositiveDensity
noncomputable section


@[irreducible] def explicitDensityFloor : ℕ := 2 ^ 80


end
end Collatz.L715.ND.PositiveDensity
