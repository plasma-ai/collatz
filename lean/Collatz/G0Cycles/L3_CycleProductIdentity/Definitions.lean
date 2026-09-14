import Collatz.G0Cycles.L2_CycleEquationAdmissibility.Statement
import Mathlib.Data.Finset.Lattice.Fold

/-!
# Finite displayed-traversal definitions for L3

The traversal, position set, count and minimum retain their original definition
bodies and names. Only indices through the closing endpoint are constrained;
positions below that endpoint count repeated occurrences separately.

The minimum includes the closing endpoint to remain total at `n = 0`. For a
positive-length closed traversal that endpoint repeats `X 0`, so the same
minimum is attained before return. No least-period or minimum-start condition
is imposed. The map `collatzTZ` is defined in L2's statement file.
-/

namespace Collatz

/-- A displayed shortcut traversal `X 0, ..., X n = X 0` on nonzero integers.
Only indices through `n` are constrained. There is no primitivity, distinctness,
positivity, or minimum-rotation hypothesis. -/
abbrev IsNonzeroTCycleTraversal (X : ℕ → ℤ) (n : ℕ) : Prop :=
  0 < n ∧ (∀ j ≤ n, X j ≠ 0) ∧
    (∀ j < n, X (j + 1) = collatzTZ (X j)) ∧ X n = X 0

/-- Odd step positions of a displayed traversal. Filtering positions, rather
than values, preserves multiplicity on repeated traversals. Index `n` is absent. -/
def shortcutTraversalOddPositions (X : ℕ → ℤ) (n : ℕ) : Finset ℕ :=
  (Finset.range n).filter fun j => X j % 2 = 1

/-- The number of odd steps in the displayed finite prefix. -/
def shortcutTraversalOddCount (X : ℕ → ℤ) (n : ℕ) : ℕ :=
  (shortcutTraversalOddPositions X n).card

/-- The least value of the displayed prefix `X 0, ..., X n`. Including the
closing endpoint makes this definition total even when `n = 0`; public cycle
theorems still require the retained positive-return-length predicate. -/
def shortcutTraversalMin (X : ℕ → ℤ) (n : ℕ) : ℤ :=
  (Finset.range (n + 1)).inf' Finset.nonempty_range_add_one X

end Collatz
