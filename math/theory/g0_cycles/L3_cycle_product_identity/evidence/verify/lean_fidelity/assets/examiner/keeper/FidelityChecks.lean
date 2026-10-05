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

-- Independent fidelity checks. This file starts with the exact frozen surface.
-- The theorem Collatz.L3.claim is deliberately neither present nor imported.
namespace L3FExaminer
open Collatz

def repeatedPositive (j : ℕ) : ℤ := if j % 2 = 0 then 1 else 2

def negativeFixed (_ : ℕ) : ℤ := -1

def negativeThree (j : ℕ) : ℤ :=
  if j % 3 = 0 then -5 else if j % 3 = 1 then -7 else -10

theorem negative_odd_remainder : (-5 : ℤ) % 2 = 1 := by decide

theorem negative_map_values :
    collatzTZ (-1) = -1 ∧ collatzTZ (-5) = -7 ∧
    collatzTZ (-7) = -10 ∧ collatzTZ (-10) = -5 := by decide

theorem zero_length_rejected (X : ℕ → ℤ) : ¬ IsNonzeroTCycleTraversal X 0 := by
  simp [IsNonzeroTCycleTraversal]

theorem repeated_positive_traversal : IsNonzeroTCycleTraversal repeatedPositive 4 := by decide

theorem repeated_positive_count : shortcutTraversalOddCount repeatedPositive 4 = 2 := by decide

theorem repeated_positive_min : shortcutTraversalMin repeatedPositive 4 = 1 := by decide

theorem repeated_positive_product :
    (2 : ℚ)^4 / 3^2 =
      ∏ j ∈ shortcutTraversalOddPositions repeatedPositive 4,
        (1 + 1 / (3 * (repeatedPositive j : ℚ))) := by
  have h : shortcutTraversalOddPositions repeatedPositive 4 = {0, 2} := by decide
  rw [h]
  norm_num [Finset.prod_insert, repeatedPositive]

theorem distinct_value_product_is_wrong : (2 : ℚ)^4 / 3^2 ≠ 1 + 1 / (3 * (1 : ℚ)) := by norm_num

theorem unreduced_ratio_is_same_number : (4 : ℚ) / 2 = (2 : ℚ) / 1 := by norm_num

theorem negative_fixed_traversal : IsNonzeroTCycleTraversal negativeFixed 1 := by decide

theorem negative_fixed_count_min :
    shortcutTraversalOddCount negativeFixed 1 = 1 ∧
    shortcutTraversalMin negativeFixed 1 = -1 := by decide

theorem negative_three_traversal : IsNonzeroTCycleTraversal negativeThree 3 := by decide

theorem negative_three_count_min :
    shortcutTraversalOddCount negativeThree 3 = 2 ∧
    shortcutTraversalMin negativeThree 3 = -10 := by decide

theorem negative_three_product :
    (2 : ℚ)^3 / 3^2 =
      ∏ j ∈ shortcutTraversalOddPositions negativeThree 3,
        (1 + 1 / (3 * (negativeThree j : ℚ))) := by
  have h : shortcutTraversalOddPositions negativeThree 3 = {0, 1} := by decide
  rw [h]
  norm_num [Finset.prod_insert, negativeThree]

theorem odd_positions_membership (X : ℕ → ℤ) (n j : ℕ) :
    j ∈ shortcutTraversalOddPositions X n ↔ j < n ∧ X j % 2 = 1 := by
  simp [shortcutTraversalOddPositions]

-- The closed-endpoint minimum has exactly the lower bounds of the half-open
-- traversal when n>0 and the last point equals the first. No cycle theorem used.
theorem min_lower_bounds (X : ℕ → ℤ) (n : ℕ) (hn : 0 < n)
    (hclose : X n = X 0) (z : ℤ) :
    z ≤ shortcutTraversalMin X n ↔ ∀ j < n, z ≤ X j := by
  simp only [shortcutTraversalMin, Finset.le_inf'_iff, Finset.mem_range]
  constructor
  · intro h j hj
    exact h j (Nat.lt_succ_of_lt hj)
  · intro h j hj
    by_cases hlt : j < n
    · exact h j hlt
    · have heq : j = n := by omega
      subst j
      rw [hclose]
      exact h 0 hn

-- Integer Euclidean division is exact on both selected branches, including
-- negative arguments. This checks map vocabulary, not the cycle product proof.
theorem map_branch_equations (x : ℤ) :
    (x % 2 = 0 → 2 * collatzTZ x = x) ∧
    (x % 2 = 1 → 2 * collatzTZ x = 3 * x + 1) := by
  constructor
  · intro h
    simp only [collatzTZ, h, if_true]
    omega
  · intro h
    have hne : ¬ x % 2 = 0 := by omega
    simp only [collatzTZ, if_neg hne]
    omega

end L3FExaminer

#print axioms L3FExaminer.min_lower_bounds
#print axioms L3FExaminer.map_branch_equations
#print axioms L3FExaminer.repeated_positive_product
#print axioms L3FExaminer.negative_three_product
