/-
Collatz/G0Cycles/L2360_OneExceptionalLetterBound/Statement.lean -- the
statement of claim L2360 (one exceptional letter bound).

Wiki claim: wiki/theory/g0_cycles/L2360_one_exceptional_letter_bound.
Statement field: Let d>3 be odd, v a positive odd integer with 3v<d, and let
the exact signed normal recurrence 2^alpha z_next=3z-d start at v and end at
-s with s positive odd, with word (1^(J-1),delta+1,1^k,ell),
J,delta>=1, k>=0 and ell>=2. Put p=3^J+(2^delta-1)2^J.
Then ell-1 < log2(3)*log2(d*p/2^(J+delta)) and
d^64>2^(25*(ell-1)+10). In particular ell>=2H+2 requires
d^64>2^(50H+35). At H=49,d=4432676798593 no such word has
ell>=100, for any exceptional position, size or appended ones tail.

Rendering notes:

* `d`, `v`, `s` and the states `z` are integers; `J`, `delta`, `k`, `ell`
  and `H` are natural numbers, so `k >= 0` is the type and `H` ranges over
  all natural numbers.
* "The exact signed normal recurrence 2^alpha z_next = 3z - d" is
  `NormalRun d w x y`: each letter `e` of the word `w` is one step
  `2 ^ e * z_next = 3 * z - d` with `z_next` odd, which is exactly the
  statement that `e` is the 2-adic valuation of `3z - d` (the step is
  exact). The run starts at `x = v` and ends at `y = -s`.
* The word `(1^(J-1), delta+1, 1^k, ell)` is `word J δ k ℓ`, a `List ℕ`
  with `J - 1` leading ones (`J >= 1`, so the subtraction is exact).
  `p` is `refNum J δ` in ℕ (`2 ^ δ >= 1`, so the subtraction is exact).
* `log2` is `Real.logb 2`; the first bound is stated over ℝ with
  `(d : ℝ) * p / 2 ^ (J + δ)`. The two power bounds are stated in ℤ,
  where `ell - 1` is exact because `ell >= 2`.
* "In particular ell >= 2H+2 requires d^64 > 2^(50H+35)" is stated for
  every `H : ℕ` under the same hypotheses.
* The final clause fixes `d = 4432676798593` (the context `H = 49`
  supplies the threshold `ell >= 2H+2 = 100`) and asserts that no run with
  the hypotheses above has `ell >= 100`, for every `J`, `delta`, `k`
  (exceptional position, size, appended ones tail), `v` and `s`. The
  divisibility `d | 2^49 - 1` of the prose context is not a hypothesis.
-/
import Mathlib

namespace Collatz.L2360

/-- `NormalRun d w x y`: the exact signed normal recurrence
`2 ^ alpha * z_next = 3 * z - d` steps through the letters of `w`
from `x` to `y`; each step's output is odd, so each letter is the exact
2-adic valuation of `3 * z - d`. -/
def NormalRun (d : ℤ) : List ℕ → ℤ → ℤ → Prop
  | [], x, y => y = x
  | e :: t, x, y => ∃ x₁ : ℤ, 2 ^ e * x₁ = 3 * x - d ∧ Odd x₁ ∧ NormalRun d t x₁ y

/-- The word `(1^(J-1), delta+1, 1^k, ell)`. -/
def word (J δ k ℓ : ℕ) : List ℕ :=
  List.replicate (J - 1) 1 ++ [δ + 1] ++ List.replicate k 1 ++ [ℓ]

/-- `p = 3^J + (2^delta - 1) 2^J`. -/
def refNum (J δ : ℕ) : ℕ :=
  3 ^ J + (2 ^ δ - 1) * 2 ^ J

/-- The hypotheses: `d > 3` odd, `v` positive odd with `3v < d`, `s`
positive odd, `J, delta >= 1`, `ell >= 2`, and the exact run from `v` to
`-s` with word `(1^(J-1), delta+1, 1^k, ell)`. -/
def OneExceptionalRun (d v s : ℤ) (J δ k ℓ : ℕ) : Prop :=
  3 < d ∧ Odd d ∧ 0 < v ∧ Odd v ∧ 3 * v < d ∧ 0 < s ∧ Odd s ∧
    1 ≤ J ∧ 1 ≤ δ ∧ 2 ≤ ℓ ∧ NormalRun d (word J δ k ℓ) v (-s)

/-- "ell-1 < log2(3)*log2(d*p/2^(J+delta))". -/
def logBound : Prop :=
  ∀ (d v s : ℤ) (J δ k ℓ : ℕ), OneExceptionalRun d v s J δ k ℓ →
    (ℓ : ℝ) - 1 < Real.logb 2 3 * Real.logb 2 ((d : ℝ) * refNum J δ / 2 ^ (J + δ))

/-- "d^64>2^(25*(ell-1)+10)". -/
def powerBound : Prop :=
  ∀ (d v s : ℤ) (J δ k ℓ : ℕ), OneExceptionalRun d v s J δ k ℓ →
    (2 : ℤ) ^ (25 * (ℓ - 1) + 10) < d ^ 64

/-- "In particular ell>=2H+2 requires d^64>2^(50H+35)". -/
def heightBound : Prop :=
  ∀ (d v s : ℤ) (J δ k ℓ : ℕ), OneExceptionalRun d v s J δ k ℓ →
    ∀ H : ℕ, 2 * H + 2 ≤ ℓ → (2 : ℤ) ^ (50 * H + 35) < d ^ 64

/-- "At H=49,d=4432676798593 no such word has ell>=100, for any
exceptional position, size or appended ones tail". -/
def heightCertificate : Prop :=
  ∀ (v s : ℤ) (J δ k ℓ : ℕ), OneExceptionalRun 4432676798593 v s J δ k ℓ →
    ¬ 100 ≤ ℓ

/-- The full claim: the logarithmic bound, the power bound, its height
form, and the targeted height-49 decision. -/
def statement : Prop :=
  logBound ∧ powerBound ∧ heightBound ∧ heightCertificate

end Collatz.L2360
