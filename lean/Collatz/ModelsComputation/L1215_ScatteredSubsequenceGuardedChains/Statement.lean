/-
Collatz/ModelsComputation/L1215_ScatteredSubsequenceGuardedChains/Statement.lean -- the
statement of claim L1215 (scattered subsequence counts along guarded chains).

Wiki claim: wiki/theory/models_computation/guarded_mod8/L1215_scattered_subsequence_guarded_chains.
Statement field: For all positive integers d,L,H there are positive integers
n_0,...,n_L and positive lengths ell_j with T^ell_j(n_j)=n_(j+1),
all intervening points in Omega_H={n>=H: 3 does not divide n and
T^i(n) is not 7 modulo 8 for 0<=i<=4}, such that every scattered
binary subsequence count N_v(bin(n_j)), 1<=|v|<=d, strictly increases
with j. Consequently a nonconstant polynomial with nonnegative
coefficients in these counts cannot be the lower coordinate of a
lexicographically weak pair on all guarded steps with a finite-range
upper coordinate. This includes nonconstant natural upper unitriangular
value automata. [map: shortcut T; digits: most significant first]

Rendering notes:

* `T` is the corpus shortcut map `collatzT`; `Omega_H` is `InOmega H`,
  read literally (`H ≤ n`, `¬ 3 ∣ n`, and `T^[i] n % 8 ≠ 7` for
  `i ≤ 4`).
* `bin n` is the canonical binary numeral, most significant digit
  first: `(Nat.bits n).reverse` (`bin 0 = []`, no leading zeros).
  Binary words are `List Bool` (`true` is the digit 1).
* `N_v(w)` is `subseqCount v w = w.sublists.count v`: `List.sublists w`
  lists one entry per set of positions of `w` (it has `2 ^ |w|`
  entries), so the count is the number of increasing position tuples
  of `w` that spell `v` -- scattered occurrences with distinct
  positions in increasing order.
* The chains (`guardedChains`) are indexed `n 0, ..., n L` with
  lengths `ell j` for `j < L`; "all intervening points" is read as
  every point `T^[i] (n j)`, `0 ≤ i ≤ ell j`, of every segment, its
  endpoints included. "Strictly increases with j" is
  `N_v(bin(n j)) < N_v(bin(n (j+1)))` for every `j < L` and every
  binary word `v` with `1 ≤ |v| ≤ d`.
* A guarded step is a step `n -> T n` with both `n` and `T n` in
  `Omega_H`. A pair `(U, Y)` is lexicographically weak on it when
  `(U (T n), Y (T n)) ≤ (U n, Y n)` in the lexicographic order
  (`LexWeakOnGuardedSteps`). The upper coordinate `U` takes values in
  an arbitrary linear order `α` and has finite range; the
  consequences are stated for every `H : ℕ` (`H = 0` included).
* "A nonconstant polynomial with nonnegative coefficients in these
  counts" is a real multivariate polynomial `P` in variables indexed
  by binary words, every variable a nonempty word (the counts with
  `|v| ≥ 1`; any finite set of them lies below some `d`), every
  coefficient `≥ 0`, and `P.totalDegree ≠ 0` (not a constant
  polynomial). Its value at `n` is `P` evaluated at
  `X_v := N_v(bin n)`.
* A natural upper unitriangular value automaton on `k` states
  (`UnitriangularAutomaton k`) has natural initial and final vectors
  and one natural `k × k` matrix per letter, each with diagonal
  entries `1` and zero entries below the diagonal; its value on a
  word `w = w_1 ... w_r` is `init ⬝ M_(w_1) ⋯ M_(w_r) ⬝ final`
  (`value`), read on `bin n`. "Nonconstant" is read as nonconstant
  on binary words (`value w ≠ value w'` for some words `w, w'`), the
  weaker hypothesis.
-/
import Collatz.Core
import Mathlib.Algebra.MvPolynomial.Variables
import Mathlib.Data.Matrix.Mul
import Mathlib.Basic.Real.Basic

namespace Collatz.L1215

/-- `Omega_H = {n >= H : 3 does not divide n and T^i(n) is not 7
modulo 8 for 0 <= i <= 4}`, with `T` the shortcut map. -/
def InOmega (H n : ℕ) : Prop :=
  H ≤ n ∧ ¬ 3 ∣ n ∧ ∀ i ≤ 4, collatzT^[i] n % 8 ≠ 7

/-- The canonical binary numeral of `n`, most significant digit
first (`true` is the digit 1); `bin 0 = []`. -/
def bin (n : ℕ) : List Bool :=
  (Nat.bits n).reverse

/-- `N_v(w)`: the number of occurrences of `v` in `w` as a scattered
subsequence (one entry of `w.sublists` per set of positions). -/
def subseqCount (v w : List Bool) : ℕ :=
  w.sublists.count v

/-- The first part: for all positive `d, L, H`, a chain
`n 0, ..., n L` of positive integers with positive lengths `ell j`,
`T^(ell j) (n j) = n (j+1)`, every point of every segment in
`Omega_H`, along which every `N_v(bin(n j))` with `1 ≤ |v| ≤ d`
strictly increases. -/
def guardedChains : Prop :=
  ∀ d L H : ℕ, 0 < d → 0 < L → 0 < H →
    ∃ (n ell : ℕ → ℕ),
      (∀ j ≤ L, 0 < n j) ∧
      (∀ j < L, 0 < ell j ∧ collatzT^[ell j] (n j) = n (j + 1) ∧
        ∀ i ≤ ell j, InOmega H (collatzT^[i] (n j))) ∧
      ∀ v : List Bool, 1 ≤ v.length → v.length ≤ d → ∀ j < L,
        subseqCount v (bin (n j)) < subseqCount v (bin (n (j + 1)))

/-- `(U, Y)` is lexicographically weak on every guarded step of
`Omega_H`: whenever `n` and `T n` both lie in `Omega_H`,
`(U (T n), Y (T n)) ≤ (U n, Y n)` lexicographically. -/
def LexWeakOnGuardedSteps {α β : Type} [LinearOrder α] [LinearOrder β]
    (H : ℕ) (U : ℕ → α) (Y : ℕ → β) : Prop :=
  ∀ n, InOmega H n → InOmega H (collatzT n) →
    toLex (U (collatzT n), Y (collatzT n)) ≤ toLex (U n, Y n)

/-- "Consequently a nonconstant polynomial with nonnegative
coefficients in these counts cannot be the lower coordinate of a
lexicographically weak pair on all guarded steps with a finite-range
upper coordinate." -/
def polynomialObstruction : Prop :=
  ∀ P : MvPolynomial (List Bool) ℝ,
    (∀ m, 0 ≤ P.coeff m) → (∀ v ∈ P.vars, v ≠ []) → P.totalDegree ≠ 0 →
    ∀ H : ℕ, ∀ (α : Type) [LinearOrder α] (U : ℕ → α), (Set.range U).Finite →
      ¬ LexWeakOnGuardedSteps H U
        (fun n => MvPolynomial.eval (fun v => (subseqCount v (bin n) : ℝ)) P)

/-- A natural upper unitriangular value automaton on `k` states:
natural initial and final vectors and a natural letter matrix for
each binary digit, with diagonal entries `1` and zeros below the
diagonal. -/
structure UnitriangularAutomaton (k : ℕ) where
  init : Fin k → ℕ
  letter : Bool → Matrix (Fin k) (Fin k) ℕ
  final : Fin k → ℕ
  diag_one : ∀ e i, letter e i i = 1
  below_zero : ∀ e i j, j < i → letter e i j = 0

/-- The value `init ⬝ M_(w_1) ⋯ M_(w_r) ⬝ final` of the automaton
on the word `w = w_1 ... w_r`. -/
def UnitriangularAutomaton.value {k : ℕ} (A : UnitriangularAutomaton k)
    (w : List Bool) : ℕ :=
  dotProduct A.init (Matrix.mulVec (w.map A.letter).prod A.final)

/-- "This includes nonconstant natural upper unitriangular value
automata": such an automaton's value on `bin n` cannot be the lower
coordinate either. -/
def automatonObstruction : Prop :=
  ∀ (k : ℕ) (A : UnitriangularAutomaton k), (∃ w w' : List Bool, A.value w ≠ A.value w') →
    ∀ H : ℕ, ∀ (α : Type) [LinearOrder α] (U : ℕ → α), (Set.range U).Finite →
      ¬ LexWeakOnGuardedSteps H U (fun n => A.value (bin n))

/-- The full claim: the guarded chains, the polynomial obstruction,
and its automaton special case. -/
def statement : Prop :=
  guardedChains ∧ polynomialObstruction ∧ automatonObstruction

end Collatz.L1215
