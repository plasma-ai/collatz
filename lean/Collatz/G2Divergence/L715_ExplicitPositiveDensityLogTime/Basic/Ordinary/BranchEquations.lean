import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Ordinary.MapAlias

/-!
# L715 support: Basic.Ordinary.BranchEquations

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/CollatzStep.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Basic Facts About `collatzStep`

This file records rewrite-oriented facts about the canonical Collatz step.
-/

namespace Collatz.L715

lemma collatzStep_eq_div_two_of_even {n : ℕ} (hn : Even n) :
    collatzStep n = n / 2 := by
  simp [collatzStep, Collatz.L715.SourceMap.collatzStep, hn]

lemma collatzStep_eq_three_mul_add_one_of_not_even {n : ℕ} (hn : ¬ Even n) :
    collatzStep n = 3 * n + 1 := by
  simp [collatzStep, Collatz.L715.SourceMap.collatzStep, hn]


end Collatz.L715
