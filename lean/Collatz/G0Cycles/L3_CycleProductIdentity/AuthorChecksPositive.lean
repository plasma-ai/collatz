import Collatz.G0Cycles.L3_CycleProductIdentity.Positive
import Collatz.G0Cycles.L3_CycleProductIdentity.AuthorChecks

/-!
# Author checks for the positive-cycle fragment

The fixtures exercise finite-prefix positivity, the actual minimum, rotations,
repeated traversals, natural versus real arithmetic, and the exact strictness
of the log bounds. They supplement the universal proof and confer no independent
statement-fidelity warrant. Logarithms are handled symbolically in the kernel.
-/

namespace Collatz

/-- An even-start rotation `2 → 1 → 2`, with a deliberately zero tail. -/
def cyclePositiveExampleRotation (j : ℕ) : ℤ :=
  if j = 0 then 2 else if j = 1 then 1 else if j = 2 then 2 else 0

/-- Two traversals of `1 → 2 → 1`, counting each visit separately. -/
def cyclePositiveExampleRepeated (j : ℕ) : ℤ :=
  if j ≤ 4 then if j % 2 = 0 then 1 else 2 else 0

-- The finite prefix is positive even though its unconstrained tail is zero.
private theorem pin_1 : IsNonzeroTCycleTraversal cycleProductExamplePrefix 2 ∧
    (∀ j ≤ 2, 0 < cycleProductExamplePrefix j) ∧
    cycleProductExamplePrefix 3 = 0 := by decide

private theorem pin_2 : ¬ ∀ j, 0 < cycleProductExamplePrefix j := by
  intro h
  exact (by decide : ¬ 0 < cycleProductExamplePrefix 3) (h 3)

private theorem pin_3 : shortcutTraversalMin cycleProductExamplePrefix 2 = 1 := by decide

-- The minimum is attained before the return, and is not a tail minimum.
private theorem pin_4 : ∃ j < 2, shortcutTraversalMin cycleProductExamplePrefix 2 =
    cycleProductExamplePrefix j :=
  (show IsNonzeroTCycleTraversal cycleProductExamplePrefix 2 from by decide).exists_min_before_return

private theorem pin_5 : IsNonzeroTCycleTraversal cyclePositiveExampleRotation 2 ∧
    (∀ j ≤ 2, 0 < cyclePositiveExampleRotation j) ∧
    shortcutTraversalMin cyclePositiveExampleRotation 2 = 1 ∧
    shortcutTraversalMin cyclePositiveExampleRotation 2 ≠ cyclePositiveExampleRotation 0 := by
  decide

private theorem pin_6 : shortcutTraversalOddPositions cyclePositiveExampleRotation 2 = {1} ∧
    shortcutTraversalOddCount cyclePositiveExampleRotation 2 = 1 := by decide

private theorem pin_7 : IsNonzeroTCycleTraversal cyclePositiveExampleRepeated 4 ∧
    (∀ j ≤ 4, 0 < cyclePositiveExampleRepeated j) ∧
    shortcutTraversalMin cyclePositiveExampleRepeated 4 = 1 ∧
    shortcutTraversalOddPositions cyclePositiveExampleRepeated 4 = {0, 2} ∧
    shortcutTraversalOddCount cyclePositiveExampleRepeated 4 = 2 := by decide

-- Exact applications of clause (ii-a), including the repeated return length.
private theorem pin_8 : (∀ j ∈ shortcutTraversalOddPositions cycleProductExamplePrefix 2,
    (1 : ℝ) < 1 + 1 / (3 * (cycleProductExamplePrefix j : ℝ))) ∧ (3 : ℕ) ^ 1 < 2 ^ 2 :=
  shortcut_positive_cycle_of_traversal cycleProductExamplePrefix 2 1
    (by decide) (by decide) (by decide) (by decide)

private theorem pin_9 : (3 : ℕ) ^ 1 < 2 ^ 2 :=
  (shortcut_positive_cycle_of_traversal cyclePositiveExampleRotation 2 1
    (by decide) (by decide) (by decide) (by decide)).2

private theorem pin_10 : (3 : ℕ) ^ 2 < 2 ^ 4 :=
  (shortcut_positive_cycle_of_traversal cyclePositiveExampleRepeated 4 2
    (by decide) (by decide) (by decide) (by decide)).2

-- Clause (ii-b) uses the actual minimum and symbolic natural logarithms.
private theorem pin_11 : 0 < 2 * Real.log 2 - Real.log 3 ∧
    2 * Real.log 2 - Real.log 3 ≤ Real.log ((4 : ℝ) / 3) ∧
    Real.log ((4 : ℝ) / 3) < (1 : ℝ) / 3 := by
  have h := shortcut_positive_cycle_log_bounds_of_traversal cycleProductExamplePrefix 2 1
    (by decide) (by decide) (by decide) (by decide)
  have hm : shortcutTraversalMin cycleProductExamplePrefix 2 = 1 := by decide
  norm_num [hm] at h ⊢
  exact h

private theorem pin_12 : 0 < 2 * Real.log 2 - Real.log 3 ∧
    2 * Real.log 2 - Real.log 3 ≤ Real.log ((4 : ℝ) / 3) ∧
    Real.log ((4 : ℝ) / 3) < (1 : ℝ) / 3 := by
  have h := shortcut_positive_cycle_log_bounds_of_traversal cyclePositiveExampleRotation 2 1
    (by decide) (by decide) (by decide) (by decide)
  have hm : shortcutTraversalMin cyclePositiveExampleRotation 2 = 1 := by decide
  norm_num [hm] at h ⊢
  exact h

private theorem pin_13 : 0 < 4 * Real.log 2 - 2 * Real.log 3 ∧
    4 * Real.log 2 - 2 * Real.log 3 ≤ 2 * Real.log ((4 : ℝ) / 3) ∧
    2 * Real.log ((4 : ℝ) / 3) < (2 : ℝ) / 3 := by
  have h := shortcut_positive_cycle_log_bounds_of_traversal cyclePositiveExampleRepeated 4 2
    (by decide) (by decide) (by decide) (by decide)
  have hm : shortcutTraversalMin cyclePositiveExampleRepeated 4 = 1 := by decide
  norm_num [hm] at h ⊢
  exact h

/-- The middle comparison is exactly an equality on the positive fixture.
This prevents replacing its non-strict bound by a strict one. -/
theorem cyclePositiveExample_middle_eq :
    2 * Real.log 2 - Real.log 3 = Real.log ((4 : ℝ) / 3) := by
  have h := shortcut_cycle_log_sum_of_traversal cycleProductExamplePrefix 2 1
    (by decide) (by decide) (by decide)
  have hs : shortcutTraversalOddPositions cycleProductExamplePrefix 2 = {0} := by decide
  norm_num [hs, cycleProductExamplePrefix] at h ⊢
  exact h

private theorem pin_14 : ¬ (2 * Real.log 2 - Real.log 3 < Real.log ((4 : ℝ) / 3)) := by
  rw [cyclePositiveExample_middle_eq]
  exact lt_irrefl _

-- Positivity is essential: these valid clause-(i) cycles reverse the power comparison.
private theorem pin_15 : IsNonzeroTCycleTraversal (fun j => collatzTZ^[j] (-1)) 1 ∧
    ¬ (∀ j ≤ 1, 0 < collatzTZ^[j] (-1)) ∧ ¬ ((3 : ℕ) ^ 1 < 2 ^ 1) := by decide

private theorem pin_16 : IsNonzeroTCycleTraversal (fun j => collatzTZ^[j] (-5)) 3 ∧
    ¬ (∀ j ≤ 3, 0 < collatzTZ^[j] (-5)) ∧ ¬ ((3 : ℕ) ^ 2 < 2 ^ 3) := by decide

-- Counting the closing endpoint or collapsing repeated visits gives a wrong k.
private theorem pin_17 : shortcutTraversalOddCount cycleProductExamplePrefix 2 ≠ 2 ∧
    shortcutTraversalOddCount cyclePositiveExampleRepeated 4 ≠ 1 := by decide

-- A prose-shaped universal application exposes all hypotheses and both clauses.
-- Nonzeroness is derived from positivity; period means any positive return length.
private theorem pin_18 (X : ℕ → ℤ) (n k : ℕ) (hn : 0 < n)
    (hstep : ∀ j < n, X (j + 1) = collatzTZ (X j)) (hclose : X n = X 0)
    (hpos : ∀ j ≤ n, 0 < X j)
    (hcount : ((Finset.range n).filter fun j => X j % 2 = 1).card = k)
    (hkpos : 0 < k) :
    (∀ j < n, Odd (X j) → (1 : ℝ) < 1 + 1 / (3 * (X j : ℝ))) ∧
      (3 : ℕ) ^ k < 2 ^ n ∧
      0 < (n : ℝ) * Real.log 2 - (k : ℝ) * Real.log 3 ∧
      (n : ℝ) * Real.log 2 - (k : ℝ) * Real.log 3 ≤
        (k : ℝ) * Real.log (1 + 1 / (3 * (shortcutTraversalMin X n : ℝ))) ∧
      (k : ℝ) * Real.log (1 + 1 / (3 * (shortcutTraversalMin X n : ℝ))) <
        (k : ℝ) / (3 * (shortcutTraversalMin X n : ℝ)) := by
  have h : IsNonzeroTCycleTraversal X n :=
    ⟨hn, fun j hj => ne_of_gt (hpos j hj), hstep, hclose⟩
  have hk : shortcutTraversalOddCount X n = k := hcount
  obtain ⟨hfactor, hpow⟩ := shortcut_positive_cycle_of_traversal X n k h hk hkpos hpos
  refine ⟨?_, hpow, shortcut_positive_cycle_log_bounds_of_traversal X n k h hk hkpos hpos⟩
  intro j hj hodd
  exact hfactor j ((mem_shortcutTraversalOddPositions X n j).2 ⟨hj, hodd⟩)

end Collatz
