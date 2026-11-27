import Collatz.G0Cycles.L3_CycleProductIdentity.Product

/-!
# Author checks for the product fragment

Exact kernel computations exercise the domain, closing endpoint, odd count,
both signs, rotations, repeated traversals, and rational factors. These checks
are authored examples, not an independent statement-fidelity audit. They do not
replace the universal proofs in `Product.lean`.
-/

namespace Collatz

-- Positive cycle, including its rotation with an even initial value.
private theorem pin_1 : collatzTZ^[2] 1 = 1 ∧ oddStepsZ 1 2 = 1 ∧
    shortcutOddProduct 1 2 = (4 : ℚ) / 3 := by decide +kernel

private theorem pin_2 : collatzTZ^[2] 2 = 2 ∧ oddStepsZ 2 2 = 1 ∧
    shortcutOddProduct 2 2 = (4 : ℚ) / 3 := by decide +kernel

-- Negative fixed point, three-step cycle, and eleven-step cycle.
private theorem pin_3 : collatzTZ^[1] (-1) = -1 ∧ oddStepsZ (-1) 1 = 1 ∧
    shortcutOddProduct (-1) 1 = (2 : ℚ) / 3 := by decide +kernel

private theorem pin_4 : collatzTZ^[3] (-5) = -5 ∧ oddStepsZ (-5) 3 = 2 ∧
    shortcutOddProduct (-5) 3 = (8 : ℚ) / 9 := by decide +kernel

private theorem pin_5 : collatzTZ^[11] (-17) = -17 ∧ oddStepsZ (-17) 11 = 7 ∧
    shortcutOddProduct (-17) 11 = (2048 : ℚ) / 2187 := by decide +kernel

-- Repeated traversals are legal and retain every visit's contribution.
private theorem pin_6 : collatzTZ^[4] 1 = 1 ∧ oddStepsZ 1 4 = 2 ∧
    shortcutOddProduct 1 4 = (16 : ℚ) / 9 := by decide +kernel

private theorem pin_7 : collatzTZ^[6] (-5) = -5 ∧ oddStepsZ (-5) 6 = 4 ∧
    shortcutOddProduct (-5) 6 = (64 : ℚ) / 81 := by decide +kernel

private theorem pin_8 : IsNonzeroTCycleTraversal (fun j => collatzTZ^[j] 1) 4 :=
  (isNonzeroTCycleTraversal_iterate_iff 1 4).2 ⟨by decide, by decide, by decide⟩

private theorem pin_9 : IsNonzeroTCycleTraversal (fun j => collatzTZ^[j] (-5)) 6 :=
  (isNonzeroTCycleTraversal_iterate_iff (-5) 6).2 ⟨by decide, by decide, by decide⟩

-- Non-vacuous applications of the universal result with explicit k.
private theorem pin_10 : (2 : ℚ) ^ 11 / 3 ^ 7 = shortcutOddProduct (-17) 11 :=
  shortcut_cycle_product (-17) 11 7 (by decide) (by decide) (by decide) (by decide)

private theorem pin_11 : (2 : ℚ) ^ 4 / 3 ^ 2 = shortcutOddProduct 1 4 :=
  shortcut_cycle_product 1 4 2 (by decide) (by decide) (by decide) (by decide)

/-- A displayed `1 → 2 → 1` prefix. Its deliberately zero tail demonstrates
that the traversal predicate constrains only the displayed finite prefix. -/
def cycleProductExamplePrefix (j : ℕ) : ℤ :=
  if j = 0 then 1 else if j = 1 then 2 else if j = 2 then 1 else 0

private theorem pin_12 : IsNonzeroTCycleTraversal cycleProductExamplePrefix 2 := by decide

private theorem pin_13 : cycleProductExamplePrefix 3 = 0 := by decide

private theorem pin_14 : shortcutTraversalOddPositions cycleProductExamplePrefix 2 = {0} ∧
    shortcutTraversalOddCount cycleProductExamplePrefix 2 = 1 := by decide

private theorem pin_15 : (2 : ℚ) ^ 2 / 3 ^ 1 =
    ∏ j ∈ shortcutTraversalOddPositions cycleProductExamplePrefix 2,
      (1 + 1 / (3 * (cycleProductExamplePrefix j : ℚ))) :=
  shortcut_cycle_product_of_traversal cycleProductExamplePrefix 2 1 (by decide) (by decide)

-- Rejection probes: the zero orbit, empty traversal, nonclosed step, and a
-- count that incorrectly includes the closing endpoint cannot satisfy the inputs.
private theorem pin_16 : ¬ IsNonzeroTCycleTraversal (fun _ => 0) 1 := by decide

private theorem pin_17 (X : ℕ → ℤ) : ¬ IsNonzeroTCycleTraversal X 0 := by simp

private theorem pin_18 : ¬ IsNonzeroTCycleTraversal (fun j => if j = 0 then 1 else 2) 1 := by decide

private theorem pin_19 : shortcutTraversalOddCount cycleProductExamplePrefix 2 ≠ 2 := by decide

-- Counting distinct values loses multiplicity on the repeated positive cycle.
private theorem pin_20 : ((oddPositions 1 4).image fun j => collatzTZ^[j] 1) = {1} := by decide

private theorem pin_21 : (∏ x ∈ (oddPositions 1 4).image (fun j => collatzTZ^[j] 1),
    (1 + 1 / (3 * (x : ℚ)))) ≠ shortcutOddProduct 1 4 := by decide +kernel

-- A wrong factor denominator and integer division both change the identity.
private theorem pin_22 : (∏ j ∈ oddPositions 1 2,
    (1 + 1 / (2 * (collatzTZ^[j] 1 : ℚ)))) ≠ (2 : ℚ) ^ 2 / 3 ^ 1 := by decide +kernel

private theorem pin_23 : shortcutOddProduct 1 2 ≠ ((2 ^ 2 / 3 ^ 1 : ℤ) : ℚ) := by decide +kernel

end Collatz
