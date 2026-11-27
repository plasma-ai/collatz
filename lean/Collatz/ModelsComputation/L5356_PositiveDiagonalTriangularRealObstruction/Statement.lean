/-
Collatz/ModelsComputation/L5356_PositiveDiagonalTriangularRealObstruction/Statement.lean -- the
statement of claim L5356 (positive diagonal triangular real obstruction).

Wiki claim: wiki/theory/models_computation/non_well_founded_loop_exclusion/L5356_positive_diagonal_triangular_real_obstruction.
Statement field: Let M_0 and M_1 be finite nonnegative upper triangular real matrices
with the same diagonal (1,alpha_1,...,alpha_(d-1)), all alpha_j>0.
Start at a=(a_0,...,a_(d-1)) with a_0>=0 and a_j>0 for j>0,
read the binary digits below the leading 1 by left multiplication,
and let g(n) be the first coordinate. Suppose g(n)>=g(T(n)) for
every n>=2, where T(n)=n/2 for even n and (3n+1)/2 for odd n.
Then g is constant and both first rows have zero entries beyond
their first diagonal entry. Consequently no such finite-dimensional
representation supplies a strict dynamic rule, even with arbitrarily
shrinking margins and coupled transient coordinates.

Rendering notes:

* The card's dimension `d ≥ 1` is written `d + 1`: the matrices are
  `Matrix (Fin (d + 1)) (Fin (d + 1)) ℝ` for `d : ℕ`, so coordinate
  `0` (the first coordinate) always exists and the transient
  coordinates are the `j ≠ 0`.
* "Nonnegative" is `0 ≤ M i j` for all entries; "upper triangular" is
  `M i j = 0` whenever `j < i`. "The same diagonal (1, alpha_1, ...,
  alpha_(d-1)), all alpha_j > 0" is `M₀ i i = M₁ i i` for every `i`,
  `M₀ 0 0 = 1`, and `0 < M₀ j j` for every `j ≠ 0` (`IsFamily`).
* The start vector `a` has `0 ≤ a 0` and `0 < a j` for `j ≠ 0`.
* "Read the binary digits below the leading 1 by left multiplication"
  is `state`: `state 1 = a`, and for `k ≥ 1` and a digit `b`,
  `state (2k + b) = M_b *ᵥ state k`, so a numeral `1 b_1 ... b_l` has
  state `M_(b_l) ⋯ M_(b_1) a`, the most significant digit being read
  first. `state 0 = a` is a junk value that no part of the statement
  uses. `g n = state n 0` is the first coordinate (`potential`).
* `T` is `collatzT` from `Collatz.Core`. "g(n) >= g(T(n)) for every
  n >= 2" is `∀ n, 2 ≤ n → g (collatzT n) ≤ g n`.
* "g is constant" is `g n = g 1` for every `n ≥ 1` (`g` is defined on
  the positive integers); "both first rows have zero entries beyond
  their first diagonal entry" is `M₀ 0 j = 0 ∧ M₁ 0 j = 0` for every
  `j ≠ 0`.
* The consequence ("no such finite-dimensional representation supplies
  a strict dynamic rule, even with arbitrarily shrinking margins and
  coupled transient coordinates") is read as: for every such family
  (arbitrary nonnegative upper triangular coupling of the transient
  coordinates), the strict rule `g (collatzT n) < g n` for every
  `n ≥ 2` fails. A strict rule with shrinking margins is one with no
  uniform margin, so the pointwise strict inequality is the weakest
  form, and its failure covers every margin.
-/
import Mathlib.Data.Matrix.Mul
import Mathlib.Basic.Real.Basic
import Collatz.Core

namespace Collatz.L5356

open Matrix

/-- The family hypotheses on `(M₀, M₁, a)`: nonnegative upper
triangular matrices with a common diagonal `(1, α_1, ..., α_d)`, all
`α_j > 0`, and a start vector with `a_0 ≥ 0` and `a_j > 0` for
`j ≠ 0`. -/
def IsFamily {d : ℕ} (M₀ M₁ : Matrix (Fin (d + 1)) (Fin (d + 1)) ℝ)
    (a : Fin (d + 1) → ℝ) : Prop :=
  (∀ i j, 0 ≤ M₀ i j) ∧ (∀ i j, 0 ≤ M₁ i j) ∧
  (∀ i j, j < i → M₀ i j = 0) ∧ (∀ i j, j < i → M₁ i j = 0) ∧
  (∀ i, M₀ i i = M₁ i i) ∧ M₀ 0 0 = 1 ∧ (∀ j, j ≠ 0 → 0 < M₀ j j) ∧
  0 ≤ a 0 ∧ (∀ j, j ≠ 0 → 0 < a j)

/-- The state after reading the binary digits of `n` below its leading
1, most significant first, by left multiplication: `state 1 = a` and
`state (2k + b) = M_b *ᵥ state k` for `k ≥ 1` (digit `b = 1` reads
`M₁`, digit `b = 0` reads `M₀`). `state 0 = a` is a junk value. -/
def state {d : ℕ} (M₀ M₁ : Matrix (Fin (d + 1)) (Fin (d + 1)) ℝ)
    (a : Fin (d + 1) → ℝ) : ℕ → Fin (d + 1) → ℝ
  | 0 => a
  | 1 => a
  | n + 2 =>
    (if (n + 2) % 2 = 1 then M₁ else M₀) *ᵥ state M₀ M₁ a ((n + 2) / 2)
decreasing_by omega

/-- The potential `g(n)`: the first coordinate of the state of `n`. -/
def potential {d : ℕ} (M₀ M₁ : Matrix (Fin (d + 1)) (Fin (d + 1)) ℝ)
    (a : Fin (d + 1) → ℝ) (n : ℕ) : ℝ :=
  state M₀ M₁ a n 0

/-- The main assertion: weak descent `g(T n) ≤ g(n)` for every `n ≥ 2`
forces `g` to be constant on the positive integers and both first rows
to vanish beyond their diagonal entry. -/
def weakDescentRigid : Prop :=
  ∀ (d : ℕ) (M₀ M₁ : Matrix (Fin (d + 1)) (Fin (d + 1)) ℝ)
    (a : Fin (d + 1) → ℝ), IsFamily M₀ M₁ a →
    (∀ n, 2 ≤ n → potential M₀ M₁ a (collatzT n) ≤ potential M₀ M₁ a n) →
    (∀ n, 1 ≤ n → potential M₀ M₁ a n = potential M₀ M₁ a 1) ∧
    (∀ j, j ≠ 0 → M₀ 0 j = 0 ∧ M₁ 0 j = 0)

/-- The consequence: no such family supplies a strict dynamic rule
`g(T n) < g(n)` for every `n ≥ 2`, whatever the (shrinking) margins
and the coupling of the transient coordinates. -/
def noStrictRule : Prop :=
  ∀ (d : ℕ) (M₀ M₁ : Matrix (Fin (d + 1)) (Fin (d + 1)) ℝ)
    (a : Fin (d + 1) → ℝ), IsFamily M₀ M₁ a →
    ¬ ∀ n, 2 ≤ n → potential M₀ M₁ a (collatzT n) < potential M₀ M₁ a n

/-- The full claim: weak-descent rigidity and its strict-rule
consequence. -/
def statement : Prop :=
  weakDescentRigid ∧ noStrictRule

end Collatz.L5356
