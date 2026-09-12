import Collatz.G0Cycles.L3_CycleProductIdentity.Traversal
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-!
# L3 clause (i): the rational cycle product identity

The proof telescopes the step ratios and collects the odd-step factors.
Only the product identity is formalized here. The logarithmic inequalities,
convergent window, and negative-cycle inequalities of L3 are not claimed.
These are plain `Collatz` declarations, with no L3 claim surface.
-/

namespace Collatz

/-- The product over odd *positions* before the return time. All arithmetic
inside a factor is rational; no integer division occurs in the product. -/
def shortcutOddProduct (x : ℤ) (n : ℕ) : ℚ :=
  ∏ j ∈ oddPositions x n, (1 + 1 / (3 * (collatzTZ^[j] x : ℚ)))

/-- The even step ratio in the prose proof. L2's exact integer step equation
is transported to rational arithmetic before division. -/
theorem shortcut_step_ratio_even {x : ℤ} (hx : x ≠ 0) (he : x % 2 = 0) :
    (collatzTZ x : ℚ) / (x : ℚ) = 1 / 2 := by
  have hstep : 2 * collatzTZ x = x := by
    simpa [parityZ_of_even he] using two_mul_collatzTZ x
  have hrat : (2 : ℚ) * (collatzTZ x : ℚ) = (x : ℚ) := by
    exact_mod_cast hstep
  have hval : (collatzTZ x : ℚ) = (x : ℚ) / 2 := by linarith
  have hxq : (x : ℚ) ≠ 0 := by exact_mod_cast hx
  rw [hval]
  field_simp

/-- The odd step ratio in the prose proof, valid for either sign of `x`. -/
theorem shortcut_step_ratio_odd {x : ℤ} (hx : x ≠ 0) (ho : x % 2 = 1) :
    (collatzTZ x : ℚ) / (x : ℚ) = (3 / 2) * (1 + 1 / (3 * (x : ℚ))) := by
  have hstep : 2 * collatzTZ x = 3 * x + 1 := by
    simpa [parityZ_of_odd ho] using two_mul_collatzTZ x
  have hrat : (2 : ℚ) * (collatzTZ x : ℚ) = 3 * (x : ℚ) + 1 := by
    exact_mod_cast hstep
  have hval : (collatzTZ x : ℚ) = (3 * (x : ℚ) + 1) / 2 := by linarith
  have hxq : (x : ℚ) ≠ 0 := by exact_mod_cast hx
  rw [hval]
  field_simp

/-- A unified step ratio: the correction factor is present precisely at an
odd step, and each step contributes one factor of 2 in the denominator. -/
theorem shortcut_step_ratio {x : ℤ} (hx : x ≠ 0) :
    (collatzTZ x : ℚ) / (x : ℚ) =
      (3 : ℚ) ^ parityZ x / 2 *
        (if parityZ x = 1 then 1 + 1 / (3 * (x : ℚ)) else 1) := by
  rcases Int.emod_two_eq_zero_or_one x with he | ho
  · rw [shortcut_step_ratio_even hx he, parityZ_of_even he]
    norm_num
  · rw [shortcut_step_ratio_odd hx ho, parityZ_of_odd ho]
    norm_num

/-- Telescoping on any nonzero finite orbit segment, without a return
hypothesis. Its `n = 0` case is an auxiliary empty product, not a cycle. -/
theorem shortcut_ratio_product (x : ℤ) (hx : x ≠ 0) (n : ℕ) :
    (∏ j ∈ Finset.range n,
      (collatzTZ^[j + 1] x : ℚ) / (collatzTZ^[j] x : ℚ)) =
        (collatzTZ^[n] x : ℚ) / (x : ℚ) := by
  have hxq : (x : ℚ) ≠ 0 := by exact_mod_cast hx
  induction n with
  | zero => simp [hxq]
  | succ n ih =>
    rw [Finset.prod_range_succ, ih]
    have hnq : (collatzTZ^[n] x : ℚ) ≠ 0 := by
      exact_mod_cast iterate_collatzTZ_ne_zero hx n
    field_simp

/-- Collect the n factors of 2, the k factors of 3, and the correction
factors at exactly the odd positions. L2's k is the parity-indicator sum. -/
theorem shortcut_ratio_product_factorization (x : ℤ) (hx : x ≠ 0) (n : ℕ) :
    (∏ j ∈ Finset.range n,
      (collatzTZ^[j + 1] x : ℚ) / (collatzTZ^[j] x : ℚ)) =
        (3 : ℚ) ^ oddStepsZ x n / 2 ^ n * shortcutOddProduct x n := by
  calc
    (∏ j ∈ Finset.range n,
      (collatzTZ^[j + 1] x : ℚ) / (collatzTZ^[j] x : ℚ)) =
        ∏ j ∈ Finset.range n,
          ((3 : ℚ) ^ parityZ (collatzTZ^[j] x) / 2 *
            (if parityZ (collatzTZ^[j] x) = 1 then
              1 + 1 / (3 * (collatzTZ^[j] x : ℚ)) else 1)) := by
          refine Finset.prod_congr rfl fun j _ => ?_
          rw [Function.iterate_succ_apply']
          exact shortcut_step_ratio (iterate_collatzTZ_ne_zero hx j)
    _ = (3 : ℚ) ^ oddStepsZ x n / 2 ^ n * shortcutOddProduct x n := by
      rw [Finset.prod_mul_distrib, Finset.prod_div_distrib]
      simp only [Finset.prod_pow_eq_pow_sum, Finset.prod_const, Finset.card_range]
      rw [← Finset.prod_filter]
      rfl

/-- Clause (i), on the canonical iterate traversal. The positive return length
need not be minimal. Nonzero starts of both signs are admitted. -/
theorem shortcut_cycle_product_iterate (x : ℤ) (n : ℕ) (hx : x ≠ 0)
    (_hn : 0 < n) (hper : collatzTZ^[n] x = x) :
    (2 : ℚ) ^ n / 3 ^ oddStepsZ x n = shortcutOddProduct x n := by
  have hxq : (x : ℚ) ≠ 0 := by exact_mod_cast hx
  have h := shortcut_ratio_product x hx n
  rw [hper, div_self hxq, shortcut_ratio_product_factorization x hx n] at h
  have htwo : (2 : ℚ) ^ n ≠ 0 := pow_ne_zero _ (by norm_num)
  have hthree : (3 : ℚ) ^ oddStepsZ x n ≠ 0 := pow_ne_zero _ (by norm_num)
  apply (div_eq_iff hthree).2
  field_simp at h
  nlinarith [h]

/-- Clause (i) with a named odd-step count k. The count equality is part of
the hypotheses, rather than an unconstrained exponent parameter. -/
theorem shortcut_cycle_product (x : ℤ) (n k : ℕ) (hx : x ≠ 0)
    (hn : 0 < n) (hper : collatzTZ^[n] x = x) (hk : oddStepsZ x n = k) :
    (2 : ℚ) ^ n / 3 ^ k = shortcutOddProduct x n := by
  simpa only [hk] using shortcut_cycle_product_iterate x n hx hn hper

/-- Clause (i) in displayed-traversal form: any nonzero integer shortcut
traversal with n steps and exactly k odd steps satisfies the rational identity.
The product is over odd positions `0 ≤ j < n`, so repeated visits contribute
repeated factors and the closing endpoint is not counted twice. -/
theorem shortcut_cycle_product_of_traversal (X : ℕ → ℤ) (n k : ℕ)
    (h : IsNonzeroTCycleTraversal X n) (hk : shortcutTraversalOddCount X n = k) :
    (2 : ℚ) ^ n / 3 ^ k =
      ∏ j ∈ shortcutTraversalOddPositions X n, (1 + 1 / (3 * (X j : ℚ))) := by
  have hcount : oddStepsZ (X 0) n = k := h.oddCount_eq.symm.trans hk
  calc
    (2 : ℚ) ^ n / 3 ^ k = shortcutOddProduct (X 0) n :=
      shortcut_cycle_product (X 0) n k (h.2.1 0 (Nat.zero_le n)) h.1 h.periodic hcount
    _ = ∏ j ∈ shortcutTraversalOddPositions X n,
        (1 + 1 / (3 * (X j : ℚ))) := by
      rw [shortcutOddProduct, ← h.oddPositions_eq]
      refine Finset.prod_congr rfl fun j hj => ?_
      rw [h.eq_iterate (Nat.le_of_lt ((mem_shortcutTraversalOddPositions X n j).1 hj).1)]

end Collatz
