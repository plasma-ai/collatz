/-
The filed L619 normalized-orbit telescope.  Its `+1` is the sign-site:
on an odd shortcut step, `2 * (T n + 1) = 3 * (n + 1)`.
-/
import Collatz.G0Cycles.L619_CornerPrefixBudgetExclusion.PrefixState

namespace Collatz.CornerPrefixBudget

/-- Exact shortcut-map division on the even branch. -/
theorem two_mul_collatzT_of_even {n : ℕ} (h : n % 2 = 0) :
    2 * collatzT n = n := by
  rw [collatzT_of_even h]
  omega

/-- Exact shortcut-map division on the odd branch. -/
theorem two_mul_collatzT_of_odd {n : ℕ} (h : n % 2 = 1) :
    2 * collatzT n = 3 * n + 1 := by
  rw [collatzT_of_odd h]
  omega

/-- The plus-lane identity at an even shortcut step, cast to the field in
which the normalized telescope is stated. -/
theorem two_mul_collatzT_add_one_of_even {n : ℕ} (h : n % 2 = 0) :
    (2 : ℚ) * ((collatzT n : ℚ) + 1) = (n : ℚ) + 2 := by
  have hnat : 2 * (collatzT n + 1) = n + 2 := by
    have := two_mul_collatzT_of_even h
    omega
  exact_mod_cast hnat

/-- The load-bearing plus-lane identity at an odd shortcut step.  This is
where the positive `+1` enters L619's transfer. -/
theorem two_mul_collatzT_add_one_of_odd {n : ℕ} (h : n % 2 = 1) :
    (2 : ℚ) * ((collatzT n : ℚ) + 1) = 3 * ((n : ℚ) + 1) := by
  have hnat : 2 * (collatzT n + 1) = 3 * (n + 1) := by
    have := two_mul_collatzT_of_odd h
    omega
  exact_mod_cast hnat

/-- `Y_i = 2^i (x_i+1) / 3^{f_i}` for the shortcut orbit. -/
def normalizedY (x i : ℕ) : ℚ :=
  (2 : ℚ) ^ i * (((collatzT^[i]) x : ℚ) + 1) /
    (3 : ℚ) ^ oddSteps x i

theorem normalizedY_succ_of_odd {x i : ℕ} (h : parityVec x i = 1) :
    normalizedY x (i + 1) = normalizedY x i := by
  have horbit : (collatzT^[i]) x % 2 = 1 := h
  have hplus := two_mul_collatzT_add_one_of_odd horbit
  rw [normalizedY, normalizedY, Function.iterate_succ_apply', oddSteps_succ,
    h, pow_succ, pow_succ]
  rw [mul_assoc, hplus]
  ring

theorem normalizedY_succ_of_even {x i : ℕ} (h : parityVec x i = 0) :
    normalizedY x (i + 1) =
      normalizedY x i + (2 : ℚ) ^ i / (3 : ℚ) ^ oddSteps x i := by
  have horbit : (collatzT^[i]) x % 2 = 0 := h
  have hplus := two_mul_collatzT_add_one_of_even horbit
  rw [normalizedY, normalizedY, Function.iterate_succ_apply', oddSteps_succ,
    h, add_zero, pow_succ]
  rw [mul_assoc, hplus]
  ring

/-- The exact normalized budget telescope. -/
theorem normalizedY_telescope (x k : ℕ) :
    normalizedY x k = (x : ℚ) + 1 + prefixBudget x k := by
  induction k with
  | zero => simp [normalizedY, prefixBudget, oddSteps]
  | succ k ih =>
      rcases parityVec_eq_zero_or_one x k with h | h
      · rw [normalizedY_succ_of_even h, prefixBudget_succ_of_even h, ih]
        ring
      · rw [normalizedY_succ_of_odd h, prefixBudget_succ_of_odd h, ih]

/-- Closing at the corner cell turns the total carry budget into the exact
corner denominator.  No minimality hypothesis is used. -/
theorem closure_budget_identity {x : ℕ}
    (hclose : (collatzT^[cornerA]) x = x)
    (hcount : oddSteps x cornerA = cornerK) :
    prefixBudget x cornerA =
      ((x : ℚ) + 1) * cornerDelta / (3 : ℚ) ^ cornerK := by
  have ht := normalizedY_telescope x cornerA
  rw [normalizedY, hclose, hcount] at ht
  rw [cornerDelta]
  have hthree : (3 : ℚ) ^ cornerK ≠ 0 := pow_ne_zero _ (by norm_num)
  calc
    prefixBudget x cornerA =
        (2 : ℚ) ^ cornerA * ((x : ℚ) + 1) /
          (3 : ℚ) ^ cornerK - ((x : ℚ) + 1) := by
      linarith
    _ = ((x : ℚ) + 1) *
          ((2 : ℚ) ^ cornerA - (3 : ℚ) ^ cornerK) /
          (3 : ℚ) ^ cornerK := by
      field_simp [hthree]

end Collatz.CornerPrefixBudget
