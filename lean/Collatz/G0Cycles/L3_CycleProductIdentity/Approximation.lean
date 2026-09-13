import Collatz.G0Cycles.L3_CycleProductIdentity.Positive
import Mathlib.Analysis.SpecialFunctions.Log.Base
import Mathlib.Tactic.FieldSimp

/-!
# L3 clause (iii): the real approximation bound

Divide the retained positive-cycle logarithmic chain by the positive quantity
`k * log 2`. The count, finite attained minimum, and traversal hypotheses are
unchanged. Both the quotient `n / k` and the base-two logarithm are real.
-/

namespace Collatz

/-- Clause (iii) on any positive displayed shortcut traversal. The return
length need not be least, visits retain their multiplicity, and values beyond
the closing endpoint are unrestricted. -/
theorem shortcut_positive_cycle_approximation_of_traversal (X : ℕ → ℤ) (n k : ℕ)
    (h : IsNonzeroTCycleTraversal X n) (hk : shortcutTraversalOddCount X n = k)
    (hkpos : 0 < k) (hpos : ∀ j ≤ n, 0 < X j) :
    0 < (n : ℝ) / k - Real.logb 2 3 ∧
      (n : ℝ) / k - Real.logb 2 3 <
        1 / (3 * (shortcutTraversalMin X n : ℝ) * Real.log 2) := by
  have hb := shortcut_positive_cycle_log_bounds_of_traversal X n k h hk hkpos hpos
  have hkr : (0 : ℝ) < k := by exact_mod_cast hkpos
  have hlog2 : 0 < Real.log 2 := Real.log_pos (by norm_num)
  have hmin : (0 : ℝ) < shortcutTraversalMin X n := by
    exact_mod_cast shortcutTraversalMin_pos X n hpos
  have hden : 0 < (k : ℝ) * Real.log 2 := mul_pos hkr hlog2
  have hform : (n : ℝ) / k - Real.logb 2 3 =
      ((n : ℝ) * Real.log 2 - (k : ℝ) * Real.log 3) / ((k : ℝ) * Real.log 2) := by
    unfold Real.logb
    field_simp [ne_of_gt hkr, ne_of_gt hlog2]
  constructor
  · rw [hform]
    exact div_pos hb.1 hden
  · calc
      (n : ℝ) / k - Real.logb 2 3 =
          ((n : ℝ) * Real.log 2 - (k : ℝ) * Real.log 3) / ((k : ℝ) * Real.log 2) :=
        hform
      _ < ((k : ℝ) / (3 * (shortcutTraversalMin X n : ℝ))) /
          ((k : ℝ) * Real.log 2) :=
        div_lt_div_of_pos_right (lt_of_le_of_lt hb.2.1 hb.2.2) hden
      _ = 1 / (3 * (shortcutTraversalMin X n : ℝ) * Real.log 2) := by
        field_simp [ne_of_gt hkr, ne_of_gt hmin, ne_of_gt hlog2]

end Collatz
