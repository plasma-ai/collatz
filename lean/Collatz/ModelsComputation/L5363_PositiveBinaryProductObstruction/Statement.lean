/-
Collatz/ModelsComputation/L5363_PositiveBinaryProductObstruction/Statement.lean -- the
statement of claim L5363 (positive binary product obstruction).

Wiki claim: wiki/theory/models_computation/non_well_founded_loop_exclusion/L5363_positive_binary_product_obstruction.
Statement field: Let F,T,A,B,C be nonnegative real d by d matrices, d>=1, with F,T
having positive row sums. Suppose some nonempty product Z of F,T
is entrywise positive. There are no positive column a and nonnegative
nonzero row r satisfying AF>=FA, BF>=TA, CF>=FB, AT>=TB, BT>=FC,
CT>=TC, Aa>=Ta, Ba>=F^2a, Ca>=TFa, e=rF-r>=0, o=rT-rC>=0,
with e+o nonzero. All inequalities are entrywise. No invertibility,
exact-carry, coefficient bound, or uniform strict-margin assumption
is imposed; either one-strict-dynamic-parity variant is excluded.

Rendering notes:

* Matrices are `Matrix (Fin d) (Fin d) ℝ` with `1 ≤ d`; "nonnegative"
  is `IsNonneg` (every entry `≥ 0`) and "positive row sums" is
  `HasPosRowSums` (`0 < ∑ j, M i j` for every row `i`).
* "Some nonempty product Z of F,T" is a nonempty word `w : List Bool`
  read through `binMat F T` (`false ↦ F`, `true ↦ T`) and multiplied
  in list order, `(w.map (binMat F T)).prod`; every finite product of
  F and T in any order is of this form. "Entrywise positive" is
  `0 < Z i j` for all `i j`.
* The column `a` and the row `r` are both vectors `Fin d → ℝ`: `a`
  acts on the right (`M *ᵥ a`) and `r` on the left (`r ᵥ* M`).
  "Positive column" is `0 < a i` for every `i`; "nonnegative nonzero
  row" is `0 ≤ r i` for every `i` together with `r ≠ 0`.
* Each matrix inequality `XY >= UV` is entrywise:
  `(U * V) i j ≤ (X * Y) i j` for all `i j`. The three column
  inequalities are entrywise on vectors, with `F^2a` read as
  `(F ^ 2) *ᵥ a` and `TFa` as `(T * F) *ᵥ a`.
* `e = rF - r` is `r ᵥ* F - r` and `o = rT - rC` is
  `r ᵥ* T - r ᵥ* C`; `e >= 0` and `o >= 0` are entrywise and
  "e+o nonzero" is `e + o ≠ 0`. Requiring only `e + o ≠ 0` covers
  both one-strict-parity variants (`e ≠ 0` or `o ≠ 0`), as the last
  sentence of the statement field says.
* The sentence "No invertibility, exact-carry, coefficient bound, or
  uniform strict-margin assumption is imposed" is rendered by
  imposing none: the carry inequalities are inequalities, no matrix is
  assumed invertible, no entry is bounded, and the strict margin is
  only `e + o ≠ 0`.
* The claim is `statement`: for every such `d, F, T, A, B, C` there
  are no `a, r` satisfying `IsCertificate`.
-/
import Mathlib.Data.Matrix.Mul
import Mathlib.Basic.Real.Basic

namespace Collatz.L5363

open Matrix

/-- Every entry of the matrix is nonnegative. -/
def IsNonneg {d : ℕ} (M : Matrix (Fin d) (Fin d) ℝ) : Prop :=
  ∀ i j, 0 ≤ M i j

/-- Every row of the matrix has positive sum. -/
def HasPosRowSums {d : ℕ} (M : Matrix (Fin d) (Fin d) ℝ) : Prop :=
  ∀ i, 0 < ∑ j, M i j

/-- The binary digit matrices: `M_0 = F` (`false`) and `M_1 = T`
(`true`). -/
def binMat {d : ℕ} (F T : Matrix (Fin d) (Fin d) ℝ) (b : Bool) :
    Matrix (Fin d) (Fin d) ℝ :=
  if b then T else F

/-- "Some nonempty product Z of F,T is entrywise positive": a nonempty
word in `F, T` whose product (in list order) has every entry
positive. -/
def HasPositiveProduct {d : ℕ} (F T : Matrix (Fin d) (Fin d) ℝ) : Prop :=
  ∃ w : List Bool, w ≠ [] ∧ ∀ i j, 0 < (w.map (binMat F T)).prod i j

/-- A positive-state loop certificate: a positive column `a` and a
nonnegative nonzero row `r` with the six carry inequalities, the three
leading-unit inequalities, `e = rF - r ≥ 0`, `o = rT - rC ≥ 0` and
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

/-- The full claim: for nonnegative real `d × d` matrices
`F, T, A, B, C` (`d ≥ 1`) with `F, T` of positive row sums and some
nonempty entrywise positive product of `F, T`, no positive column `a`
and nonnegative nonzero row `r` form a certificate. -/
def statement : Prop :=
  ∀ d : ℕ, 1 ≤ d → ∀ F T A B C : Matrix (Fin d) (Fin d) ℝ,
    IsNonneg F → IsNonneg T → IsNonneg A → IsNonneg B → IsNonneg C →
    HasPosRowSums F → HasPosRowSums T → HasPositiveProduct F T →
    ¬ ∃ a r : Fin d → ℝ, IsCertificate F T A B C a r

end Collatz.L5363
