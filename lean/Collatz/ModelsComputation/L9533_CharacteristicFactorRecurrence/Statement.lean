/-
Collatz/ModelsComputation/L9533_CharacteristicFactorRecurrence/Statement.lean
-- the statement of claim L9533 (characteristic factor recurrence).

Wiki claim: wiki/theory/models_computation/L9533_characteristic_factor_recurrence.
Statement field: Let 0<alpha<1 be irrational and let
C_alpha(n)=floor((n+2)alpha)-floor((n+1)alpha).
For k>=1, the phase cell of h_k=C_alpha[0:k] is a longest cell in the
partition {-j alpha mod1:0<=j<=k}. Every lower or upper mechanical word
of slope alpha contains h_k in every window of 2k letters.

Rendering notes:

* `charWord α n` is `C_alpha(n)`; `h_k = C_alpha[0:k]` is the word
  `n ↦ charWord α n` on `n < k`. Irrationality is `Irrational α`, and
  `0 < α < 1` is stated as written; `k ≥ 1` as `1 ≤ k`.
* The lower and upper mechanical words of slope `α` and phase (intercept)
  `ρ : ℝ` are `lowerWord α ρ n = floor((n+1)α+ρ) - floor(nα+ρ)` and
  `upperWord α ρ n = ceil((n+1)α+ρ) - ceil(nα+ρ)`, for `n : ℕ`; they are
  1-periodic in `ρ`, so the phases `ρ : ℝ` are the points of the circle
  `ℝ/ℤ`.
* The phase cell of `h_k` is the set of phases whose first `k` letters
  equal `h_k`, for the lower coding (`lowerPhaseCell`) and for the upper
  coding (`upperPhaseCell`) separately: this is the "either consistent
  half-open convention" of the card. Both are 1-periodic subsets of `ℝ`,
  that is, subsets of the circle.
* The partition `{-j alpha mod 1 : 0 <= j <= k}` is the point set
  `cutPoints α k`, values `Int.fract (-j α) ∈ [0,1)`. Its cells are the
  arcs between circularly consecutive points: `IsCellOf P x y` says `x, y`
  are distinct points of `P` and no point of `P` lies strictly inside the
  arc from `x` forward to `y`; the arc has length `Int.fract (y - x)`
  (for the point `y = 0` the arc ends at `1`). The arc with left end `x`
  and right end `y` is `[x, y)` as a set of phases for the lower coding
  and `(x, y]` for the upper coding, written with `Int.fract (ρ - x)`.
* "The phase cell is a longest cell" is rendered as: for each of the two
  codings its phase cell equals the arc of one cell `(x, y)`, the same
  cell for both codings, and every cell `(x', y')` has length at most
  that of `(x, y)`.
* "Contains h_k in every window of 2k letters" is: for every phase `ρ`
  and every start `m`, the window of letters `m, ..., m + 2k - 1`
  contains an occurrence of `h_k`, that is an `i` with `m ≤ i ≤ m + k`
  (so `i + k - 1 ≤ m + 2k - 1`) and
  `word (i + n) = charWord n` for all `n < k`. This is stated for both
  the lower and the upper mechanical words, for every phase `ρ`.
-/
import Mathlib.NumberTheory.Real.Irrational
import Mathlib.Algebra.Order.Floor.Ring

namespace Collatz.L9533

/-- The characteristic word `C_alpha(n) = floor((n+2) alpha) - floor((n+1) alpha)`. -/
noncomputable def charWord (α : ℝ) (n : ℕ) : ℤ :=
  ⌊((n : ℝ) + 2) * α⌋ - ⌊((n : ℝ) + 1) * α⌋

/-- The lower mechanical word of slope `α` and phase `ρ`. -/
noncomputable def lowerWord (α ρ : ℝ) (n : ℕ) : ℤ :=
  ⌊((n : ℝ) + 1) * α + ρ⌋ - ⌊(n : ℝ) * α + ρ⌋

/-- The upper mechanical word of slope `α` and phase `ρ`. -/
noncomputable def upperWord (α ρ : ℝ) (n : ℕ) : ℤ :=
  ⌈((n : ℝ) + 1) * α + ρ⌉ - ⌈(n : ℝ) * α + ρ⌉

/-- The points `{-j α mod 1 : 0 ≤ j ≤ k}` of the circle, as values in `[0,1)`. -/
def cutPoints (α : ℝ) (k : ℕ) : Set ℝ :=
  {z | ∃ j : ℕ, j ≤ k ∧ z = Int.fract (-(j : ℝ) * α)}

/-- `(x, y)` is a cell of the partition by `P`: distinct points of `P` with
no point of `P` strictly inside the arc from `x` forward to `y`. -/
def IsCellOf (P : Set ℝ) (x y : ℝ) : Prop :=
  x ∈ P ∧ y ∈ P ∧ x ≠ y ∧
    ∀ z ∈ P, ¬ (0 < Int.fract (z - x) ∧ Int.fract (z - x) < Int.fract (y - x))

/-- The phases whose first `k` letters in the lower coding are `h_k`. -/
noncomputable def lowerPhaseCell (α : ℝ) (k : ℕ) : Set ℝ :=
  {ρ | ∀ n : ℕ, n < k → lowerWord α ρ n = charWord α n}

/-- The phases whose first `k` letters in the upper coding are `h_k`. -/
noncomputable def upperPhaseCell (α : ℝ) (k : ℕ) : Set ℝ :=
  {ρ | ∀ n : ℕ, n < k → upperWord α ρ n = charWord α n}

/-- The statement of claim L9533. -/
def statement : Prop :=
  ∀ α : ℝ, Irrational α → 0 < α → α < 1 → ∀ k : ℕ, 1 ≤ k →
    (∃ x y : ℝ, IsCellOf (cutPoints α k) x y ∧
        lowerPhaseCell α k = {ρ | Int.fract (ρ - x) < Int.fract (y - x)} ∧
        upperPhaseCell α k =
          {ρ | 0 < Int.fract (ρ - x) ∧ Int.fract (ρ - x) ≤ Int.fract (y - x)} ∧
        ∀ x' y' : ℝ, IsCellOf (cutPoints α k) x' y' →
          Int.fract (y' - x') ≤ Int.fract (y - x)) ∧
    (∀ (ρ : ℝ) (m : ℕ), ∃ i : ℕ, m ≤ i ∧ i ≤ m + k ∧
        ∀ n : ℕ, n < k → lowerWord α ρ (i + n) = charWord α n) ∧
    (∀ (ρ : ℝ) (m : ℕ), ∃ i : ℕ, m ≤ i ∧ i ≤ m + k ∧
        ∀ n : ℕ, n < k → upperWord α ρ (i + n) = charWord α n)

end Collatz.L9533
