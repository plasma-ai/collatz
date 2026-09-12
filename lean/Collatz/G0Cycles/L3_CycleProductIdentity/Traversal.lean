import Collatz.G0Cycles.L2_CycleEquationAdmissibility.Proof
import Mathlib.Algebra.Ring.Int.Parity

/-!
# Nonzero shortcut traversals for the L3 product fragment

These plain-namespace declarations describe the hypotheses of L3 clause (i).
A traversal has a positive return length, which need not be its least period.
Positions count repeated visits separately. The values after the closing
endpoint of the displayed finite prefix are unconstrained.
-/

namespace Collatz

/-- A displayed shortcut traversal `X 0, ..., X n = X 0` on nonzero integers.
Only indices through `n` are constrained. There is no primitivity, distinctness,
positivity, or minimum-rotation hypothesis. -/
abbrev IsNonzeroTCycleTraversal (X : ℕ → ℤ) (n : ℕ) : Prop :=
  0 < n ∧ (∀ j ≤ n, X j ≠ 0) ∧
    (∀ j < n, X (j + 1) = collatzTZ (X j)) ∧ X n = X 0

/-- L2's parity indicator detects odd integers, including negative integers. -/
theorem parityZ_eq_one_iff_odd (x : ℤ) : parityZ x = 1 ↔ Odd x := by
  rw [Int.odd_iff]
  unfold parityZ
  split <;> omega

/-- The nonzero domain is preserved at every step of an integer shortcut orbit. -/
theorem iterate_collatzTZ_ne_zero {x : ℤ} (hx : x ≠ 0) (j : ℕ) :
    collatzTZ^[j] x ≠ 0 := by
  rcases lt_or_gt_of_ne hx with hneg | hpos
  · exact ne_of_lt (iterate_collatzTZ_neg hneg j)
  · exact ne_of_gt (iterate_collatzTZ_pos hpos j)

/-- An arbitrary displayed traversal agrees with the canonical iterate on its
entire finite prefix, including the closing endpoint. -/
theorem IsNonzeroTCycleTraversal.eq_iterate {X : ℕ → ℤ} {n : ℕ}
    (h : IsNonzeroTCycleTraversal X n) {j : ℕ} (hj : j ≤ n) :
    X j = collatzTZ^[j] (X 0) := by
  induction j with
  | zero => rfl
  | succ j ih =>
    rw [h.2.2.1 j (by omega), ih (by omega), Function.iterate_succ_apply']

/-- The displayed closing equation is the iterate return equation. -/
theorem IsNonzeroTCycleTraversal.periodic {X : ℕ → ℤ} {n : ℕ}
    (h : IsNonzeroTCycleTraversal X n) : collatzTZ^[n] (X 0) = X 0 := by
  rw [← h.eq_iterate (le_refl n)]
  exact h.2.2.2

/-- Conversely, every nonzero periodic start with positive return length gives
a displayed traversal. The return length need not be minimal. -/
theorem isNonzeroTCycleTraversal_iterate_iff (x : ℤ) (n : ℕ) :
    IsNonzeroTCycleTraversal (fun j => collatzTZ^[j] x) n ↔
      x ≠ 0 ∧ 0 < n ∧ collatzTZ^[n] x = x := by
  constructor
  · intro h
    exact ⟨by simpa using h.2.1 0 (Nat.zero_le n), h.1, by simpa using h.2.2.2⟩
  · rintro ⟨hx, hn, hper⟩
    exact ⟨hn, fun j _ => iterate_collatzTZ_ne_zero hx j,
      fun j _ => Function.iterate_succ_apply' collatzTZ j x, by simpa using hper⟩

/-- Odd step positions of a displayed traversal. Filtering positions, rather
than values, preserves multiplicity on repeated traversals. Index `n` is absent. -/
def shortcutTraversalOddPositions (X : ℕ → ℤ) (n : ℕ) : Finset ℕ :=
  (Finset.range n).filter fun j => X j % 2 = 1

/-- The number of odd steps in the displayed finite prefix. -/
def shortcutTraversalOddCount (X : ℕ → ℤ) (n : ℕ) : ℕ :=
  (shortcutTraversalOddPositions X n).card

/-- Membership spells out exactly the odd-step range in the prose clause. -/
theorem mem_shortcutTraversalOddPositions (X : ℕ → ℤ) (n j : ℕ) :
    j ∈ shortcutTraversalOddPositions X n ↔ j < n ∧ Odd (X j) := by
  simp [shortcutTraversalOddPositions, Int.odd_iff]

/-- The displayed positions and L2's canonical odd positions coincide. -/
theorem IsNonzeroTCycleTraversal.oddPositions_eq {X : ℕ → ℤ} {n : ℕ}
    (h : IsNonzeroTCycleTraversal X n) :
    shortcutTraversalOddPositions X n = oddPositions (X 0) n := by
  ext j
  simp only [mem_shortcutTraversalOddPositions, oddPositions,
    Finset.mem_filter, Finset.mem_range, parityZ_eq_one_iff_odd]
  constructor
  · rintro ⟨hj, hodd⟩
    exact ⟨hj, by simpa only [h.eq_iterate (Nat.le_of_lt hj)] using hodd⟩
  · rintro ⟨hj, hodd⟩
    exact ⟨hj, by simpa only [h.eq_iterate (Nat.le_of_lt hj)] using hodd⟩

/-- The displayed odd count is L2's sum of parity indicators. -/
theorem IsNonzeroTCycleTraversal.oddCount_eq {X : ℕ → ℤ} {n : ℕ}
    (h : IsNonzeroTCycleTraversal X n) :
    shortcutTraversalOddCount X n = oddStepsZ (X 0) n := by
  rw [shortcutTraversalOddCount, h.oddPositions_eq, card_oddPositions]

end Collatz
