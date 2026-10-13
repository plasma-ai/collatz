import Collatz.G0Cycles.L3_CycleProductIdentity.Positive

/-!
# L3 clause (v): negative factors and the reversed power comparison

A genuine nonzero closed traversal has an odd step. Derive that fact from the
retained traversal and L2 interfaces, then compare its nonempty product of
factors in (0,1) with 1. Negativity constrains only the displayed prefix.
-/

namespace Collatz

/-- Every actual nonzero shortcut traversal of positive return length has an
odd step, regardless of sign. This is a conclusion, not an extra cycle premise. -/
theorem IsNonzeroTCycleTraversal.oddCount_pos {X : ℕ → ℤ} {n : ℕ}
    (h : IsNonzeroTCycleTraversal X n) : 0 < shortcutTraversalOddCount X n := by
  rw [h.oddCount_eq]
  exact oddStepsZ_pos_of_periodic (h.2.1 0 (Nat.zero_le n)) h.1 h.periodic

/-- For an actual traversal the source's negative-prefix condition is
equivalent to a negative start. Values after the return remain unrestricted. -/
theorem IsNonzeroTCycleTraversal.negative_iff_start {X : ℕ → ℤ} {n : ℕ}
    (h : IsNonzeroTCycleTraversal X n) :
    (∀ j ≤ n, X j ≤ -1) ↔ X 0 < 0 := by
  constructor
  · intro hneg
    have := hneg 0 (Nat.zero_le n)
    omega
  · intro hneg j hj
    rw [h.eq_iterate hj]
    have := iterate_collatzTZ_neg hneg j
    omega

/-- Closure identifies the negative-prefix conditions with and without the
closing endpoint. Neither condition restricts the tail beyond that endpoint. -/
theorem IsNonzeroTCycleTraversal.negative_iff_before_return {X : ℕ → ℤ} {n : ℕ}
    (h : IsNonzeroTCycleTraversal X n) :
    (∀ j ≤ n, X j ≤ -1) ↔ ∀ j < n, X j ≤ -1 := by
  constructor
  · intro hneg j hj
    exact hneg j (Nat.le_of_lt hj)
  · intro hneg j hj
    rcases lt_or_eq_of_le hj with hj | rfl
    · exact hneg j hj
    · rw [h.2.2.2]
      exact hneg 0 h.1

/-- The source proof's stronger rational bracket for a negative integer.
The lower endpoint is attained at -1; the upper endpoint is always excluded. -/
theorem shortcut_negative_factor_bounds {x : ℤ} (hx : x ≤ -1) :
    (2 : ℚ) / 3 ≤ 1 + 1 / (3 * (x : ℚ)) ∧
      1 + 1 / (3 * (x : ℚ)) < 1 := by
  have hxq : (x : ℚ) ≤ -1 := by exact_mod_cast hx
  have hdenneg : (3 : ℚ) * (x : ℚ) < 0 := by linarith
  constructor
  · have hrec : -(1 : ℚ) / 3 ≤ 1 / (3 * (x : ℚ)) := by
      rw [le_div_iff_of_neg hdenneg]
      linarith
    linarith
  · have hrec : 1 / (3 * (x : ℚ)) < 0 :=
      div_neg_of_pos_of_neg one_pos hdenneg
    linarith

/-- The rational negative factor bracket at exactly the odd positions. -/
theorem shortcut_negative_factors_of_traversal (X : ℕ → ℤ) (n : ℕ)
    (hneg : ∀ j ≤ n, X j ≤ -1) :
    ∀ j ∈ shortcutTraversalOddPositions X n,
      (2 : ℚ) / 3 ≤ 1 + 1 / (3 * (X j : ℚ)) ∧
        1 + 1 / (3 * (X j : ℚ)) < 1 := by
  intro j hj
  exact shortcut_negative_factor_bounds
    (hneg j (Nat.le_of_lt ((mem_shortcutTraversalOddPositions X n j).1 hj).1))

/-- Clause (v): the actual odd count is positive, each real correction
factor is in (0,1), and the power inequality in ℕ reverses. In particular,
positive odd count and nonempty product are not added as hypotheses. -/
theorem shortcut_negative_cycle_of_traversal (X : ℕ → ℤ) (n k : ℕ)
    (h : IsNonzeroTCycleTraversal X n) (hk : shortcutTraversalOddCount X n = k)
    (hneg : ∀ j ≤ n, X j ≤ -1) :
    0 < k ∧
      (∀ j ∈ shortcutTraversalOddPositions X n,
        (0 : ℝ) < 1 + 1 / (3 * (X j : ℝ)) ∧
          1 + 1 / (3 * (X j : ℝ)) < 1) ∧ (2 : ℕ) ^ n < 3 ^ k := by
  have hkpos : 0 < k := hk ▸ h.oddCount_pos
  have hfactor := shortcut_negative_factors_of_traversal X n hneg
  have hnonempty : (shortcutTraversalOddPositions X n).Nonempty :=
    Finset.card_pos.1 h.oddCount_pos
  have hprod : (∏ j ∈ shortcutTraversalOddPositions X n,
      (1 + 1 / (3 * (X j : ℚ)))) < (1 : ℚ) := by
    simpa only [Finset.prod_const_one] using
      (Finset.prod_lt_prod_of_nonempty₀
        (f := fun j => 1 + 1 / (3 * (X j : ℚ))) (g := fun _ => (1 : ℚ))
        (fun j hj => by linarith [(hfactor j hj).1])
        (fun j hj => (hfactor j hj).2) hnonempty)
  rw [← shortcut_cycle_product_of_traversal X n k h hk] at hprod
  have hpow : (2 : ℚ) ^ n < 3 ^ k :=
    (div_lt_one (by positivity : (0 : ℚ) < 3 ^ k)).1 hprod
  refine ⟨hkpos, ?_, by exact_mod_cast hpow⟩
  intro j hj
  constructor
  · have hqpos : (0 : ℚ) < 1 + 1 / (3 * (X j : ℚ)) :=
      lt_of_lt_of_le (by norm_num) (hfactor j hj).1
    exact_mod_cast hqpos
  · exact_mod_cast (hfactor j hj).2

end Collatz
