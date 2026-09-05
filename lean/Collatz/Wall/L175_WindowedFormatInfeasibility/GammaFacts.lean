/-
Collatz/Wall/L175_WindowedFormatInfeasibility/GammaFacts.lean -- the
L160-side gamma/price facts consumed by claim L175 (claim card
collatz/theory/wall/format/L160_windowed_format_recomputation): the W1
feasible-set upper bound, the conditional `gammaZ` lower bound (under
the explicit `BddAbove` boundedness hypothesis -- discharged by claim
L175, not here), the pin-to-pin price fact, the 0.1707/0.1708 upper-endpoint
digits, and the conditional two-sided (B) form. The `decide +kernel`
sites of this leaf are the four ^640000 digit certificates on 5- and
6-digit bases (the heaviest kernel objects of the cluster).

Shared vocabulary in plain `namespace Collatz` (first consumer: L175).
-/
import Collatz.Wall.L175_WindowedFormatInfeasibility.Certificates

namespace Collatz
/-! ## The W1 feasible-set ceiling -/
private lemma feasSet27_ub_pos :
    ∀ x ∈ feasSet 27 1, x ≤ (100488 : ℝ) / 100000 := by
  rintro x ⟨q, rfl, hq1, hfeas⟩
  by_contra hgt
  rw [not_le] at hgt
  have hq : (100488 / 100000 : ℚ) ≤ q := by
    have h1 : ((100488 / 100000 : ℚ) : ℝ) < (q : ℝ) := by push_cast; linarith
    exact_mod_cast h1.le
  exact w1_ceiling_pos q hq hfeas
private lemma feasSet27_ub_neg :
    ∀ x ∈ feasSet 27 (-1), x ≤ (100488 : ℝ) / 100000 := by
  rintro x ⟨q, rfl, hq1, hfeas⟩
  by_contra hgt
  rw [not_le] at hgt
  have hq : (100488 / 100000 : ℚ) ≤ q := by
    have h1 : ((100488 / 100000 : ℚ) : ℝ) < (q : ℝ) := by push_cast; linarith
    exact_mod_cast h1.le
  exact w1_ceiling_neg q hq hfeas
/-! ## gamma(C1=0): lower bound under the explicit boundedness
hypothesis (the open upper endpoint made formal) -/
private lemma gammaZ_lower (eps : ℤ)
    (hmem : ((50331 / 50000 : ℚ) : ℝ) ∈ feasSet (-37) eps)
    (h : BddAbove (feasSet (-37) eps)) :
    (6092 : ℝ) / 10 ^ 4 ≤ gammaZ eps ∧ (6086 : ℝ) / 10 ^ 4 ≤ gammaZ eps := by
  have hlo : ((50331 / 50000 : ℚ) : ℝ) ≤ sSup (feasSet (-37) eps) :=
    le_csSup h hmem
  have hcast : ((50331 / 50000 : ℚ) : ℝ) = (50331 : ℝ) / 50000 := by
    push_cast; ring
  rw [hcast] at hlo
  have hloPos : (0 : ℝ) < (50331 : ℝ) / 50000 := by norm_num
  have hdigit : (6092 : ℝ) / 640000 ≤ Real.logb 2 ((50331 : ℝ) / 50000) := by
    have hN : (2 : ℕ) ^ 6092 * 50000 ^ 640000 ≤ 50331 ^ 640000 := by
      decide +kernel
    exact_mod_cast logb_ge_of_pow (by norm_num) (by norm_num) (by norm_num) hN
  have hmono : Real.logb 2 ((50331 : ℝ) / 50000) ≤
      Real.logb 2 (sSup (feasSet (-37) eps)) :=
    Real.logb_le_logb_of_le one_lt_two hloPos hlo
  unfold gammaZ
  constructor <;> nlinarith [hdigit, hmono]
/-- `gamma(C1=0) ≥ 0.6092` (pin-to-pin; the weaker `≥ 0.6086`
included as corollary), gauge +1, UNDER the explicit hypothesis that
the `G = -37` feasible set is bounded above -- exactly L160's open
upper endpoint: the point certificate does not transfer upward by
weight monotonicity, so boundedness is not L160 content; claim L175
owns it. -/
theorem gammaZ_lower_pos (h : BddAbove (feasSet (-37) 1)) :
    (6092 : ℝ) / 10 ^ 4 ≤ gammaZ 1 ∧ (6086 : ℝ) / 10 ^ 4 ≤ gammaZ 1 :=
  gammaZ_lower 1 w3_pin_mem_pos h
/-- `gamma(C1=0)` lower bound under the boundedness hypothesis,
gauge -1. -/
theorem gammaZ_lower_neg (h : BddAbove (feasSet (-37) (-1))) :
    (6092 : ℝ) / 10 ^ 4 ≤ gammaZ (-1) ∧ (6086 : ℝ) / 10 ^ 4 ≤ gammaZ (-1) :=
  gammaZ_lower (-1) w3_pin_mem_neg h
/-! ## (B): the additive-budget price -/
/-- The pin-to-pin kernel fact behind `(B) ≥ 0.1597` (the weaker
`≥ 0.1596` as corollary): `64 · log2(100662/100488) ≥ 0.1597`. -/
theorem priceB_pin :
    (1597 : ℝ) / 10 ^ 4 ≤ 64 * Real.logb 2 ((100662 : ℝ) / 100488) ∧
      (1596 : ℝ) / 10 ^ 4 ≤ 64 * Real.logb 2 ((100662 : ℝ) / 100488) := by
  have hN : (2 : ℕ) ^ 1597 * 100488 ^ 640000 ≤ 100662 ^ 640000 := by
    decide +kernel
  have h := logb_ge_of_pow (an := 100662) (ad := 100488) (M := 1597)
    (N := 640000) (by norm_num) (by norm_num) (by norm_num) hN
  constructor <;> nlinarith [h]
/-- The conditional upper-endpoint digits: `0.1707 < 64 ·
log2(100663/100477) < 0.1708` (L160's mirrored bigint digit pair). -/
theorem priceB_upper_digits :
    (1707 : ℝ) / 10 ^ 4 < 64 * Real.logb 2 ((100663 : ℝ) / 100477) ∧
      64 * Real.logb 2 ((100663 : ℝ) / 100477) < (1708 : ℝ) / 10 ^ 4 := by
  constructor
  · have hN : (2 : ℕ) ^ 1707 * 100477 ^ 640000 < 100663 ^ 640000 := by
      decide +kernel
    have h := logb_gt_of_pow (an := 100663) (ad := 100477) (M := 1707)
      (N := 640000) (by norm_num) (by norm_num) (by norm_num) hN
    nlinarith [h]
  · have hN : (100663 : ℕ) ^ 640000 < 2 ^ 1708 * 100477 ^ 640000 := by
      decide +kernel
    have h := logb_lt_of_pow (an := 100663) (ad := 100477) (M := 1708)
      (N := 640000) (by norm_num) (by norm_num) (by norm_num) hN
    nlinarith [h]
private lemma priceB_conditional (eps : ℤ)
    (hmemW : ((100477 / 100000 : ℚ) : ℝ) ∈ feasSet 27 eps)
    (hubW : ∀ x ∈ feasSet 27 eps, x ≤ (100488 : ℝ) / 100000)
    (hmemZ : ((50331 / 50000 : ℚ) : ℝ) ∈ feasSet (-37) eps)
    (hpoint : ∀ q : ℚ, (100663 / 100000 : ℚ) ≤ q → ¬ T3RFeasible (-37) q eps) :
    (1597 : ℝ) / 10 ^ 4 ≤ gammaZ eps - gammaW eps ∧
      gammaZ eps - gammaW eps ≤ 64 * Real.logb 2 ((100663 : ℝ) / 100477) := by
  -- the sup-binding hypothesis bounds the C1=0 feasible set
  have hubZ : ∀ x ∈ feasSet (-37) eps, x ≤ (100663 : ℝ) / 100000 := by
    rintro x ⟨q, rfl, hq1, hfeas⟩
    by_contra hgt
    rw [not_le] at hgt
    have hq : (100663 / 100000 : ℚ) ≤ q := by
      have h1 : ((100663 / 100000 : ℚ) : ℝ) < (q : ℝ) := by push_cast; linarith
      exact_mod_cast h1.le
    exact hpoint q hq hfeas
  have hbddZ : BddAbove (feasSet (-37) eps) := ⟨_, fun x hx => hubZ x hx⟩
  -- gammaZ bounds
  have hZlo : (50331 : ℝ) / 50000 ≤ sSup (feasSet (-37) eps) := by
    have h1 := le_csSup hbddZ hmemZ
    have hcast : ((50331 / 50000 : ℚ) : ℝ) = (50331 : ℝ) / 50000 := by
      push_cast; ring
    rwa [hcast] at h1
  have hZhi : sSup (feasSet (-37) eps) ≤ (100663 : ℝ) / 100000 :=
    csSup_le ⟨_, hmemZ⟩ hubZ
  have hZloPos : (0 : ℝ) < (50331 : ℝ) / 50000 := by norm_num
  have hZsupPos : (0 : ℝ) < sSup (feasSet (-37) eps) :=
    lt_of_lt_of_le hZloPos hZlo
  -- gammaW bounds
  have hWlo : (100477 : ℝ) / 100000 ≤ sSup (feasSet 27 eps) := by
    have h1 := le_csSup ⟨_, fun x hx => hubW x hx⟩ hmemW
    have hcast : ((100477 / 100000 : ℚ) : ℝ) = (100477 : ℝ) / 100000 := by
      push_cast; ring
    rwa [hcast] at h1
  have hWhi : sSup (feasSet 27 eps) ≤ (100488 : ℝ) / 100000 :=
    csSup_le ⟨_, hmemW⟩ hubW
  have hWloPos : (0 : ℝ) < (100477 : ℝ) / 100000 := by norm_num
  have hWsupPos : (0 : ℝ) < sSup (feasSet 27 eps) :=
    lt_of_lt_of_le hWloPos hWlo
  -- logb translations
  have hZ1 : Real.logb 2 ((50331 : ℝ) / 50000) ≤
      Real.logb 2 (sSup (feasSet (-37) eps)) :=
    Real.logb_le_logb_of_le one_lt_two hZloPos hZlo
  have hZ2 : Real.logb 2 (sSup (feasSet (-37) eps)) ≤
      Real.logb 2 ((100663 : ℝ) / 100000) :=
    Real.logb_le_logb_of_le one_lt_two hZsupPos hZhi
  have hW1 : Real.logb 2 ((100477 : ℝ) / 100000) ≤
      Real.logb 2 (sSup (feasSet 27 eps)) :=
    Real.logb_le_logb_of_le one_lt_two hWloPos hWlo
  have hW2 : Real.logb 2 (sSup (feasSet 27 eps)) ≤
      Real.logb 2 ((100488 : ℝ) / 100000) :=
    Real.logb_le_logb_of_le one_lt_two hWsupPos hWhi
  -- pin-to-pin differences via logb_div
  have hdiv1 : Real.logb 2 ((50331 : ℝ) / 50000) -
      Real.logb 2 ((100488 : ℝ) / 100000) =
      Real.logb 2 ((100662 : ℝ) / 100488) := by
    rw [← Real.logb_div (by norm_num) (by norm_num)]
    norm_num
  have hdiv2 : Real.logb 2 ((100663 : ℝ) / 100000) -
      Real.logb 2 ((100477 : ℝ) / 100000) =
      Real.logb 2 ((100663 : ℝ) / 100477) := by
    rw [← Real.logb_div (by norm_num) (by norm_num)]
    norm_num
  have hpin := priceB_pin.1
  unfold gammaZ gammaW
  constructor
  · nlinarith [hZ1, hW2, hdiv1, hpin]
  · nlinarith [hZ2, hW1, hdiv2]
/-- (B) two-sided CONDITIONAL (L160's "given L175" form), gauge +1:
under the explicit sup-binding hypothesis (point infeasibility
transfers upward -- NOT certified here; claim L175 discharges it),
`0.1597 ≤ gamma(C1=0) - gamma_w ≤ 64·log2(100663/100477) < 0.1708`.
The lower endpoint together with `priceB_pin` is the PROVED one-sided
form: both its legs (`gammaZ ≥` pin under BddAbove, which the
hypothesis implies, and `gammaW ≤` ceiling, unconditional) are
valid-leg endpoints. -/
theorem priceB_conditional_pos
    (hpoint : ∀ q : ℚ, (100663 / 100000 : ℚ) ≤ q → ¬ T3RFeasible (-37) q 1) :
    (1597 : ℝ) / 10 ^ 4 ≤ gammaZ 1 - gammaW 1 ∧
      gammaZ 1 - gammaW 1 ≤ 64 * Real.logb 2 ((100663 : ℝ) / 100477) :=
  priceB_conditional 1 w1_pin_mem_pos feasSet27_ub_pos w3_pin_mem_pos hpoint
/-- The conditional two-sided (B) form, gauge -1. -/
theorem priceB_conditional_neg
    (hpoint : ∀ q : ℚ, (100663 / 100000 : ℚ) ≤ q →
      ¬ T3RFeasible (-37) q (-1)) :
    (1597 : ℝ) / 10 ^ 4 ≤ gammaZ (-1) - gammaW (-1) ∧
      gammaZ (-1) - gammaW (-1) ≤ 64 * Real.logb 2 ((100663 : ℝ) / 100477) :=
  priceB_conditional (-1) w1_pin_mem_neg feasSet27_ub_neg w3_pin_mem_neg hpoint

end Collatz
