/-
Collatz/ModelsComputation/L5342_SparseRealMinPlusObstruction/Statement.lean
-- the statement of claim L5342 (sparse real min-plus obstruction).

Wiki claim: wiki/theory/models_computation/weak_proper_interpretations/L5342_sparse_real_min_plus_obstruction.
Statement field: Let A0,A1 be finite-dimensional min-plus matrices with
entries in R union {+infinity}, and let alpha,beta be initial and
terminal weights with nonempty finite support. Suppose
W(n)=alpha A_b(n) beta is finite for every positive integer n, where
b(n) omits its actual leading binary 1. Then W cannot be both uniformly
proper with |b(n)| and weak under W(2m)>=W(m), W(2m+1)>=W(3m+2) for
every m>=1.

Rendering notes:

* The min-plus scalars `R union {+infinity}` are `WithTop ℝ`, with `⊤`
  the `+infinity` entry; its `+` absorbs `⊤` and its order puts `⊤` on
  top, so `Finset.inf` over `Fin d` is the min-plus sum (an empty minimum
  is `⊤`).
* "Finite-dimensional" is a dimension `d : ℕ`: the matrices are
  `Fin d → Fin d → WithTop ℝ` and the weights `Fin d → WithTop ℝ`. The
  support of a weight is the set of its finite (non-`⊤`) entries; it is
  finite since `Fin d` is, and "nonempty" is `∃ i, alpha i ≠ ⊤` (and the
  same for beta).
* `A_w` for a binary word `w = w_1 ... w_k` is the min-plus product
  `A_(w_1) ... A_(w_k)` (empty product the identity), where the digit
  `false` (0) selects `A0` and `true` (1) selects `A1`. The scalar
  `alpha A_w beta` is computed by `wordValue` as the row
  `alpha A_(w_1) ... A_(w_k)` (`rowWord`, a left fold of `rowMul`) paired
  with `beta` (`pairing`); by associativity of the min-plus product this
  is the same scalar.
* `b(n)` is `binTail n = (Nat.bits n).reverse.tail`: `Nat.bits` lists
  the binary digits least significant first, so its reversal is the
  usual most-significant-first binary word of `n`, and `tail` removes
  its actual leading 1 (for `n = 1`, `b(1)` is empty). `|b(n)|` is
  `(binTail n).length`.
* "Finite for every positive integer n" is `value n ≠ ⊤` for `1 ≤ n`.
* "Uniformly proper with |b(n)|" is `UniformlyProper`: for every real
  bound `B` there is a length `L` such that every positive `n` with
  `|b(n)| ≥ L` has `W(n) ≥ B`.
* "Weak" is `Weak`: for every `m ≥ 1`, `W(m) ≤ W(2m)` and
  `W(3m+2) ≤ W(2m+1)`, compared in `WithTop ℝ`.
* "W cannot be both" is the negation of the conjunction.
-/
import Mathlib

namespace Collatz.L5342

/-- The min-plus product of a row with a matrix:
`(v ⊗ A) j = min_i (v i + A i j)` in `WithTop ℝ`. -/
def rowMul {d : ℕ} (v : Fin d → WithTop ℝ) (A : Fin d → Fin d → WithTop ℝ) :
    Fin d → WithTop ℝ :=
  fun j => Finset.univ.inf fun i => v i + A i j

/-- The row `alpha A_(w_1) ... A_(w_k)` for a binary word `w` read left
to right, the digit `false` selecting `A0` and `true` selecting `A1`. -/
def rowWord {d : ℕ} (A0 A1 : Fin d → Fin d → WithTop ℝ) (α : Fin d → WithTop ℝ)
    (w : List Bool) : Fin d → WithTop ℝ :=
  w.foldl (fun v c => rowMul v (if c then A1 else A0)) α

/-- The min-plus pairing of a row with a column: `min_j (v j + beta j)`. -/
def pairing {d : ℕ} (v β : Fin d → WithTop ℝ) : WithTop ℝ :=
  Finset.univ.inf fun j => v j + β j

/-- `b(n)`: the most-significant-first binary word of `n` with its
leading 1 removed. -/
def binTail (n : ℕ) : List Bool :=
  (Nat.bits n).reverse.tail

/-- The scalar `alpha A_w beta` of a binary word `w`. -/
def wordValue {d : ℕ} (A0 A1 : Fin d → Fin d → WithTop ℝ) (α β : Fin d → WithTop ℝ)
    (w : List Bool) : WithTop ℝ :=
  pairing (rowWord A0 A1 α w) β

/-- `W(n) = alpha A_b(n) beta`. -/
def value {d : ℕ} (A0 A1 : Fin d → Fin d → WithTop ℝ) (α β : Fin d → WithTop ℝ)
    (n : ℕ) : WithTop ℝ :=
  wordValue A0 A1 α β (binTail n)

/-- "Uniformly proper with |b(n)|": `W(n)` exceeds every real bound once
`|b(n)|` is large enough, uniformly in `n`. -/
def UniformlyProper (W : ℕ → WithTop ℝ) : Prop :=
  ∀ B : ℝ, ∃ L : ℕ, ∀ n : ℕ, 1 ≤ n → L ≤ (binTail n).length → (B : WithTop ℝ) ≤ W n

/-- "Weak": `W(2m) ≥ W(m)` and `W(2m+1) ≥ W(3m+2)` for every `m ≥ 1`. -/
def Weak (W : ℕ → WithTop ℝ) : Prop :=
  ∀ m : ℕ, 1 ≤ m → W m ≤ W (2 * m) ∧ W (3 * m + 2) ≤ W (2 * m + 1)

/-- The full claim: a min-plus value with nonempty initial and terminal
supports that is finite at every positive integer is not both uniformly
proper and weak. -/
def statement : Prop :=
  ∀ (d : ℕ) (A0 A1 : Fin d → Fin d → WithTop ℝ) (α β : Fin d → WithTop ℝ),
    (∃ i, α i ≠ ⊤) → (∃ j, β j ≠ ⊤) →
    (∀ n : ℕ, 1 ≤ n → value A0 A1 α β n ≠ ⊤) →
    ¬ (UniformlyProper (value A0 A1 α β) ∧ Weak (value A0 A1 α β))

end Collatz.L5342
