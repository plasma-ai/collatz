import Collatz.G0Cycles.L3_CycleProductIdentity.Product
import Mathlib.Algebra.Order.BigOperators.GroupWithZero.Finset
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Data.Finset.Lattice.Fold
import Mathlib.Data.Rat.BigOperators
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-!
# L3 clause (ii): positive-cycle inequalities

The retained rational product identity gives the natural power comparison.
Its real cast gives an exact sum of logarithms, bounded using the attained
minimum of the displayed traversal. Positivity constrains only indices through
the closing endpoint. Periods need not be minimal, and odd positions retain
repeated visits. Clauses (iii)-(v) and a whole L3 claim surface are not asserted.
-/

namespace Collatz

/-- The least value of the displayed prefix `X 0, ..., X n`. Including the
closing endpoint makes this definition total even when `n = 0`; public cycle
theorems still require the retained positive-return-length predicate. -/
def shortcutTraversalMin (X : ℕ → ℤ) (n : ℕ) : ℤ :=
  (Finset.range (n + 1)).inf' Finset.nonempty_range_add_one X

/-- The traversal minimum is a lower bound at every displayed position. -/
theorem shortcutTraversalMin_le (X : ℕ → ℤ) {n j : ℕ} (hj : j ≤ n) :
    shortcutTraversalMin X n ≤ X j :=
  Finset.inf'_le X (Finset.mem_range.2 (Nat.lt_succ_of_le hj))

/-- The minimum is attained by a displayed value, not an arbitrary lower bound. -/
theorem exists_shortcutTraversalMin_eq (X : ℕ → ℤ) (n : ℕ) :
    ∃ j ≤ n, shortcutTraversalMin X n = X j := by
  obtain ⟨j, hj, hmin⟩ :=
    Finset.exists_mem_eq_inf' (s := Finset.range (n + 1))
      Finset.nonempty_range_add_one X
  exact ⟨j, Nat.lt_succ_iff.1 (Finset.mem_range.1 hj), hmin⟩

/-- Closure makes the minimum attainable before the return index as well.
Together with `shortcutTraversalMin_le`, this identifies the same minimum on
`0 ≤ j < n`; the duplicate endpoint changes neither minimum. -/
theorem IsNonzeroTCycleTraversal.exists_min_before_return {X : ℕ → ℤ} {n : ℕ}
    (h : IsNonzeroTCycleTraversal X n) :
    ∃ j < n, shortcutTraversalMin X n = X j := by
  obtain ⟨j, hj, hmin⟩ := exists_shortcutTraversalMin_eq X n
  rcases lt_or_eq_of_le hj with hj | rfl
  · exact ⟨j, hj, hmin⟩
  · exact ⟨0, h.1, hmin.trans h.2.2.2⟩

/-- Positivity of the displayed values implies positivity of their minimum. -/
theorem shortcutTraversalMin_pos (X : ℕ → ℤ) (n : ℕ)
    (hpos : ∀ j ≤ n, 0 < X j) : 0 < shortcutTraversalMin X n := by
  obtain ⟨j, hj, hmin⟩ := exists_shortcutTraversalMin_eq X n
  rw [hmin]
  exact hpos j hj

/-- On an actual traversal, a positive start is equivalent to positivity of
the entire displayed prefix. No condition on the tail of `X` is introduced. -/
theorem IsNonzeroTCycleTraversal.positive_iff_start {X : ℕ → ℤ} {n : ℕ}
    (h : IsNonzeroTCycleTraversal X n) :
    (∀ j ≤ n, 0 < X j) ↔ 0 < X 0 := by
  constructor
  · intro hpos
    exact hpos 0 (Nat.zero_le n)
  · intro hpos j hj
    rw [h.eq_iterate hj]
    exact iterate_collatzTZ_pos hpos j

/-- Including or excluding the closing endpoint gives the same positivity
condition on a positive-length closed traversal. -/
theorem IsNonzeroTCycleTraversal.positive_iff_before_return {X : ℕ → ℤ} {n : ℕ}
    (h : IsNonzeroTCycleTraversal X n) :
    (∀ j ≤ n, 0 < X j) ↔ ∀ j < n, 0 < X j := by
  constructor
  · intro hpos j hj
    exact hpos j (Nat.le_of_lt hj)
  · intro hpos j hj
    rcases lt_or_eq_of_le hj with hj | rfl
    · exact hpos j hj
    · rw [h.2.2.2]
      exact hpos 0 h.1

/-- A positive integer gives a rational correction factor strictly above 1. -/
theorem shortcut_factor_gt_one {x : ℤ} (hx : 0 < x) :
    (1 : ℚ) < 1 + 1 / (3 * (x : ℚ)) := by
  have hxq : (0 : ℚ) < x := by exact_mod_cast hx
  have hrec : (0 : ℚ) < 1 / (3 * (x : ℚ)) := by positivity
  linarith

/-- The same correction-factor comparison in real arithmetic. -/
theorem shortcut_factor_gt_one_real {x : ℤ} (hx : 0 < x) :
    (1 : ℝ) < 1 + 1 / (3 * (x : ℝ)) := by
  exact_mod_cast shortcut_factor_gt_one hx

/-- The factors at exactly the odd positions exceed 1. The local bound needs
only positivity of the finite prefix; closure is used for the cycle product. -/
theorem shortcut_positive_factors_of_traversal (X : ℕ → ℤ) (n : ℕ)
    (hpos : ∀ j ≤ n, 0 < X j) :
    ∀ j ∈ shortcutTraversalOddPositions X n,
      (1 : ℚ) < 1 + 1 / (3 * (X j : ℚ)) := by
  intro j hj
  exact shortcut_factor_gt_one
    (hpos j (Nat.le_of_lt ((mem_shortcutTraversalOddPositions X n j).1 hj).1))

/-- Clause (ii-a): every odd-position factor exceeds 1 in the reals and
`2^n > 3^k` in the naturals. The power comparison follows from the retained
rational product identity and a nonempty product of factors above 1. -/
theorem shortcut_positive_cycle_of_traversal (X : ℕ → ℤ) (n k : ℕ)
    (h : IsNonzeroTCycleTraversal X n) (hk : shortcutTraversalOddCount X n = k)
    (hkpos : 0 < k) (hpos : ∀ j ≤ n, 0 < X j) :
    (∀ j ∈ shortcutTraversalOddPositions X n,
      (1 : ℝ) < 1 + 1 / (3 * (X j : ℝ))) ∧ (3 : ℕ) ^ k < 2 ^ n := by
  have hfactor := shortcut_positive_factors_of_traversal X n hpos
  have hcard : (shortcutTraversalOddPositions X n).card = k := hk
  have hnonempty : (shortcutTraversalOddPositions X n).Nonempty :=
    Finset.card_pos.1 (hcard.symm ▸ hkpos)
  have hprod : (1 : ℚ) <
      ∏ j ∈ shortcutTraversalOddPositions X n, (1 + 1 / (3 * (X j : ℚ))) := by
    simpa only [Finset.prod_const_one] using
      (Finset.prod_lt_prod_of_nonempty (f := fun _ => (1 : ℚ))
        (fun _ _ => by norm_num) hfactor hnonempty)
  rw [← shortcut_cycle_product_of_traversal X n k h hk] at hprod
  have hpow : (3 : ℚ) ^ k < 2 ^ n := by
    simpa only [one_mul] using (lt_div_iff₀ (by positivity : (0 : ℚ) < 3 ^ k)).1 hprod
  constructor
  · intro j hj
    exact_mod_cast hfactor j hj
  · exact_mod_cast hpow

/-- Clause (i) transported to the reals by the rational cast. The factors
and division are real, and the traversal and odd-position count are unchanged. -/
theorem shortcut_cycle_product_real_of_traversal (X : ℕ → ℤ) (n k : ℕ)
    (h : IsNonzeroTCycleTraversal X n) (hk : shortcutTraversalOddCount X n = k) :
    (2 : ℝ) ^ n / 3 ^ k =
      ∏ j ∈ shortcutTraversalOddPositions X n, (1 + 1 / (3 * (X j : ℝ))) := by
  have hq := shortcut_cycle_product_of_traversal X n k h hk
  have hr := congrArg (fun q : ℚ => (q : ℝ)) hq
  simpa using hr

/-- Taking natural logarithms of the cycle product gives this exact sum.
The product and sum use the same odd positions, with every visit counted. -/
theorem shortcut_cycle_log_sum_of_traversal (X : ℕ → ℤ) (n k : ℕ)
    (h : IsNonzeroTCycleTraversal X n) (hk : shortcutTraversalOddCount X n = k)
    (hpos : ∀ j ≤ n, 0 < X j) :
    (n : ℝ) * Real.log 2 - (k : ℝ) * Real.log 3 =
      ∑ j ∈ shortcutTraversalOddPositions X n,
        Real.log (1 + 1 / (3 * (X j : ℝ))) := by
  have hne : ∀ j ∈ shortcutTraversalOddPositions X n,
      (1 + 1 / (3 * (X j : ℝ))) ≠ 0 := by
    intro j hj
    have hx := hpos j (Nat.le_of_lt ((mem_shortcutTraversalOddPositions X n j).1 hj).1)
    exact ne_of_gt (lt_trans zero_lt_one (shortcut_factor_gt_one_real hx))
  rw [← Real.log_prod hne, ← shortcut_cycle_product_real_of_traversal X n k h hk,
    Real.log_div (by positivity) (by positivity), Real.log_pow, Real.log_pow]

/-- Clause (ii-b), in the prose's exact real-log form. The first and last
comparisons are strict; the middle comparison allows equality. The minimum is
over all displayed values, with neither a minimum-start nor least-period premise. -/
theorem shortcut_positive_cycle_log_bounds_of_traversal (X : ℕ → ℤ) (n k : ℕ)
    (h : IsNonzeroTCycleTraversal X n) (hk : shortcutTraversalOddCount X n = k)
    (hkpos : 0 < k) (hpos : ∀ j ≤ n, 0 < X j) :
    0 < (n : ℝ) * Real.log 2 - (k : ℝ) * Real.log 3 ∧
      (n : ℝ) * Real.log 2 - (k : ℝ) * Real.log 3 ≤
        (k : ℝ) * Real.log (1 + 1 / (3 * (shortcutTraversalMin X n : ℝ))) ∧
      (k : ℝ) * Real.log (1 + 1 / (3 * (shortcutTraversalMin X n : ℝ))) <
        (k : ℝ) / (3 * (shortcutTraversalMin X n : ℝ)) := by
  have hcard : (shortcutTraversalOddPositions X n).card = k := hk
  have hnonempty : (shortcutTraversalOddPositions X n).Nonempty :=
    Finset.card_pos.1 (hcard.symm ▸ hkpos)
  have hfactor : ∀ j ∈ shortcutTraversalOddPositions X n,
      (1 : ℝ) < 1 + 1 / (3 * (X j : ℝ)) := by
    intro j hj
    exact shortcut_factor_gt_one_real
      (hpos j (Nat.le_of_lt ((mem_shortcutTraversalOddPositions X n j).1 hj).1))
  have hsum := shortcut_cycle_log_sum_of_traversal X n k h hk hpos
  have hmin : (0 : ℝ) < shortcutTraversalMin X n := by
    exact_mod_cast shortcutTraversalMin_pos X n hpos
  have hkr : (0 : ℝ) < k := by exact_mod_cast hkpos
  refine ⟨?_, ?_, ?_⟩
  · rw [hsum]
    exact Finset.sum_pos (fun j hj => Real.log_pos (hfactor j hj)) hnonempty
  · calc
      (n : ℝ) * Real.log 2 - (k : ℝ) * Real.log 3 =
          ∑ j ∈ shortcutTraversalOddPositions X n,
            Real.log (1 + 1 / (3 * (X j : ℝ))) := hsum
      _ ≤ ∑ _j ∈ shortcutTraversalOddPositions X n,
          Real.log (1 + 1 / (3 * (shortcutTraversalMin X n : ℝ))) := by
        apply Finset.sum_le_sum
        intro j hj
        apply Real.log_le_log (lt_trans zero_lt_one (hfactor j hj))
        have hxle : (shortcutTraversalMin X n : ℝ) ≤ (X j : ℝ) := by
          exact_mod_cast shortcutTraversalMin_le X
            (Nat.le_of_lt ((mem_shortcutTraversalOddPositions X n j).1 hj).1)
        have hdenle : (3 : ℝ) * (shortcutTraversalMin X n : ℝ) ≤ 3 * (X j : ℝ) := by
          linarith
        have hinv : (1 : ℝ) / (3 * (X j : ℝ)) ≤
            1 / (3 * (shortcutTraversalMin X n : ℝ)) :=
          one_div_le_one_div_of_le (by positivity) hdenle
        linarith only [hinv]
      _ = (k : ℝ) * Real.log (1 + 1 / (3 * (shortcutTraversalMin X n : ℝ))) := by
        simp only [Finset.sum_const, nsmul_eq_mul, hcard]
  · have hrec : (0 : ℝ) < 1 / (3 * (shortcutTraversalMin X n : ℝ)) := by
      positivity
    have hlog : Real.log (1 + 1 / (3 * (shortcutTraversalMin X n : ℝ))) <
        1 / (3 * (shortcutTraversalMin X n : ℝ)) := by
      have := Real.log_lt_sub_one_of_pos
        (x := 1 + 1 / (3 * (shortcutTraversalMin X n : ℝ)))
        (by positivity) (by linarith)
      linarith
    calc
      (k : ℝ) * Real.log (1 + 1 / (3 * (shortcutTraversalMin X n : ℝ))) <
          (k : ℝ) * (1 / (3 * (shortcutTraversalMin X n : ℝ))) :=
        mul_lt_mul_of_pos_left hlog hkr
      _ = (k : ℝ) / (3 * (shortcutTraversalMin X n : ℝ)) := by ring

end Collatz
