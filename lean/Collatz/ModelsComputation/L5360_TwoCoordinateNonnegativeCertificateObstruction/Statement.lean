/-
Collatz/ModelsComputation/L5360_TwoCoordinateNonnegativeCertificateObstruction/Statement.lean -- the
statement of claim L5360 (two-coordinate nonnegative certificate obstruction).

Wiki claim: wiki/theory/models_computation/non_well_founded_loop_exclusion/L5360_two_coordinate_nonnegative_certificate_obstruction.
Statement field: For d in {1,2}, there are no five nonnegative real d by d matrices
F,T,A,B,C, positive column a, and nonnegative nonzero row r satisfying
AF>=FA, BF>=TA, CF>=FB, AT>=TB, BT>=FC, CT>=TC,
Aa>=Ta, Ba>=F^2a, Ca>=TFa, e=rF-r>=0, o=rT-rC>=0, and e+o nonzero,
where all comparisons are entrywise and every row of F,T has positive sum.
No coefficient bound, invertibility assumption, uniform strict margin,
or common triangular form is imposed.

Rendering notes:

* "d in {1,2}" is `d = 1 ∨ d = 2`. Matrices are
  `Matrix (Fin d) (Fin d) ℝ`; "nonnegative" is `IsNonneg` (every entry
  `≥ 0`) and "every row of F,T has positive sum" is `HasPosRowSums`
  (`0 < ∑ j, M i j` for every row `i`) for `F` and `T`.
* The column `a` and the row `r` are both vectors `Fin d → ℝ`: `a`
  acts on the right (`M *ᵥ a`) and `r` on the left (`r ᵥ* M`).
  "Positive column" is `0 < a i` for every `i`; "nonnegative nonzero
  row" is `0 ≤ r i` for every `i` together with `r ≠ 0`.
* Each matrix comparison `XY >= UV` is entrywise:
  `(U * V) i j ≤ (X * Y) i j` for all `i j`. The three column
  comparisons are entrywise on vectors, with `F^2a` read as
  `(F ^ 2) *ᵥ a` and `TFa` as `(T * F) *ᵥ a`.
* `e = rF - r` is `r ᵥ* F - r` and `o = rT - rC` is
  `r ᵥ* T - r ᵥ* C`; `e >= 0` and `o >= 0` are entrywise and
  "e+o nonzero" is `e + o ≠ 0`.
* The last sentence ("No coefficient bound, invertibility assumption,
  uniform strict margin, or common triangular form is imposed") is
  rendered by imposing none: no entry is bounded, no matrix is assumed
  invertible, the strict margin is only `e + o ≠ 0`, and the matrices
  are arbitrary nonnegative matrices.
* The claim is `statement`: for `d = 1` and `d = 2` there are no
  matrices `F, T, A, B, C` and vectors `a, r` with the nonnegativity,
  positive-row-sum and certificate conditions together.
-/
import Mathlib.Data.Matrix.Mul
import Mathlib.Basic.Real.Basic

namespace Collatz.L5360

open Matrix

/-- Every entry of the matrix is nonnegative. -/
def IsNonneg {d : ℕ} (M : Matrix (Fin d) (Fin d) ℝ) : Prop :=
  ∀ i j, 0 ≤ M i j

/-- Every row of the matrix has positive sum. -/
def HasPosRowSums {d : ℕ} (M : Matrix (Fin d) (Fin d) ℝ) : Prop :=
  ∀ i, 0 < ∑ j, M i j

/-- A positive-state loop certificate: a positive column `a` and a
nonnegative nonzero row `r` with the six carry comparisons, the three
leading-unit comparisons, `e = rF - r ≥ 0`, `o = rT - rC ≥ 0` and
`e + o ≠ 0`, all entrywise. -/
def IsCertificate {d : ℕ} (F T A B C : Matrix (Fin d) (Fin d) ℝ)
    (a r : Fin d → ℝ) : Prop :=
  (∀ i, 0 < a i) ∧ (∀ i, 0 ≤ r i) ∧ r ≠ 0 ∧
  (∀ i j, (F * A) i j ≤ (A * F) i j) ∧
  (∀ i j, (T * A) i j ≤ (B * F) i j) ∧
  (∀ i j, (F * B) i j ≤ (C * F) i j) ∧
  (∀ i j, (T * B) i j ≤ (A * T) i j) ∧
  (∀ i j, (F * C) i j ≤ (B * T) i j) ∧
  (∀ i j, (T * C) i j ≤ (C * T) i j) ∧
  (∀ i, (T *ᵥ a) i ≤ (A *ᵥ a) i) ∧
  (∀ i, ((F ^ 2) *ᵥ a) i ≤ (B *ᵥ a) i) ∧
  (∀ i, ((T * F) *ᵥ a) i ≤ (C *ᵥ a) i) ∧
  (∀ i, 0 ≤ (r ᵥ* F - r) i) ∧
  (∀ i, 0 ≤ (r ᵥ* T - r ᵥ* C) i) ∧
  (r ᵥ* F - r) + (r ᵥ* T - r ᵥ* C) ≠ 0

/-- The full claim: in dimensions one and two, no nonnegative real
matrices `F, T, A, B, C` with `F, T` of positive row sums carry a
certificate with a positive column `a` and a nonnegative nonzero row
`r`. -/
def statement : Prop :=
  ∀ d : ℕ, d = 1 ∨ d = 2 → ∀ F T A B C : Matrix (Fin d) (Fin d) ℝ,
    IsNonneg F → IsNonneg T → IsNonneg A → IsNonneg B → IsNonneg C →
    HasPosRowSums F → HasPosRowSums T →
    ¬ ∃ a r : Fin d → ℝ, IsCertificate F T A B C a r

end Collatz.L5360
