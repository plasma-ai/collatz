/-
Collatz/ModelsComputation/L5327_CarryComparisonCriterion/Statement.lean -- the
statement of claim L5327 (carry comparison criterion).

Wiki claim: wiki/theory/models_computation/weak_proper_interpretations/L5327_carry_comparison_criterion.
Statement field: Let F,T,B0,B1,B2 be nonnegative d-by-d real matrices, alpha a nonzero nonnegative row, beta a strictly positive column, and lambda>1. Suppose alpha*T<=alpha*B0, alpha*F^2<=alpha*B1, alpha*F*T<=alpha*B2; B0*F<=F*B0, B0*T<=F*B1, B1*F<=F*B2, B1*T<=T*B0, B2*F<=T*B1, B2*T<=T*B2; F*beta>=beta and B2*beta<=T*beta; and F*1,T*1>=lambda*1, all entrywise. Then W(n)=alpha A_b(n) beta is weak for every shortcut step from n>=2 and W(n)>=min(beta)*(alpha*1)*lambda^|b(n)|. These matrices also weakly orient all eleven literal mixed-numeral rules in nonnegative contexts.

Rendering notes:

* The dimension `d` is a natural number and the matrices are over
  `Fin d`; `A_0 = F`, `A_1 = T`, `A_b(n)` is `Collatz.L5326.abMat F T n`
  and `W(n) = α A_b(n) β` is `Collatz.L5326.rowSeries α β F T n`. The
  three carry matrices `B0, B1, B2` are the family `B : Fin 3 → Matrix`,
  so `B_c` is `B c`. "Nonnegative" and "all entrywise" are entrywise;
  "nonzero nonnegative row" is `α ≠ 0` and `0 ≤ α i` for all `i`;
  "strictly positive column" is `0 < β i` for all `i`; `1` is the
  all-ones vector; `F*1 ≥ λ*1` is `λ ≤ ∑ j, F i j` for every row `i`.
  `α*F^2` is the row `α ᵥ* (F * F)`, `α*F*T` is `α ᵥ* (F * T)`.
* "Weak for every shortcut step from `n ≥ 2`" is
  `W (collatzT n) ≤ W n` for all `n ≥ 2` (`collatzT` is the corpus's
  shortcut map), the shortcut step of `n = 2m` being `m` and of
  `n = 2m+1` being `3m+2`.
* `|b(n)|`, the length of the binary word below the leading 1, is
  `Nat.log 2 n`, and `W(n) ≥ …` is claimed for all `n ≥ 1`. `min(β)` is
  stated as a least element `ε` of the range of `β`: the claim is that
  such an `ε` exists (the range is nonempty and finite since `α ≠ 0`
  forces `d ≥ 1`) and that the bound holds with it. `α*1` is
  `∑ i, α i`.
* The eleven literal mixed-numeral rules are the rules of claim L5300 on
  canonical words `L w R`: six carries `f0 -> 0f, f1 -> 0t, f2 -> 1f,
  t0 -> 1t, t1 -> 2f, t2 -> 2t`, three leading rules
  `L0 -> Lt, L1 -> Lff, L2 -> Lft`, and two terminal rules `fR -> R,
  tR -> 2R`, as pairs of words over the tokens `L`, `R`, `f`, `t`, `0`,
  `1`, `2` (`elevenRules`). The interpretation sends `f, t, 0, 1, 2` to
  `F, T, B0, B1, B2`, a word to the product of its letters in reading
  order, the left delimiter `L` to the row `α` and the right delimiter
  `R` to the column `β`: the value of a word is `row · product · column`,
  where the row is `α` when the word begins with `L` and otherwise a
  context row `p`, and the column is `β` when the word ends with `R` and
  otherwise a context column `q` (`wordValue`).
* "Weakly orient ... in nonnegative contexts" is: for every rule
  `l -> r` and all entrywise nonnegative context rows `p` and columns
  `q`, the value of `r` is at most the value of `l` (the value does not
  increase when a rule is applied). The context vectors play the role
  of the interpreted word before and after the rule occurrence; the
  contexts at a delimiter are the fixed `α`, `β`.
-/
import Mathlib
import Collatz.Core
import Collatz.ModelsComputation.L5326_ReducedJointCarrySystem.Statement

namespace Collatz.L5327

open Matrix Collatz.L5326

/-- Entrywise order on square matrices. -/
def MatLE {d : ℕ} (M N : Matrix (Fin d) (Fin d) ℝ) : Prop :=
  ∀ i j, M i j ≤ N i j

/-- Entrywise nonnegativity of a square matrix. -/
def MatNonneg {d : ℕ} (M : Matrix (Fin d) (Fin d) ℝ) : Prop :=
  ∀ i j, 0 ≤ M i j

/-- The hypotheses of the criterion: nonnegativity, the initial, carry,
terminal and row-growth comparisons. -/
def Hypotheses {d : ℕ} (F T : Matrix (Fin d) (Fin d) ℝ) (B : Fin 3 → Matrix (Fin d) (Fin d) ℝ)
    (α β : Fin d → ℝ) (lam : ℝ) : Prop :=
  MatNonneg F ∧ MatNonneg T ∧ (∀ c, MatNonneg (B c)) ∧
    (∀ i, 0 ≤ α i) ∧ α ≠ 0 ∧ (∀ i, 0 < β i) ∧ 1 < lam ∧
    -- initial comparisons
    α ᵥ* T ≤ α ᵥ* B 0 ∧ α ᵥ* (F * F) ≤ α ᵥ* B 1 ∧ α ᵥ* (F * T) ≤ α ᵥ* B 2 ∧
    -- carry comparisons
    MatLE (B 0 * F) (F * B 0) ∧ MatLE (B 0 * T) (F * B 1) ∧ MatLE (B 1 * F) (F * B 2) ∧
    MatLE (B 1 * T) (T * B 0) ∧ MatLE (B 2 * F) (T * B 1) ∧ MatLE (B 2 * T) (T * B 2) ∧
    -- terminal comparisons
    β ≤ F *ᵥ β ∧ B 2 *ᵥ β ≤ T *ᵥ β ∧
    -- row growth
    (∀ i, lam ≤ ∑ j, F i j) ∧ (∀ i, lam ≤ ∑ j, T i j)

/-- The tokens of mixed-numeral words: the delimiters `L`, `R`, the binary
digits `f`, `t` and the ternary digits `0`, `1`, `2`. -/
inductive Tok : Type
  | L : Tok
  | R : Tok
  | f : Tok
  | t : Tok
  | dig : Fin 3 → Tok
  deriving DecidableEq

/-- The eleven literal rules `l -> r` on canonical words: six carries, three
leading rules, two terminal rules. -/
def elevenRules : List (List Tok × List Tok) :=
  [([Tok.f, Tok.dig 0], [Tok.dig 0, Tok.f]), ([Tok.f, Tok.dig 1], [Tok.dig 0, Tok.t]),
    ([Tok.f, Tok.dig 2], [Tok.dig 1, Tok.f]), ([Tok.t, Tok.dig 0], [Tok.dig 1, Tok.t]),
    ([Tok.t, Tok.dig 1], [Tok.dig 2, Tok.f]), ([Tok.t, Tok.dig 2], [Tok.dig 2, Tok.t]),
    ([Tok.L, Tok.dig 0], [Tok.L, Tok.t]), ([Tok.L, Tok.dig 1], [Tok.L, Tok.f, Tok.f]),
    ([Tok.L, Tok.dig 2], [Tok.L, Tok.f, Tok.t]), ([Tok.f, Tok.R], [Tok.R]),
    ([Tok.t, Tok.R], [Tok.dig 2, Tok.R])]

/-- The matrix of a token: `f, t, 0, 1, 2 ↦ F, T, B0, B1, B2`; the delimiters
carry no matrix. -/
def tokMat {d : ℕ} (F T : Matrix (Fin d) (Fin d) ℝ) (B : Fin 3 → Matrix (Fin d) (Fin d) ℝ) :
    Tok → Matrix (Fin d) (Fin d) ℝ
  | Tok.L => 1
  | Tok.R => 1
  | Tok.f => F
  | Tok.t => T
  | Tok.dig c => B c

/-- The value of a word: `row · product of its letters · column`, the row
being `α` when the word begins with `L` and the context row `p` otherwise,
the column being `β` when it ends with `R` and the context column `q`
otherwise. -/
def wordValue {d : ℕ} (F T : Matrix (Fin d) (Fin d) ℝ) (B : Fin 3 → Matrix (Fin d) (Fin d) ℝ)
    (α β p q : Fin d → ℝ) (w : List Tok) : ℝ :=
  ((if w.head? = some Tok.L then α else p) ᵥ* (w.map (tokMat F T B)).prod) ⬝ᵥ
    (if w.getLast? = some Tok.R then β else q)

/-- Claim L5327. -/
def statement : Prop :=
  ∀ (d : ℕ) (F T : Matrix (Fin d) (Fin d) ℝ) (B : Fin 3 → Matrix (Fin d) (Fin d) ℝ)
    (α β : Fin d → ℝ) (lam : ℝ), Hypotheses F T B α β lam →
    (∀ n : ℕ, 2 ≤ n → rowSeries α β F T (collatzT n) ≤ rowSeries α β F T n) ∧
      (∃ ε : ℝ, IsLeast (Set.range β) ε ∧
        ∀ n : ℕ, 1 ≤ n →
          ε * (∑ i, α i) * lam ^ Nat.log 2 n ≤ rowSeries α β F T n) ∧
      (∀ r ∈ elevenRules, ∀ p q : Fin d → ℝ, 0 ≤ p → 0 ≤ q →
        wordValue F T B α β p q r.2 ≤ wordValue F T B α β p q r.1)

end Collatz.L5327
