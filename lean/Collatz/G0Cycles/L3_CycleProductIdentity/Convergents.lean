import Collatz.G0Cycles.L3_CycleProductIdentity.Approximation
import Mathlib.NumberTheory.DiophantineApproximation.ContinuedFractions
import Mathlib.Analysis.Complex.ExponentialBounds
import Mathlib.Data.Rat.Lemmas

/-!
# L3 clause (iv): the continued-fraction window

The conclusion is literal equality in the rationals with `Real.convergent`.
The reduced denominator of `n / k` can be smaller than the actual odd count k;
reduction only loosens Legendre's threshold. No coprimality, least-period, or
minimum-start hypothesis is introduced.
-/

namespace Collatz

/-- The reduced denominator of a natural-number ratio divides its displayed
denominator, including when that ratio is not in lowest terms. -/
theorem shortcut_ratio_den_dvd (n k : ℕ) : ((n : ℚ) / k).den ∣ k := by
  have hd := Rat.den_dvd (n : ℤ) (k : ℤ)
  rw [Rat.divInt_eq_div, Int.cast_natCast, Int.cast_natCast] at hd
  exact_mod_cast hd

/-- For a positive displayed denominator, reduction can only lower it. -/
theorem shortcut_ratio_den_le (n k : ℕ) (hkpos : 0 < k) :
    ((n : ℚ) / k).den ≤ k :=
  Nat.le_of_dvd hkpos (shortcut_ratio_den_dvd n k)

/-- Legendre's criterion with a possibly unreduced natural-number ratio.
The conclusion asserts equality of rationals, not equality of denominator
representations. The auxiliary statement applies to any real number. -/
theorem shortcut_ratio_eq_convergent_of_abs_lt (ξ : ℝ) (n k : ℕ) (hkpos : 0 < k)
    (happrox : |ξ - (n : ℝ) / k| < 1 / (2 * (k : ℝ) ^ 2)) :
    ∃ j : ℕ, (n : ℚ) / k = ξ.convergent j := by
  set q : ℚ := (n : ℚ) / k with hq
  have hcast : (q : ℝ) = (n : ℝ) / k := by
    rw [hq]
    push_cast
    rfl
  have hden : q.den ≤ k := shortcut_ratio_den_le n k hkpos
  have hdenpos : (0 : ℝ) < q.den := by exact_mod_cast q.den_pos
  have hdenr : (q.den : ℝ) ≤ k := by exact_mod_cast hden
  have hsq : (2 : ℝ) * (q.den : ℝ) ^ 2 ≤ 2 * (k : ℝ) ^ 2 := by nlinarith
  have hloosen : 1 / (2 * (k : ℝ) ^ 2) ≤ 1 / (2 * (q.den : ℝ) ^ 2) :=
    one_div_le_one_div_of_le (by positivity) hsq
  apply Real.exists_rat_eq_convergent (q := q)
  rw [hcast]
  exact lt_of_lt_of_le happrox hloosen

/-- Clause (iv) with the exact non-strict window from the source. The strict
error in clause (iii) is retained when the window comparison is an equality. -/
theorem shortcut_positive_cycle_convergent_of_traversal (X : ℕ → ℤ) (n k : ℕ)
    (h : IsNonzeroTCycleTraversal X n) (hk : shortcutTraversalOddCount X n = k)
    (hkpos : 0 < k) (hpos : ∀ j ≤ n, 0 < X j)
    (hwin : 2 * (k : ℝ) ^ 2 ≤ 3 * (shortcutTraversalMin X n : ℝ) * Real.log 2) :
    ∃ j : ℕ, (n : ℚ) / k = (Real.logb 2 3).convergent j := by
  obtain ⟨hlo, hhi⟩ :=
    shortcut_positive_cycle_approximation_of_traversal X n k h hk hkpos hpos
  have hkr : (0 : ℝ) < k := by exact_mod_cast hkpos
  apply shortcut_ratio_eq_convergent_of_abs_lt (Real.logb 2 3) n k hkpos
  rw [abs_sub_comm, abs_of_pos hlo]
  exact lt_of_lt_of_le hhi (one_div_le_one_div_of_le (by positivity) hwin)

/-- The numerical constant needed for the simpler sufficient window.
Mathlib's lower bound is a kernel-proved rational enclosure, not a floating
point evaluation of the logarithm. -/
theorem two_lt_three_mul_log_two : (2 : ℝ) < 3 * Real.log 2 := by
  have hlog := Real.log_two_gt_d9
  norm_num at hlog
  linarith

/-- The source's simpler sufficient condition `k² ≤ x_min`. The square and
minimum are compared in the integers, then transported to the real window. -/
theorem shortcut_positive_cycle_convergent_of_square_le_min (X : ℕ → ℤ) (n k : ℕ)
    (h : IsNonzeroTCycleTraversal X n) (hk : shortcutTraversalOddCount X n = k)
    (hkpos : 0 < k) (hpos : ∀ j ≤ n, 0 < X j)
    (hsq : (k : ℤ) ^ 2 ≤ shortcutTraversalMin X n) :
    ∃ j : ℕ, (n : ℚ) / k = (Real.logb 2 3).convergent j := by
  have hmin : (0 : ℝ) < shortcutTraversalMin X n := by
    exact_mod_cast shortcutTraversalMin_pos X n hpos
  have hsqr : (k : ℝ) ^ 2 ≤ (shortcutTraversalMin X n : ℝ) := by
    exact_mod_cast hsq
  have hscaled := mul_lt_mul_of_pos_left two_lt_three_mul_log_two hmin
  apply shortcut_positive_cycle_convergent_of_traversal X n k h hk hkpos hpos
  nlinarith

end Collatz
