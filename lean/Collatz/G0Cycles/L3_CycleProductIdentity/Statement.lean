import Collatz.G0Cycles.L3_CycleProductIdentity.Definitions
import Mathlib.Analysis.SpecialFunctions.Log.Base
import Mathlib.NumberTheory.DiophantineApproximation.ContinuedFractions

/-!
# L3: the five-clause cycle product statement

`X : ℕ → ℤ` displays a finite shortcut traversal through its closing index `n`.
`IsNonzeroTCycleTraversal` requires positive length, nonzero displayed values,
the step equations below `n`, and `X n = X 0`; its tail is free. The count `k`
is the cardinality of the odd positions below `n`, retaining multiplicity.

The minimum in `Definitions.lean` ranges through `n`; closure duplicates `X 0`,
so it is also the minimum over the pre-return positions. Positive clauses
carry finite-prefix positivity and `0 < k`. The negative clause derives that
count inequality. No least period, distinctness, coprimality or minimum start
is required. All divisions follow the indicated rational or real casts.
-/

namespace Collatz.L3

/-- (i) The rational product over all odd occurrences before return. -/
def productIdentity : Prop :=
  ∀ (X : ℕ → ℤ) (n k : ℕ),
    IsNonzeroTCycleTraversal X n → shortcutTraversalOddCount X n = k →
      (2 : ℚ) ^ n / 3 ^ k =
        ∏ j ∈ shortcutTraversalOddPositions X n, (1 + 1 / (3 * (X j : ℚ)))

/-- (ii) Positive factors, natural powers, and the complete natural-log chain.
The middle inequality is weak; the outer inequalities are strict. -/
def positiveCycleBound : Prop :=
  ∀ (X : ℕ → ℤ) (n k : ℕ),
    IsNonzeroTCycleTraversal X n → shortcutTraversalOddCount X n = k →
    0 < k → (∀ j ≤ n, 0 < X j) →
      (∀ j ∈ shortcutTraversalOddPositions X n,
        (1 : ℝ) < 1 + 1 / (3 * (X j : ℝ))) ∧
      (3 : ℕ) ^ k < 2 ^ n ∧
      0 < (n : ℝ) * Real.log 2 - (k : ℝ) * Real.log 3 ∧
      (n : ℝ) * Real.log 2 - (k : ℝ) * Real.log 3 ≤
        (k : ℝ) * Real.log (1 + 1 / (3 * (shortcutTraversalMin X n : ℝ))) ∧
      (k : ℝ) * Real.log (1 + 1 / (3 * (shortcutTraversalMin X n : ℝ))) <
        (k : ℝ) / (3 * (shortcutTraversalMin X n : ℝ))

/-- (iii) The strict one-sided error for the real ratio and base-two log. -/
def approximationForm : Prop :=
  ∀ (X : ℕ → ℤ) (n k : ℕ),
    IsNonzeroTCycleTraversal X n → shortcutTraversalOddCount X n = k →
    0 < k → (∀ j ≤ n, 0 < X j) →
      0 < (n : ℝ) / k - Real.logb 2 3 ∧
      (n : ℝ) / k - Real.logb 2 3 <
        1 / (3 * (shortcutTraversalMin X n : ℝ) * Real.log 2)

/-- (iv) Both sufficient windows give literal rational convergent equality.
The rational ratio may reduce to a denominator smaller than `k`. Neither
implication asserts a converse. -/
def convergentWindow : Prop :=
  ∀ (X : ℕ → ℤ) (n k : ℕ),
    IsNonzeroTCycleTraversal X n → shortcutTraversalOddCount X n = k →
    0 < k → (∀ j ≤ n, 0 < X j) →
      (2 * (k : ℝ) ^ 2 ≤ 3 * (shortcutTraversalMin X n : ℝ) * Real.log 2 →
        ∃ j : ℕ, (n : ℚ) / k = (Real.logb 2 3).convergent j) ∧
      ((k : ℤ) ^ 2 ≤ shortcutTraversalMin X n →
        ∃ j : ℕ, (n : ℚ) / k = (Real.logb 2 3).convergent j)

/-- (v) Negative factors lie in `(0,1)` and reverse the natural-power bound.
Positive odd count is a conclusion, not an additional hypothesis. -/
def negativeFlip : Prop :=
  ∀ (X : ℕ → ℤ) (n k : ℕ),
    IsNonzeroTCycleTraversal X n → shortcutTraversalOddCount X n = k →
    (∀ j ≤ n, X j ≤ -1) →
      0 < k ∧
      (∀ j ∈ shortcutTraversalOddPositions X n,
        (0 : ℝ) < 1 + 1 / (3 * (X j : ℝ)) ∧
        1 + 1 / (3 * (X j : ℝ)) < 1) ∧
      (2 : ℕ) ^ n < 3 ^ k

/-- L3: product identity, positive bound, approximation, convergent windows,
and negative sign flip on finite nonzero shortcut traversals. -/
def statement : Prop :=
  productIdentity ∧ positiveCycleBound ∧ approximationForm ∧ convergentWindow ∧ negativeFlip

end Collatz.L3
