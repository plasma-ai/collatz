import Mathlib.Tactic

/-!
# L715 support: Renewal.SeparatedWindow.Sum

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/Tao/Renewal/SeparatedWindowSum.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



namespace Collatz.L715
namespace Tao

open scoped BigOperators

noncomputable section

/-!
# One-Dimensional Separated Window Sums

This module provides a neutral finite-sum surface for the one-dimensional
local-average step in Tao Lemma 7.10.  It is intentionally not a probability
theorem and does not define the Gaussian kernel from `(7.48)`.
-/

/-- Integer window `[c - R, c + R]`. -/
def taoSection7IntIccWindow (R : ℕ) (c : ℤ) : Finset ℤ :=
  Finset.Icc (c - (R : ℤ)) (c + (R : ℤ))

theorem mem_taoSection7IntIccWindow {R : ℕ} {c x : ℤ} :
    x ∈ taoSection7IntIccWindow R c ↔ c - (R : ℤ) ≤ x ∧ x ≤ c + (R : ℤ) := by
  simp [taoSection7IntIccWindow]


end

end Tao
end Collatz.L715
