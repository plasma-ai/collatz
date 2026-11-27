import Collatz.G0Cycles.L3_CycleProductIdentity.Convergents
import Collatz.G0Cycles.L3_CycleProductIdentity.Negative
import Collatz.G0Cycles.L3_CycleProductIdentity.AuthorChecksPositive

/-!
# Author checks for L3 clauses (iii)–(v)

Small exact fixtures exercise the real approximation bound, the two sufficient
windows, reduction of a repeated traversal's ratio, negative cycles, and the
finite-prefix convention. These checks confer no independent fidelity warrant.
Their computations are in the kernel; no external certificate is consumed.
-/

namespace Collatz

-- Clause (iii) on the base prefix, its even-start rotation, and a repetition.
private theorem pin_1 : 0 < 2 - Real.logb 2 3 ∧
    2 - Real.logb 2 3 < 1 / (3 * Real.log 2) := by
  have h := shortcut_positive_cycle_approximation_of_traversal cycleProductExamplePrefix 2 1
    (by decide) (by decide) (by decide) (by decide)
  have hm : shortcutTraversalMin cycleProductExamplePrefix 2 = 1 := by decide
  norm_num [hm] at h ⊢
  exact h

private theorem pin_2 : 0 < 2 - Real.logb 2 3 ∧
    2 - Real.logb 2 3 < 1 / (3 * Real.log 2) := by
  have h := shortcut_positive_cycle_approximation_of_traversal cyclePositiveExampleRotation 2 1
    (by decide) (by decide) (by decide) (by decide)
  have hm : shortcutTraversalMin cyclePositiveExampleRotation 2 = 1 := by decide
  norm_num [hm] at h ⊢
  exact h

private theorem pin_3 : 0 < 2 - Real.logb 2 3 ∧
    2 - Real.logb 2 3 < 1 / (3 * Real.log 2) := by
  have h := shortcut_positive_cycle_approximation_of_traversal cyclePositiveExampleRepeated 4 2
    (by decide) (by decide) (by decide) (by decide)
  have hm : shortcutTraversalMin cyclePositiveExampleRepeated 4 = 1 := by decide
  norm_num [hm] at h ⊢
  exact h

-- The simple window has an actual equality case on the base traversal.
private theorem pin_4 : (1 : ℤ) ^ 2 = shortcutTraversalMin cycleProductExamplePrefix 2 := by decide

-- A non-vacuous application of the exact real window, including its weak inequality.
private theorem pin_5 : ∃ j : ℕ, (2 : ℚ) / 1 = (Real.logb 2 3).convergent j := by
  apply shortcut_positive_cycle_convergent_of_traversal cycleProductExamplePrefix 2 1
    (by decide) (by decide) (by decide) (by decide)
  have hm : shortcutTraversalMin cycleProductExamplePrefix 2 = 1 := by decide
  norm_num [hm]
  exact two_lt_three_mul_log_two.le

/-- The simpler sufficient condition supplies the base ratio as a convergent.
This author fixture also supports the repeated-ratio equality check below. -/
theorem cycleCompletion_base_convergent :
    ∃ j : ℕ, (2 : ℚ) = (Real.logb 2 3).convergent j := by
  simpa using shortcut_positive_cycle_convergent_of_square_le_min cycleProductExamplePrefix 2 1
    (by decide) (by decide) (by decide) (by decide) (by decide)

private theorem pin_6 : ∃ j : ℕ, (2 : ℚ) / 1 = (Real.logb 2 3).convergent j :=
  shortcut_positive_cycle_convergent_of_square_le_min cyclePositiveExampleRotation 2 1
    (by decide) (by decide) (by decide) (by decide) (by decide)

-- Repetition preserves n/k but can lower its reduced denominator below k.
private theorem pin_7 : ((4 : ℚ) / 2).den = 1 ∧ ((4 : ℚ) / 2).den ≠ 2 := by norm_num

private theorem pin_8 : ((6 : ℚ) / 4).den = 2 ∧ ((6 : ℚ) / 4).den < 4 := by decide +kernel

-- The generic reduction bridge is exercised with a genuinely unreduced ratio
-- and nonzero error. This is a rational-approximation fixture, not a T-cycle.
private theorem pin_9 : ∃ j : ℕ, (6 : ℚ) / 4 = ((301 : ℝ) / 200).convergent j := by
  apply shortcut_ratio_eq_convergent_of_abs_lt ((301 : ℝ) / 200) 6 4 (by decide)
  norm_num

-- The repeated positive traversal fails both window hypotheses. Its quotient
-- nevertheless equals the base fixture's convergent; no false window is assumed.
private theorem pin_10 : ¬ ((2 : ℤ) ^ 2 ≤ shortcutTraversalMin cyclePositiveExampleRepeated 4) := by decide

private theorem pin_11 : ¬ (2 * (2 : ℝ) ^ 2 ≤
    3 * (shortcutTraversalMin cyclePositiveExampleRepeated 4 : ℝ) * Real.log 2) := by
  have hm : shortcutTraversalMin cyclePositiveExampleRepeated 4 = 1 := by decide
  rw [hm]
  norm_num
  have hlog := Real.log_two_lt_d9
  norm_num at hlog
  linarith

private theorem pin_12 : ∃ j : ℕ, (4 : ℚ) / 2 = (Real.logb 2 3).convergent j := by
  norm_num
  exact cycleCompletion_base_convergent

-- Mathlib's real-valued continued-fraction convergents agree with the rational
-- ones used in the primary theorem; the equality is transported, not assumed.
private theorem pin_13 : ∃ j : ℕ, (GenContFract.of (Real.logb 2 3)).convs j = (2 : ℝ) := by
  obtain ⟨j, hj⟩ := cycleCompletion_base_convergent
  refine ⟨j, ?_⟩
  rw [Real.convs_eq_convergent, ← hj]
  norm_num

/-- A negative rotation `-7 → -10 → -5 → -7` with a zero tail. -/
def cycleNegativeExampleRotation (j : ℕ) : ℤ :=
  if j = 0 then -7 else if j = 1 then -10 else if j = 2 then -5 else if j = 3 then -7 else 0

private theorem pin_14 : IsNonzeroTCycleTraversal cycleNegativeExampleRotation 3 ∧
    (∀ j ≤ 3, cycleNegativeExampleRotation j ≤ -1) ∧
    shortcutTraversalOddPositions cycleNegativeExampleRotation 3 = {0, 2} ∧
    shortcutTraversalOddCount cycleNegativeExampleRotation 3 = 2 ∧
    shortcutTraversalMin cycleNegativeExampleRotation 3 = -10 ∧
    shortcutTraversalMin cycleNegativeExampleRotation 3 ≠ cycleNegativeExampleRotation 0 ∧
    cycleNegativeExampleRotation 4 = 0 := by decide

-- The lower factor endpoint is attained at the negative fixed point.
private theorem pin_15 : (1 : ℚ) + 1 / (3 * (-1 : ℚ)) = 2 / 3 := by norm_num

-- All three genuine negative cycles and the repeated traversal apply to (v)
-- without supplying a positive count as an extra input.
private theorem pin_16 : (2 : ℕ) ^ 1 < 3 ^ 1 :=
  (shortcut_negative_cycle_of_traversal (fun j => collatzTZ^[j] (-1)) 1 1
    (by decide) (by decide) (by decide)).2.2

private theorem pin_17 : (2 : ℕ) ^ 3 < 3 ^ 2 :=
  (shortcut_negative_cycle_of_traversal (fun j => collatzTZ^[j] (-5)) 3 2
    (by decide) (by decide) (by decide)).2.2

private theorem pin_18 : (2 : ℕ) ^ 11 < 3 ^ 7 :=
  (shortcut_negative_cycle_of_traversal (fun j => collatzTZ^[j] (-17)) 11 7
    (by decide) (by decide) (by decide)).2.2

private theorem pin_19 : (2 : ℕ) ^ 6 < 3 ^ 4 :=
  (shortcut_negative_cycle_of_traversal (fun j => collatzTZ^[j] (-5)) 6 4
    (by decide) (by decide) (by decide)).2.2

private theorem pin_20 : 0 < (2 : ℕ) ∧
    (∀ j ∈ shortcutTraversalOddPositions cycleNegativeExampleRotation 3,
      (0 : ℝ) < 1 + 1 / (3 * (cycleNegativeExampleRotation j : ℝ)) ∧
        1 + 1 / (3 * (cycleNegativeExampleRotation j : ℝ)) < 1) ∧
    (2 : ℕ) ^ 3 < 3 ^ 2 :=
  shortcut_negative_cycle_of_traversal cycleNegativeExampleRotation 3 2
    (by decide) (by decide) (by decide)

private theorem pin_21 : ¬ (∀ j ≤ 3, 0 < cycleNegativeExampleRotation j) ∧
    ¬ (∀ j ≤ 2, cycleProductExamplePrefix j ≤ -1) := by decide

-- Closing positions and the unconstrained tail cannot alter the actual count.
private theorem pin_22 : shortcutTraversalOddCount cycleNegativeExampleRotation 3 ≠ 0 ∧
    shortcutTraversalOddCount cycleNegativeExampleRotation 3 ≠ 3 := by decide

-- The statement that positive consequences do not transfer is not a negation
-- of convergence on every negative cycle: the negative fixed point's ratio 1
-- is the zeroth convergent of log₂ 3.
private theorem pin_23 : IsNonzeroTCycleTraversal (fun j => collatzTZ^[j] (-1)) 1 ∧
    shortcutTraversalOddCount (fun j => collatzTZ^[j] (-1)) 1 = 1 ∧
    (1 : ℚ) / 1 = (Real.logb 2 3).convergent 0 := by
  refine ⟨by decide, by decide, ?_⟩
  have hlog2 : 0 < Real.log 2 := Real.log_pos (by norm_num)
  have h23 : Real.log 2 < Real.log 3 := Real.log_lt_log (by norm_num) (by norm_num)
  have h34 : Real.log 3 < 2 * Real.log 2 := by
    calc
      Real.log 3 < Real.log ((2 : ℝ) ^ 2) := Real.log_lt_log (by norm_num) (by norm_num)
      _ = 2 * Real.log 2 := by rw [Real.log_pow]; norm_num
  have hlo : (1 : ℝ) ≤ Real.logb 2 3 := by
    change 1 ≤ Real.log 3 / Real.log 2
    apply (le_div_iff₀ hlog2).2
    simpa using h23.le
  have hhi : Real.logb 2 3 < (1 : ℝ) + 1 := by
    change Real.log 3 / Real.log 2 < 1 + 1
    apply (div_lt_iff₀ hlog2).2
    norm_num
    exact h34
  have hfloor : ⌊Real.logb 2 3⌋ = (1 : ℤ) := by
    apply Int.floor_eq_iff.mpr
    constructor
    · norm_num
      exact hlo
    · norm_num at hhi ⊢
      exact hhi
  simp [Real.convergent_zero, hfloor]

-- This application transcribes the source hypotheses and every clause.
-- In particular positivity and k > 0 are local to (ii)–(iv), while (v)
-- derives its positive count from the actual negative traversal.
private theorem pin_24 (X : ℕ → ℤ) (n k : ℕ) (hn : 0 < n)
    (hnz : ∀ j ≤ n, X j ≠ 0)
    (hstep : ∀ j < n, X (j + 1) = collatzTZ (X j)) (hclose : X n = X 0)
    (hcount : ((Finset.range n).filter fun j => X j % 2 = 1).card = k) :
    ((2 : ℚ) ^ n / 3 ^ k =
      ∏ j ∈ (Finset.range n).filter (fun j => X j % 2 = 1),
        (1 + 1 / (3 * (X j : ℚ)))) ∧
    ((∀ j ≤ n, 0 < X j) → 0 < k →
      (∀ j < n, Odd (X j) → (1 : ℝ) < 1 + 1 / (3 * (X j : ℝ))) ∧
      (3 : ℕ) ^ k < 2 ^ n ∧
      (0 < (n : ℝ) * Real.log 2 - (k : ℝ) * Real.log 3 ∧
        (n : ℝ) * Real.log 2 - (k : ℝ) * Real.log 3 ≤
          (k : ℝ) * Real.log (1 + 1 / (3 * (shortcutTraversalMin X n : ℝ))) ∧
        (k : ℝ) * Real.log (1 + 1 / (3 * (shortcutTraversalMin X n : ℝ))) <
          (k : ℝ) / (3 * (shortcutTraversalMin X n : ℝ))) ∧
      (0 < (n : ℝ) / k - Real.logb 2 3 ∧
        (n : ℝ) / k - Real.logb 2 3 <
          1 / (3 * (shortcutTraversalMin X n : ℝ) * Real.log 2)) ∧
      (2 * (k : ℝ) ^ 2 ≤ 3 * (shortcutTraversalMin X n : ℝ) * Real.log 2 →
        ∃ j : ℕ, (n : ℚ) / k = (Real.logb 2 3).convergent j) ∧
      ((k : ℤ) ^ 2 ≤ shortcutTraversalMin X n →
        ∃ j : ℕ, (n : ℚ) / k = (Real.logb 2 3).convergent j)) ∧
    ((∀ j ≤ n, X j ≤ -1) →
      0 < k ∧
      (∀ j < n, Odd (X j) →
        (0 : ℝ) < 1 + 1 / (3 * (X j : ℝ)) ∧ 1 + 1 / (3 * (X j : ℝ)) < 1) ∧
      (2 : ℕ) ^ n < 3 ^ k) := by
  have h : IsNonzeroTCycleTraversal X n := ⟨hn, hnz, hstep, hclose⟩
  have hk : shortcutTraversalOddCount X n = k := hcount
  refine ⟨shortcut_cycle_product_of_traversal X n k h hk, ?_, ?_⟩
  · intro hpos hkpos
    obtain ⟨hfactor, hpow⟩ := shortcut_positive_cycle_of_traversal X n k h hk hkpos hpos
    refine ⟨?_, hpow,
      shortcut_positive_cycle_log_bounds_of_traversal X n k h hk hkpos hpos,
      shortcut_positive_cycle_approximation_of_traversal X n k h hk hkpos hpos,
      shortcut_positive_cycle_convergent_of_traversal X n k h hk hkpos hpos,
      shortcut_positive_cycle_convergent_of_square_le_min X n k h hk hkpos hpos⟩
    intro j hj hodd
    exact hfactor j ((mem_shortcutTraversalOddPositions X n j).2 ⟨hj, hodd⟩)
  · intro hneg
    obtain ⟨hkpos, hfactor, hpow⟩ := shortcut_negative_cycle_of_traversal X n k h hk hneg
    refine ⟨hkpos, ?_, hpow⟩
    intro j hj hodd
    exact hfactor j ((mem_shortcutTraversalOddPositions X n j).2 ⟨hj, hodd⟩)

end Collatz
