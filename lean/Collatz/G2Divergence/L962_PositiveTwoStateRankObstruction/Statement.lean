/-
Collatz/G2Divergence/L962_PositiveTwoStateRankObstruction/Statement.lean
-- the statement of claim L962 (positive two-state rank obstruction).

Wiki claim: wiki/theory/g2_divergence/L962_positive_two_state_rank_obstruction.
Statement field: Fix s>=1, two strictly positive real two-by-two matrices A_0,A_1,
and strictly positive real rows u_r and columns v_r for
0<=r<2^s. For the canonical least-significant-bit-first binary word
b_0,...,b_(ell-1) of n>=1, put
H(n)=u_r A_(b_0)...A_(b_(ell-1)) v_r, r=n mod 2^s, and
R(n)=max(ell,H(n)). It is impossible that R(T(n))<=R(n) for every
n>=2 with v_2(n+1)<=2, where T(n)=(3n+1)/2 at odd n and n/2
at even n. The conclusion therefore also holds at every larger
finite depth cap. The obstruction uses actual finite positive orbit
segments with parities 110 and arbitrarily long repetitions of that
macro. It covers arbitrary positive pairs, including singular pairs,
but asserts nothing about finite mixtures, zero matrix entries,
larger dimensions, max-plus products or a whole-future restriction.
[map: shortcut T]

Rendering notes:

* The map `T` is the corpus's shortcut map `collatzT`.
* The binary word of `n` is `Nat.digits 2 n`, which lists the
  least-significant bit first; `wordProd` is the ordinary product
  `A_(b_0) ... A_(b_(ell-1))` of the digit matrices along that list,
  with `digitMat` sending the digit `0` to `A_0` and any other digit
  (here only `1`) to `A_1`. `ell` is its length, and `n = 0`, whose
  word is empty, is excluded by the hypothesis `2 ≤ n` of the claim.
* The matrices, rows and columns are real: `Matrix (Fin 2) (Fin 2) ℝ`
  and `Fin (2 ^ s) → Fin 2 → ℝ`, indexed by the residue
  `r = n mod 2^s`, with the strict positivity of every entry as
  hypotheses. `H` is the dot product `u_r . (wordProd * v_r)`.
* `R n = max ell H(n)` is the maximum of the word length (cast to ℝ)
  and `H n`.
* The bounded-depth hypothesis `v_2(n+1) <= 2` is rendered at a general
  depth `d ≥ 2` as `padicValNat 2 (n + 1) ≤ d`, so the cap `d = 2` of
  the prose and "every larger finite depth cap" are both covered; the
  conclusion is the negation of `R (T n) ≤ R n` for all `n ≥ 2` within
  the depth cap.
* Only the displayed obstruction is stated: the prose's closing
  disclaimers (finite mixtures, zero entries, larger dimensions,
  max-plus products, a whole-future restriction) are scope remarks,
  not formal content, and the 110-parity macro is a proof device, not
  part of the statement.
-/
import Collatz.Core
import Mathlib.Data.Matrix.Mul
import Mathlib.Basic.Real.Basic
import Mathlib.Data.Nat.Digits.Defs
import Mathlib.NumberTheory.Padics.PadicVal.Basic

namespace Collatz.L962

open Matrix

/-- The matrix attached to a binary digit: `A₀` for `0`, `A₁` otherwise. -/
def digitMat (A₀ A₁ : Matrix (Fin 2) (Fin 2) ℝ) (b : ℕ) : Matrix (Fin 2) (Fin 2) ℝ :=
  if b = 0 then A₀ else A₁

/-- The ordinary product `A_(b_0) ⋯ A_(b_(ell-1))` along the
least-significant-bit-first binary word of `n`. -/
def wordProd (A₀ A₁ : Matrix (Fin 2) (Fin 2) ℝ) (n : ℕ) : Matrix (Fin 2) (Fin 2) ℝ :=
  ((Nat.digits 2 n).map (digitMat A₀ A₁)).prod

/-- `H(n) = u_r A_(b_0) ⋯ A_(b_(ell-1)) v_r` with `r = n mod 2^s`. -/
def H (s : ℕ) (A₀ A₁ : Matrix (Fin 2) (Fin 2) ℝ) (u v : Fin (2 ^ s) → Fin 2 → ℝ)
    (n : ℕ) : ℝ :=
  dotProduct (u ⟨n % 2 ^ s, Nat.mod_lt _ (pow_pos (by norm_num) s)⟩)
    (wordProd A₀ A₁ n *ᵥ v ⟨n % 2 ^ s, Nat.mod_lt _ (pow_pos (by norm_num) s)⟩)

/-- `R(n) = max(ell, H(n))`, `ell` the length of the binary word of `n`. -/
def R (s : ℕ) (A₀ A₁ : Matrix (Fin 2) (Fin 2) ℝ) (u v : Fin (2 ^ s) → Fin 2 → ℝ)
    (n : ℕ) : ℝ :=
  max ((Nat.digits 2 n).length : ℝ) (H s A₀ A₁ u v n)

/-- The full claim: for every `s ≥ 1`, every pair of strictly positive
two-by-two real matrices, every family of strictly positive rows and
columns, and every depth cap `d ≥ 2`, the inequality `R (T n) ≤ R n`
fails for some `n ≥ 2` with `v_2 (n + 1) ≤ d`. -/
def statement : Prop :=
  ∀ s : ℕ, 1 ≤ s →
  ∀ A₀ A₁ : Matrix (Fin 2) (Fin 2) ℝ, (∀ i j, 0 < A₀ i j) → (∀ i j, 0 < A₁ i j) →
  ∀ u v : Fin (2 ^ s) → Fin 2 → ℝ, (∀ r i, 0 < u r i) → (∀ r i, 0 < v r i) →
  ∀ d : ℕ, 2 ≤ d →
    ¬ (∀ n : ℕ, 2 ≤ n → padicValNat 2 (n + 1) ≤ d →
        R s A₀ A₁ u v (Collatz.collatzT n) ≤ R s A₀ A₁ u v n)

end Collatz.L962
