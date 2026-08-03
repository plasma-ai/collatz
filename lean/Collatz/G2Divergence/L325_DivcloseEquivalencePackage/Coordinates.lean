/-
Stage-1 kernel vocabulary for the filed L325 divergence-closure package.

All declarations deliberately live in the plain `Collatz` namespace.  This
module introduces no claim surface.
-/
import Collatz.G2Divergence.OrbitDivergence
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Data.Nat.Log

namespace Collatz

open scoped BigOperators

/-! ## Exact odd-point renormalization coordinates -/

/-- Prefix sum of odd-to-odd 2-adic valuations. -/
def divcloseExponent (n p : ℕ) : ℕ :=
  ∑ j ∈ Finset.range p, oddPointValuation n j

/-- The exact homogeneous renormalization factor `R_p = 3^p / 2^E_p`. -/
noncomputable def divcloseR (n p : ℕ) : ℝ :=
  (3 : ℝ) ^ p / (2 : ℝ) ^ divcloseExponent n p

/-- The multiplicative correction product
`P_p = ∏_{j<p} (1 + 1/(3x_j))`. -/
noncomputable def divcloseP (n p : ℕ) : ℝ :=
  ∏ j ∈ Finset.range p, (1 + 1 / (3 * oddPointValue n j))

/-- The renormalized odd point `y_p = x_p/R_p`. -/
noncomputable def divcloseY (n p : ℕ) : ℝ :=
  oddPointValue n p / divcloseR n p

@[simp] theorem divcloseExponent_zero (n : ℕ) :
    divcloseExponent n 0 = 0 := by
  simp [divcloseExponent]

@[simp] theorem divcloseExponent_succ (n p : ℕ) :
    divcloseExponent n (p + 1) =
      divcloseExponent n p + oddPointValuation n p := by
  simp [divcloseExponent, Finset.sum_range_succ]

@[simp] theorem divcloseR_zero (n : ℕ) : divcloseR n 0 = 1 := by
  simp [divcloseR]

@[simp] theorem divcloseP_zero (n : ℕ) : divcloseP n 0 = 1 := by
  simp [divcloseP]

theorem divcloseR_pos (n p : ℕ) : 0 < divcloseR n p := by
  unfold divcloseR
  positivity

theorem divcloseP_pos {n : ℕ} (hn : 1 ≤ n) (p : ℕ) :
    0 < divcloseP n p := by
  unfold divcloseP
  apply Finset.prod_pos
  intro j hj
  have hx := oddPointValue_pos hn j
  positivity

theorem divcloseY_pos {n : ℕ} (hn : 1 ≤ n) (p : ℕ) :
    0 < divcloseY n p := by
  unfold divcloseY
  exact div_pos (oddPointValue_pos hn p) (divcloseR_pos n p)

/-- One exact homogeneous-factor step. -/
theorem divcloseR_succ (n p : ℕ) :
    divcloseR n (p + 1) =
      divcloseR n p * (3 / (2 : ℝ) ^ oddPointValuation n p) := by
  simp only [divcloseR, divcloseExponent_succ, pow_add]
  field_simp

/-- One exact correction-product step. -/
theorem divcloseP_succ (n p : ℕ) :
    divcloseP n (p + 1) =
      divcloseP n p * (1 + 1 / (3 * oddPointValue n p)) := by
  simp [divcloseP, Finset.prod_range_succ]

/-- The finite correction products increase strictly.  Thus the predicate
"finite `P_∞`" used later can be rendered exactly by boundedness of these
partial products. -/
theorem divcloseP_strictMono {n : ℕ} (hn : 1 ≤ n) :
    StrictMono (divcloseP n) := by
  apply strictMono_nat_of_lt_succ
  intro p
  rw [divcloseP_succ]
  have hP := divcloseP_pos hn p
  have hx := oddPointValue_pos hn p
  have hcorr : 0 < 1 / (3 * oddPointValue n p) := by positivity
  nlinarith [mul_pos hP hcorr]

/-- The renormalized orbit obeys precisely the same correction-product
recurrence as `P_p`. -/
theorem divcloseY_succ {n : ℕ} (hn : 1 ≤ n) (p : ℕ) :
    divcloseY n (p + 1) =
      divcloseY n p * (1 + 1 / (3 * oddPointValue n p)) := by
  have hx : oddPointValue n p ≠ 0 := ne_of_gt (oddPointValue_pos hn p)
  have hR : divcloseR n p ≠ 0 := ne_of_gt (divcloseR_pos n p)
  have hpow : (2 : ℝ) ^ oddPointValuation n p ≠ 0 := by positivity
  rw [divcloseY, oddPointValue_step, divcloseR_succ, divcloseY]
  field_simp

/-- Exact finite product identity `y_p = x_0 P_p`. -/
theorem divcloseY_eq_initial_mul_P {n : ℕ} (hn : 1 ≤ n) (p : ℕ) :
    divcloseY n p = oddPointValue n 0 * divcloseP n p := by
  induction p with
  | zero => simp [divcloseY]
  | succ p ih =>
      rw [divcloseY_succ hn p, divcloseP_succ, ih]
      ring

/-- The additive transfer identity.  This is the sign-site formula: the
`+1` in `3x+1` becomes the positive increment `1/(3R_p)`. -/
theorem divcloseY_step_sub {n : ℕ} (hn : 1 ≤ n) (p : ℕ) :
    divcloseY n (p + 1) - divcloseY n p =
      1 / (3 * divcloseR n p) := by
  have hx : oddPointValue n p ≠ 0 := ne_of_gt (oddPointValue_pos hn p)
  have hR : divcloseR n p ≠ 0 := ne_of_gt (divcloseR_pos n p)
  rw [divcloseY_succ hn p, divcloseY]
  field_simp
  ring

/-- The renormalized odd points increase strictly.  Consequently "finite
`y_∞`" is likewise represented by boundedness of the finite coordinates. -/
theorem divcloseY_strictMono {n : ℕ} (hn : 1 ≤ n) :
    StrictMono (divcloseY n) := by
  apply strictMono_nat_of_lt_succ
  intro p
  have hstep := divcloseY_step_sub hn p
  have hpos : 0 < 1 / (3 * divcloseR n p) := by
    have := divcloseR_pos n p
    positivity
  nlinarith

/-- Exact finite reciprocal-renormalization identity
`sum_{j<p} 1/R_j = 3(y_p-x_0)`. -/
theorem divclose_sum_inv_R {n : ℕ} (hn : 1 ≤ n) (p : ℕ) :
    (∑ j ∈ Finset.range p, (divcloseR n j)⁻¹) =
      3 * (divcloseY n p - oddPointValue n 0) := by
  induction p with
  | zero => simp [divcloseY]
  | succ p ih =>
      rw [Finset.sum_range_succ, ih]
      have hstep := divcloseY_step_sub hn p
      have hR : divcloseR n p ≠ 0 := ne_of_gt (divcloseR_pos n p)
      field_simp at hstep ⊢
      nlinarith

end Collatz
