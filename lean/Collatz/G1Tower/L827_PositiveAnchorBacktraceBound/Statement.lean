/-
Collatz/G1Tower/L827_PositiveAnchorBacktraceBound/Statement.lean -- the
statement of claim L827 (positive-anchor back-trace bound).

Wiki claim: wiki/theory/g1_tower/L827_positive_anchor_backtrace_bound.
Statement field: Let T(x)=(3x+1)/2 for odd integers x and T(x)=x/2 for even
integers x. For a finite Boolean word p of length h and one-count
a, define C_0=0 and C_(i+1)=3^(p_i)C_i+p_i*2^i, and write
C_p=C_h and B_p(y)=(2^h*y-C_p)/3^a.
Let n, alpha and beta be positive integers with 3^a dividing n.
If z=B_p(alpha*n+beta) is an integer, then B_p(beta) is a
positive integer, z is positive and has actual parity prefix p,
T^h(z)=alpha*n+beta, and beta*(z-1)>=alpha*n.
In particular alpha>=beta implies z>n. Consequently, for any
A>=0 and positive n divisible by 3^A, no integral inverse word
with at most A ones, of any length, lowers n through any partner
alpha*n+beta with positive integers alpha>=beta>=1. For the
partner 2n+1 the sharper bound is z>=2n+1. [map: shortcut T]

Rendering notes:

* `T` is `shortcutT : ℤ → ℤ` on all integers (the Core map `collatzT`
  lives on ℕ, while the statement and its proof use `T` on integers of
  both signs); ℤ division by 2 is exact on both branches.
* A word is `p : List Bool` (`true` is the letter 1), `h` is
  `p.length`, the one-count `a` is `p.count true`, and the letter value
  `p_i` is `(p.getD i false).toNat`. `C_i` is `carrySeq p i`, by the
  literal recursion `C_0 = 0`, `C_(i+1) = 3^(p_i) C_i + p_i 2^i`, and
  `C_p` is `carry p = carrySeq p h`.
* `B_p(y)` is the rational `backtrace p y = (2^h y - C_p) / 3^a`; "`z =
  B_p(...)` is an integer" is `z : ℤ` with `(z : ℚ) = backtrace p ...`,
  and "`B_p(beta)` is a positive integer" is `∃ r : ℤ, (r : ℚ) =
  backtrace p beta ∧ 0 < r`.
* `n`, `alpha`, `beta` are integers with `0 < n`, `0 < alpha`,
  `0 < beta`; `A ≥ 0` is `A : ℕ`.
* "`z` has actual parity prefix `p`" is: for every `i < h`,
  `T^i(z)` is odd (`% 2 = 1`) iff `p_i = 1`.
* "In particular alpha>=beta implies z>n" is stated under the same
  hypotheses as the main part (`highPartner`).
* "No integral inverse word ... lowers n" is: for every word `p` with
  `p.count true ≤ A` (any length), every `alpha ≥ beta ≥ 1` and every
  integer `z = B_p(alpha*n+beta)`, `¬ z < n` (`noLowering`).
* The `2n+1` bound is the partner `alpha = 2`, `beta = 1` under the main
  part's hypotheses on `n` and `p` (`partnerTwo`).
-/
import Mathlib.Data.Rat.Defs
import Mathlib.Algebra.Order.Field.Basic
import Mathlib.Data.Int.Order.Basic
import Mathlib.Logic.Function.Iterate

namespace Collatz.L827

/-- The shortcut map `T` on integers: `T(x) = (3x+1)/2` for odd `x`,
`T(x) = x/2` for even `x`. -/
def shortcutT (x : ℤ) : ℤ :=
  if x % 2 = 0 then x / 2 else (3 * x + 1) / 2

/-- The carry sequence `C_0 = 0`, `C_(i+1) = 3^(p_i) C_i + p_i 2^i`,
with `p_i = (p.getD i false).toNat`. -/
def carrySeq (p : List Bool) : ℕ → ℤ
  | 0 => 0
  | i + 1 => 3 ^ (p.getD i false).toNat * carrySeq p i + (p.getD i false).toNat * 2 ^ i

/-- The carry `C_p = C_h` of a word of length `h`. -/
def carry (p : List Bool) : ℤ :=
  carrySeq p p.length

/-- The inverse word value `B_p(y) = (2^h y - C_p) / 3^a`, with `h` the
length and `a` the one-count of `p`. -/
def backtrace (p : List Bool) (y : ℤ) : ℚ :=
  ((2 : ℚ) ^ p.length * y - carry p) / 3 ^ p.count true

/-- The main part: for positive `n, alpha, beta` with `3^a ∣ n` and an
integral `z = B_p(alpha*n+beta)`, `B_p(beta)` is a positive integer,
`z` is positive with actual parity prefix `p`, `T^h(z) = alpha*n+beta`,
and `beta*(z-1) ≥ alpha*n`. -/
def anchorBound : Prop :=
  ∀ p : List Bool, ∀ n α β : ℤ, 0 < n → 0 < α → 0 < β →
    (3 : ℤ) ^ p.count true ∣ n →
    ∀ z : ℤ, (z : ℚ) = backtrace p (α * n + β) →
      (∃ r : ℤ, (r : ℚ) = backtrace p β ∧ 0 < r) ∧
      0 < z ∧
      (∀ i (hi : i < p.length), (shortcutT^[i] z % 2 = 1 ↔ p[i] = true)) ∧
      shortcutT^[p.length] z = α * n + β ∧
      α * n ≤ β * (z - 1)

/-- "In particular alpha>=beta implies z>n". -/
def highPartner : Prop :=
  ∀ p : List Bool, ∀ n α β : ℤ, 0 < n → 0 < α → 0 < β →
    (3 : ℤ) ^ p.count true ∣ n →
    ∀ z : ℤ, (z : ℚ) = backtrace p (α * n + β) → β ≤ α → n < z

/-- "for any A>=0 and positive n divisible by 3^A, no integral inverse
word with at most A ones, of any length, lowers n through any partner
alpha*n+beta with positive integers alpha>=beta>=1". -/
def noLowering : Prop :=
  ∀ A : ℕ, ∀ n : ℤ, 0 < n → (3 : ℤ) ^ A ∣ n →
    ∀ p : List Bool, p.count true ≤ A →
      ∀ α β : ℤ, 1 ≤ β → β ≤ α →
        ∀ z : ℤ, (z : ℚ) = backtrace p (α * n + β) → ¬ z < n

/-- "For the partner 2n+1 the sharper bound is z>=2n+1". -/
def partnerTwo : Prop :=
  ∀ p : List Bool, ∀ n : ℤ, 0 < n → (3 : ℤ) ^ p.count true ∣ n →
    ∀ z : ℤ, (z : ℚ) = backtrace p (2 * n + 1) → 2 * n + 1 ≤ z

/-- The full claim: the positive-anchor back-trace bound, its
`alpha ≥ beta` consequence, the bounded-one-count no-lowering
corollary, and the sharper `2n+1` bound. -/
def statement : Prop :=
  anchorBound ∧ highPartner ∧ noLowering ∧ partnerTwo

end Collatz.L827
