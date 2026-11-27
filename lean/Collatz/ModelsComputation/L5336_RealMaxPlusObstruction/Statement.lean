/-
Collatz/ModelsComputation/L5336_RealMaxPlusObstruction/Statement.lean -- the
statement of claim L5336 (real max-plus obstruction).

Wiki claim: wiki/theory/models_computation/weak_proper_interpretations/L5336_real_max_plus_obstruction.
Statement field: For finite-dimensional max-plus matrices F,T with
entries in R union {-infinity} and arbitrary initial and terminal
weights in that set, suppose W(n)=alpha*A_b(n)*beta is finite for every
positive integer. If W(n)>=W(C(n)) for every n>=2, then
min_{|b(n)|=N} W(n) does not tend to positive infinity. Missing digit
edges and restricted initial or terminal support are allowed;
+infinity entries are excluded.

Rendering notes:

* The max-plus scalars `R union {-infinity}` are `WithBot ℝ`, with `⊥`
  the `-infinity` entry; its `+` absorbs `⊥` and its order puts `⊥` at
  the bottom, so `Finset.sup` over `Fin d` is the max-plus sum (an
  empty maximum is `⊥`). The type has no `+infinity`, which is the
  exclusion of `+infinity` entries.
* "Finite-dimensional" is a dimension `d : ℕ`: the matrices are
  `Fin d → Fin d → WithBot ℝ` and the weights `Fin d → WithBot ℝ`,
  every entry arbitrary. A `⊥` matrix entry is a missing digit edge
  and a `⊥` weight entry lies outside the initial or terminal
  support, so both are allowed by the arbitrary entries.
* `A_w` for a binary word `w = w_1 ... w_k` is the max-plus product
  `A_(w_1) ... A_(w_k)` in row reading order (empty product the
  identity), where the digit `false` (0) selects `F` and `true` (1)
  selects `T`. The scalar `alpha A_w beta` is computed by `wordWeight`
  as the row `alpha A_(w_1) ... A_(w_k)` (`rowWord`, a left fold of
  `rowMul`) paired with `beta` (`pairing`); by associativity of the
  max-plus product this is the same scalar.
* `b(n)` is `binTail n = (Nat.bits n).reverse.tail`: `Nat.bits` lists
  the binary digits least significant first, so its reversal is the
  usual most-significant-first binary word of `n`, and `tail` removes
  its actual leading 1 (for `n = 1`, `b(1)` is empty). `|b(n)|` is
  `(binTail n).length`.
* "Finite for every positive integer" is `value n ≠ ⊥` for `1 ≤ n`.
* `C` is the shortcut Collatz map `Collatz.collatzT`
  (`C(n) = n/2` for even `n`, `(3n+1)/2` for odd `n`). "W(n)>=W(C(n))
  for every n>=2" is `Weak`, compared in `WithBot ℝ`.
* The positive integers `n` with `|b(n)| = N` are exactly those with
  `2^N ≤ n < 2^(N+1)`, so `min_{|b(n)|=N} W(n)` is `minLevel W N`, the
  minimum (`Finset.inf'`) of `W` over the nonempty interval
  `Finset.Ico (2^N) (2^(N+1))`. "Tends to positive infinity" is
  `Filter.Tendsto (minLevel W) atTop atTop` in `WithBot ℝ`, and the
  claim is its negation.
-/
import Mathlib
import Collatz.Core

namespace Collatz.L5336

/-- The max-plus product of a row with a matrix:
`(v ⊗ A) j = max_i (v i + A i j)` in `WithBot ℝ`. -/
def rowMul {d : ℕ} (v : Fin d → WithBot ℝ) (A : Fin d → Fin d → WithBot ℝ) :
    Fin d → WithBot ℝ :=
  fun j => Finset.univ.sup fun i => v i + A i j

/-- The row `alpha A_(w_1) ... A_(w_k)` for a binary word `w` read left
to right, the digit `false` selecting `F` and `true` selecting `T`. -/
def rowWord {d : ℕ} (F T : Fin d → Fin d → WithBot ℝ) (α : Fin d → WithBot ℝ)
    (w : List Bool) : Fin d → WithBot ℝ :=
  w.foldl (fun v c => rowMul v (if c then T else F)) α

/-- The max-plus pairing of a row with a column: `max_j (v j + beta j)`. -/
def pairing {d : ℕ} (v β : Fin d → WithBot ℝ) : WithBot ℝ :=
  Finset.univ.sup fun j => v j + β j

/-- `b(n)`: the most-significant-first binary word of `n` with its
leading 1 removed. -/
def binTail (n : ℕ) : List Bool :=
  (Nat.bits n).reverse.tail

/-- The scalar `alpha A_w beta` of a binary word `w`. -/
def wordWeight {d : ℕ} (F T : Fin d → Fin d → WithBot ℝ) (α β : Fin d → WithBot ℝ)
    (w : List Bool) : WithBot ℝ :=
  pairing (rowWord F T α w) β

/-- `W(n) = alpha A_b(n) beta`. -/
def value {d : ℕ} (F T : Fin d → Fin d → WithBot ℝ) (α β : Fin d → WithBot ℝ)
    (n : ℕ) : WithBot ℝ :=
  wordWeight F T α β (binTail n)

/-- "W(n) >= W(C(n)) for every n >= 2", with `C` the shortcut map. -/
def Weak (W : ℕ → WithBot ℝ) : Prop :=
  ∀ n : ℕ, 2 ≤ n → W (collatzT n) ≤ W n

/-- `min_{|b(n)|=N} W(n)`: the minimum of `W` over the positive
integers `2^N ≤ n < 2^(N+1)`, those whose word `b(n)` has length `N`. -/
def minLevel (W : ℕ → WithBot ℝ) (N : ℕ) : WithBot ℝ :=
  (Finset.Ico (2 ^ N) (2 ^ (N + 1))).inf'
    (Finset.nonempty_Ico.mpr (Nat.pow_lt_pow_right (by norm_num) (Nat.lt_succ_self N))) W

/-- The full claim: a max-plus value finite at every positive integer
and weak along every shortcut step from `n ≥ 2` has level minima that
do not tend to positive infinity. -/
def statement : Prop :=
  ∀ (d : ℕ) (F T : Fin d → Fin d → WithBot ℝ) (α β : Fin d → WithBot ℝ),
    (∀ n : ℕ, 1 ≤ n → value F T α β n ≠ ⊥) →
    Weak (value F T α β) →
    ¬ Filter.Tendsto (minLevel (value F T α β)) Filter.atTop Filter.atTop

end Collatz.L5336
