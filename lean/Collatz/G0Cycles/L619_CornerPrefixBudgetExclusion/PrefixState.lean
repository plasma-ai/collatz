/-
The filed L619 parity-prefix state and rational budget, connected in both
directions.  The time index is explicit in the even update.
-/
import Collatz.G0Cycles.L619_CornerPrefixBudgetExclusion.Constants

namespace Collatz.CornerPrefixBudget

open Finset

/-- `(f,b)` after the first `k` shortcut steps.  An odd step sends
`(f,b)` to `(f+1,3b)`; an even step at time `k` sends it to
`(f,b+2^k)`. -/
def prefixState (x : ℕ) : ℕ → ℕ × ℕ
  | 0 => (0, 0)
  | k + 1 =>
      let s := prefixState x k
      if parityVec x k = 1 then (s.1 + 1, 3 * s.2)
      else (s.1, s.2 + 2 ^ k)

/-- The filed positive carry budget, defined from the orbit sum rather than
from the integer recurrence. -/
def prefixBudget (x k : ℕ) : ℚ :=
  ∑ i ∈ Finset.range k,
    if parityVec x i = 0 then
      (2 : ℚ) ^ i / (3 : ℚ) ^ oddSteps x i
    else 0

/-- Two starts share their length-`k` shortcut parity prefix. -/
def SamePrefix (x y k : ℕ) : Prop :=
  ∀ i < k, parityVec x i = parityVec y i

theorem parityVec_le_one (x i : ℕ) : parityVec x i ≤ 1 := by
  exact Nat.le_of_lt_succ (Nat.mod_lt _ (by norm_num : 0 < 2))

theorem parityVec_eq_zero_or_one (x i : ℕ) :
    parityVec x i = 0 ∨ parityVec x i = 1 := by
  have h := parityVec_le_one x i
  omega

theorem oddSteps_succ (x k : ℕ) :
    oddSteps x (k + 1) = oddSteps x k + parityVec x k := by
  simp [oddSteps, Finset.sum_range_succ]

theorem prefixState_fst (x k : ℕ) :
    (prefixState x k).1 = oddSteps x k := by
  induction k with
  | zero => simp [prefixState, oddSteps]
  | succ k ih =>
      rw [oddSteps_succ]
      rcases parityVec_eq_zero_or_one x k with h | h
      · simp [prefixState, h, ih]
      · simp [prefixState, h, ih]

theorem prefixBudget_succ_of_odd {x k : ℕ} (h : parityVec x k = 1) :
    prefixBudget x (k + 1) = prefixBudget x k := by
  simp [prefixBudget, Finset.sum_range_succ, h]

theorem prefixBudget_succ_of_even {x k : ℕ} (h : parityVec x k = 0) :
    prefixBudget x (k + 1) =
      prefixBudget x k + (2 : ℚ) ^ k / (3 : ℚ) ^ oddSteps x k := by
  simp [prefixBudget, Finset.sum_range_succ, h]

/-- The orbit-sum budget is exactly the rational represented by the filed
integer state.  This is the statement-design seam that prevents the class
predicate from disconnecting from the orbit wording. -/
theorem prefixState_budget_spec (x k : ℕ) :
    (prefixState x k).1 = oddSteps x k ∧
      prefixBudget x k =
        ((prefixState x k).2 : ℚ) / (3 : ℚ) ^ (prefixState x k).1 := by
  induction k with
  | zero => simp [prefixState, prefixBudget, oddSteps]
  | succ k ih =>
      rcases hs : prefixState x k with ⟨f, b⟩
      have ih' := ih
      rw [hs] at ih'
      simp only at ih'
      rcases parityVec_eq_zero_or_one x k with h | h
      · have hodd : oddSteps x (k + 1) = oddSteps x k := by
          rw [oddSteps_succ, h, add_zero]
        have hstate : prefixState x (k + 1) = (f, b + 2 ^ k) := by
          simp [prefixState, hs, h]
        rw [hstate]
        constructor
        · simpa [hodd] using ih'.1
        · rw [prefixBudget_succ_of_even h, ih'.2, ← ih'.1]
          push_cast
          ring
      · have hodd : oddSteps x (k + 1) = oddSteps x k + 1 := by
          rw [oddSteps_succ, h]
        have hstate : prefixState x (k + 1) = (f + 1, 3 * b) := by
          simp [prefixState, hs, h]
        rw [hstate]
        constructor
        · calc
            f + 1 = oddSteps x k + 1 := congrArg (fun n => n + 1) ih'.1
            _ = oddSteps x (k + 1) := hodd.symm
        · rw [prefixBudget_succ_of_odd h, ih'.2, pow_succ]
          push_cast
          ring

theorem prefixState_eq_of_samePrefix {x y k : ℕ} (h : SamePrefix x y k) :
    prefixState x k = prefixState y k := by
  induction k with
  | zero => rfl
  | succ k ih =>
      have hpre : SamePrefix x y k := by
        intro i hi
        exact h i (by omega)
      have hk : parityVec x k = parityVec y k := h k (by omega)
      have ih' := ih hpre
      simp [prefixState, ih', hk]

theorem oddSteps_eq_of_samePrefix {x y k : ℕ} (h : SamePrefix x y k) :
    oddSteps x k = oddSteps y k := by
  rw [← prefixState_fst x k, ← prefixState_fst y k,
    prefixState_eq_of_samePrefix h]

theorem prefixBudget_eq_of_samePrefix {x y k : ℕ} (h : SamePrefix x y k) :
    prefixBudget x k = prefixBudget y k := by
  have hs := prefixState_eq_of_samePrefix h
  calc
    prefixBudget x k =
        ((prefixState x k).2 : ℚ) / (3 : ℚ) ^ (prefixState x k).1 :=
      (prefixState_budget_spec x k).2
    _ = ((prefixState y k).2 : ℚ) / (3 : ℚ) ^ (prefixState y k).1 := by rw [hs]
    _ = prefixBudget y k := (prefixState_budget_spec y k).2.symm

end Collatz.CornerPrefixBudget
