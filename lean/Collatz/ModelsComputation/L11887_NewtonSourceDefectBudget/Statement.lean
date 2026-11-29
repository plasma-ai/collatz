/-
Collatz/ModelsComputation/L11887_NewtonSourceDefectBudget/Statement.lean -- the
statement of claim L11887 (Newton source defect budget).

Wiki claim: wiki/theory/models_computation/L11887_newton_source_defect_budget.
Statement field: A binary native path means 8g_(j+1)=9g_j+e_j with e_j in {0,1}.
For an integer k>=0 and a positive integer binary native window of at
least k+1 digits, put
f_j=g_(j+1)-g_j, W_k(x)=sum_(j=0)^k[8(x-1)]^j,
L_k=[16^(k+1)+(-1)^k-17]/34, and let D_k(e) be the sum of
absolute coefficients of W_k at positions where the digit disagrees
with its negative-coefficient indicator. Then
8^(k+1) Delta^k f_0=g_0-L_k+D_k(e).
In particular Delta^k f_0<0 implies g_0+D_k(e)<=L_k-8^(k+1),
and Delta^k f_0>=-floor(2^k/17). All available differences through
order four are nonnegative; fifth-order nonnegativity is false.

Rendering notes:

* A positive integer binary native window of `n` digits is
  `IsWindow n g e`: integers `g 0, ..., g n` all positive, digits
  `e 0, ..., e (n - 1)` in `{0, 1}`, and `8 g (j+1) = 9 g j + e j` for
  `j < n`. "At least k+1 digits" is `k + 1 ≤ n`; values beyond the window
  are unconstrained and unused.
* `f_j = g_(j+1) - g_j` is `fwd g`, and `Δ^k f_j` is `fwd^[k] (fwd g) j`
  with `fwd h j = h (j+1) - h j`.
* `W_k` is the integer polynomial `∑_{j ≤ k} (8 (X - 1))^j`, its
  coefficients are `Polynomial.coeff`, and `L_k` is the rational number
  `[16^(k+1) + (-1)^k - 17] / 34`; the identity and the budget are
  stated in `ℚ` (the proof shows `L_k` is an integer).
* The negative-coefficient indicator at position `i` is `1` when the
  coefficient of `X^i` in `W_k` is negative and `0` otherwise; `D_k(e)`
  sums `|coeff i|` over `i ≤ k` where `e i` differs from it.
* `floor(2^k/17)` is `Int.floor` of the rational `2^k/17`.
* "All available differences through order four are nonnegative" is read
  for every window, every order `k ≤ 4` and every start index `j` with
  `j + k + 1 ≤ n`, i.e. exactly when `Δ^k f_j` is defined from the
  window. "Fifth-order nonnegativity is false" is the negation of the
  same statement for `k = 5` at start index `0` over windows of at
  least six digits.
-/
import Mathlib.Algebra.Polynomial.Eval.Defs
import Mathlib.Algebra.Polynomial.Coeff
import Mathlib.Algebra.Order.Floor.Defs
import Mathlib.Algebra.BigOperators.Group.Finset.Defs
import Mathlib.Data.Rat.Floor

namespace Collatz.L11887

open Polynomial

/-- The forward difference `Δ h j = h (j+1) - h j`. -/
def fwd (h : ℕ → ℤ) : ℕ → ℤ :=
  fun j => h (j + 1) - h j

/-- A positive integer binary native window of `n` digits: positive
integers `g 0, ..., g n`, digits `e 0, ..., e (n-1)` in `{0, 1}`, and
`8 g_(j+1) = 9 g_j + e_j`. -/
def IsWindow (n : ℕ) (g e : ℕ → ℤ) : Prop :=
  (∀ j, j ≤ n → 0 < g j) ∧
    ∀ j, j < n → (e j = 0 ∨ e j = 1) ∧ 8 * g (j + 1) = 9 * g j + e j

/-- `W_k(x) = ∑_{j=0}^k [8 (x - 1)]^j`. -/
noncomputable def W (k : ℕ) : ℤ[X] :=
  ∑ j ∈ Finset.range (k + 1), (8 * (X - 1)) ^ j

/-- `L_k = [16^(k+1) + (-1)^k - 17] / 34`. -/
def L (k : ℕ) : ℚ :=
  ((16 : ℚ) ^ (k + 1) + (-1) ^ k - 17) / 34

/-- The negative-coefficient indicator of `W_k` at position `i`. -/
noncomputable def negInd (k i : ℕ) : ℤ :=
  if (W k).coeff i < 0 then 1 else 0

/-- `D_k(e)`: the sum of absolute coefficients of `W_k` at the positions
where the digit disagrees with the negative-coefficient indicator. -/
noncomputable def D (k : ℕ) (e : ℕ → ℤ) : ℤ :=
  ∑ i ∈ Finset.range (k + 1),
    if e i ≠ negInd k i then |(W k).coeff i| else 0

/-- The exact identity `8^(k+1) Δ^k f_0 = g_0 - L_k + D_k(e)`, the
budget for negative differences, and the lower bound
`Δ^k f_0 ≥ -floor(2^k/17)`, for every window of at least `k+1` digits. -/
def budget : Prop :=
  ∀ k n : ℕ, k + 1 ≤ n → ∀ g e : ℕ → ℤ, IsWindow n g e →
    ((8 : ℚ) ^ (k + 1) * (fwd^[k] (fwd g) 0 : ℤ) = (g 0 : ℚ) - L k + (D k e : ℤ)) ∧
    (fwd^[k] (fwd g) 0 < 0 →
      ((g 0 : ℚ) + (D k e : ℤ) ≤ L k - (8 : ℚ) ^ (k + 1))) ∧
    (-(⌊(2 : ℚ) ^ k / 17⌋) ≤ fwd^[k] (fwd g) 0)

/-- All available differences through order four are nonnegative. -/
def nonneg_through_four : Prop :=
  ∀ k : ℕ, k ≤ 4 → ∀ n : ℕ, ∀ g e : ℕ → ℤ, IsWindow n g e →
    ∀ j : ℕ, j + k + 1 ≤ n → 0 ≤ fwd^[k] (fwd g) j

/-- Fifth-order nonnegativity is false. -/
def fifth_order_fails : Prop :=
  ¬ ∀ n : ℕ, 6 ≤ n → ∀ g e : ℕ → ℤ, IsWindow n g e →
    0 ≤ fwd^[5] (fwd g) 0

/-- The full claim: the exact source-defect identity with its budget
and floor bound, nonnegativity through order four, and failure at
order five. -/
def statement : Prop :=
  budget ∧ nonneg_through_four ∧ fifth_order_fails

end Collatz.L11887
