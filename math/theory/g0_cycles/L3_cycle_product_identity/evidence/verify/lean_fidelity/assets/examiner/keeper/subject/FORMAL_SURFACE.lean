import Mathlib.Data.Int.Basic
import Mathlib.Data.Finset.Lattice.Fold
import Mathlib.Analysis.SpecialFunctions.Log.Base
import Mathlib.NumberTheory.DiophantineApproximation.ContinuedFractions

namespace Collatz

def collatzTZ (x : ℤ) : ℤ :=
  if x % 2 = 0 then x / 2 else (3 * x + 1) / 2

abbrev IsNonzeroTCycleTraversal (X : ℕ → ℤ) (n : ℕ) : Prop :=
  0 < n ∧ (∀ j ≤ n, X j ≠ 0) ∧
    (∀ j < n, X (j + 1) = collatzTZ (X j)) ∧ X n = X 0

def shortcutTraversalOddPositions (X : ℕ → ℤ) (n : ℕ) : Finset ℕ :=
  (Finset.range n).filter fun j => X j % 2 = 1

def shortcutTraversalOddCount (X : ℕ → ℤ) (n : ℕ) : ℕ :=
  (shortcutTraversalOddPositions X n).card

def shortcutTraversalMin (X : ℕ → ℤ) (n : ℕ) : ℤ :=
  (Finset.range (n + 1)).inf' Finset.nonempty_range_add_one X

end Collatz

namespace Collatz.L3

def productIdentity : Prop :=
  ∀ (X : ℕ → ℤ) (n k : ℕ),
    IsNonzeroTCycleTraversal X n → shortcutTraversalOddCount X n = k →
      (2 : ℚ) ^ n / 3 ^ k =
        ∏ j ∈ shortcutTraversalOddPositions X n, (1 + 1 / (3 * (X j : ℚ)))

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

def approximationForm : Prop :=
  ∀ (X : ℕ → ℤ) (n k : ℕ),
    IsNonzeroTCycleTraversal X n → shortcutTraversalOddCount X n = k →
    0 < k → (∀ j ≤ n, 0 < X j) →
      0 < (n : ℝ) / k - Real.logb 2 3 ∧
      (n : ℝ) / k - Real.logb 2 3 <
        1 / (3 * (shortcutTraversalMin X n : ℝ) * Real.log 2)

def convergentWindow : Prop :=
  ∀ (X : ℕ → ℤ) (n k : ℕ),
    IsNonzeroTCycleTraversal X n → shortcutTraversalOddCount X n = k →
    0 < k → (∀ j ≤ n, 0 < X j) →
      (2 * (k : ℝ) ^ 2 ≤ 3 * (shortcutTraversalMin X n : ℝ) * Real.log 2 →
        ∃ j : ℕ, (n : ℚ) / k = (Real.logb 2 3).convergent j) ∧
      ((k : ℤ) ^ 2 ≤ shortcutTraversalMin X n →
        ∃ j : ℕ, (n : ℚ) / k = (Real.logb 2 3).convergent j)

def negativeFlip : Prop :=
  ∀ (X : ℕ → ℤ) (n k : ℕ),
    IsNonzeroTCycleTraversal X n → shortcutTraversalOddCount X n = k →
    (∀ j ≤ n, X j ≤ -1) →
      0 < k ∧
      (∀ j ∈ shortcutTraversalOddPositions X n,
        (0 : ℝ) < 1 + 1 / (3 * (X j : ℝ)) ∧
        1 + 1 / (3 * (X j : ℝ)) < 1) ∧
      (2 : ℕ) ^ n < 3 ^ k

def statement : Prop :=
  productIdentity ∧ positiveCycleBound ∧ approximationForm ∧ convergentWindow ∧ negativeFlip

end Collatz.L3
