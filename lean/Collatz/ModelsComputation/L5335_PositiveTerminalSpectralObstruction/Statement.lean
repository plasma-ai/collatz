/-
Collatz/ModelsComputation/L5335_PositiveTerminalSpectralObstruction/Statement.lean --
the statement of claim L5335 (positive terminal spectral obstruction).

Wiki claim: wiki/theory/models_computation/weak_proper_interpretations/L5335_positive_terminal_spectral_obstruction.
Statement field: Let F,T be finite nonnegative real square matrices, alpha a nonzero nonnegative row and beta a strictly positive column. Assume every row of T is nonzero. Delete states not reachable from alpha by words in F,T. If W(n)=alpha*A_b(n)*beta satisfies W(n)>=W(C(n)) for every n>=2, then the spectral radius of F+T on the retained states is at most 2. In particular no tuple satisfying the L5327 criterion, including its strict row-growth condition, exists in any finite dimension.

Rendering notes:

* The dimension `d` is a natural number and the matrices are over
  `Fin d`; `W(n) = α A_b(n) β` is `Collatz.L5326.rowSeries α β F T n`
  and `C` is the corpus's `collatzT`. "Nonnegative" is entrywise,
  "nonzero nonnegative row" is `α ≠ 0` with `0 ≤ α i`, "strictly
  positive column" is `0 < β i`, and "every row of `T` is nonzero" is
  `T i ≠ 0` for every state `i` of the original system, before the
  deletion.
* "Reachable from `α` by words in `F, T`" is `Reachable`: a state `i`
  with `(α A_w)_i > 0` for some binary word `w`, the product `A_w`
  running over the letters in reading order with `F` for `false`
  (digit 0) and `T` for `true` (digit 1); the empty word is allowed,
  so the support of `α` is reachable.
* "The spectral radius of `F + T` on the retained states is at most
  2" is: every complex eigenvalue of the submatrix of `F + T` on the
  retained states has modulus at most 2 (`retainedSum`,
  `SpectralRadiusLE`).
* "Weak" is `W (collatzT n) ≤ W n` for every `n ≥ 2`.
* "In particular no tuple satisfying the L5327 criterion ... exists in
  any finite dimension" is the second conjunct: for every dimension
  `d` and every tuple, `Collatz.L5327.Hypotheses` fails; those
  hypotheses contain the strict row-growth condition `λ > 1`,
  `F 1, T 1 ≥ λ 1`.
-/
import Mathlib
import Collatz.Core
import Collatz.ModelsComputation.L5326_ReducedJointCarrySystem.Statement
import Collatz.ModelsComputation.L5327_CarryComparisonCriterion.Statement

namespace Collatz.L5335

open Matrix Collatz.L5326

/-- The product `A_w` of the matrices of a binary word, in reading order,
`F` for the digit 0 and `T` for the digit 1. -/
def wordProd {d : ℕ} (F T : Matrix (Fin d) (Fin d) ℝ) (w : List Bool) : Matrix (Fin d) (Fin d) ℝ :=
  (w.map fun b => if b then T else F).prod

/-- The states reachable from `α` by words in `F, T`: those `i` with
`(α A_w)_i > 0` for some word `w`. -/
def Reachable {d : ℕ} (F T : Matrix (Fin d) (Fin d) ℝ) (α : Fin d → ℝ) (i : Fin d) : Prop :=
  ∃ w : List Bool, 0 < (α ᵥ* wordProd F T w) i

open Classical in
/-- The matrix `F + T` on the retained (reachable) states. -/
noncomputable def retainedSum {d : ℕ} (F T : Matrix (Fin d) (Fin d) ℝ) (α : Fin d → ℝ) :
    Matrix {i : Fin d // Reachable F T α i} {i : Fin d // Reachable F T α i} ℝ :=
  (F + T).submatrix Subtype.val Subtype.val

open Classical in
/-- The spectral radius of `F + T` on the retained states is at most 2:
every complex eigenvalue has modulus at most 2. -/
def SpectralRadiusLE {d : ℕ} (F T : Matrix (Fin d) (Fin d) ℝ) (α : Fin d → ℝ) : Prop :=
  ∀ μ : ℂ, μ ∈ spectrum ℂ ((retainedSum F T α).map (algebraMap ℝ ℂ)) → ‖μ‖ ≤ 2

/-- Claim L5335. -/
def statement : Prop :=
  (∀ (d : ℕ) (F T : Matrix (Fin d) (Fin d) ℝ) (α β : Fin d → ℝ),
      (∀ i j, 0 ≤ F i j) → (∀ i j, 0 ≤ T i j) → (∀ i, 0 ≤ α i) → α ≠ 0 → (∀ i, 0 < β i) →
      (∀ i, T i ≠ 0) →
      (∀ n : ℕ, 2 ≤ n → rowSeries α β F T (collatzT n) ≤ rowSeries α β F T n) →
        SpectralRadiusLE F T α) ∧
    (∀ (d : ℕ) (F T : Matrix (Fin d) (Fin d) ℝ) (B : Fin 3 → Matrix (Fin d) (Fin d) ℝ)
      (α β : Fin d → ℝ) (lam : ℝ), ¬ Collatz.L5327.Hypotheses F T B α β lam)

end Collatz.L5335
