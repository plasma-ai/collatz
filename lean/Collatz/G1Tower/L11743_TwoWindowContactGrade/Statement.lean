/-
Collatz/G1Tower/L11743_TwoWindowContactGrade/Statement.lean -- the
statement of claim L11743 (two-window contact grade).

Wiki claim: wiki/theory/g1_tower/L11743_two_window_contact_grade.
Statement field: Let k>=3, T=4^k-1, c=(T-1)/2, alpha generate F_(2^(2k))^*,
 s_i=(-1)^Tr(alpha^i), and epsilon differ from s only at c.
 For G=sum_(i=0)^(T-1)epsilon_i X^i, every nonzero rational pair
 (Q,R) satisfying X^T | QG-R has max(deg Q,deg R+1)>=c-k.

Rendering notes:

* `F_(2^(2k))` is Mathlib's `GaloisField 2 (2 * k)`, and `Tr` is the
  absolute trace `Algebra.trace (ZMod 2)` to the prime field `ZMod 2`;
  "alpha generates F_(2^(2k))^*" is that every nonzero element is a
  power `alpha ^ n`, `n : ℕ`. The sign `(-1)^Tr` is `1` when the trace
  is `0` and `-1` when it is `1` (`traceSign`).
* `T = 4^k - 1` and `c = (T-1)/2` are natural numbers (`bigT`, `flipPos`;
  `T - 1` is even, so the division is exact). `epsilon` is
  `flipSign`, the integer sequence `s` with the single entry at index
  `c` negated; `G` is `genPoly`, the polynomial over `ℚ` with those
  integer coefficients.
* "Rational pair (Q,R)" is `Q R : ℚ[X]`; "nonzero" is `Q ≠ 0 ∨ R ≠ 0`;
  "`X^T | QG-R`" is divisibility in `ℚ[X]`.
* `max(deg Q, deg R+1) >= c-k` is stated with `Polynomial.degree`, valued
  in `WithBot ℕ`, so `deg 0 = ⊥` and `⊥ + 1 = ⊥`; `c - k` is the
  natural-number subtraction cast into `WithBot ℕ` (`k ≤ c`, so it is
  the true difference).
-/
import Mathlib

namespace Collatz.L11743

open Polynomial

/-- `T = 4^k - 1`. -/
def bigT (k : ℕ) : ℕ := 4 ^ k - 1

/-- `c = (T-1)/2`, the central position of the flip. -/
def flipPos (k : ℕ) : ℕ := (bigT k - 1) / 2

/-- `s_i = (-1)^Tr(alpha^i)`, with `Tr` the absolute trace of
`F_(2^(2k))` over `F_2`. -/
noncomputable def traceSign (k : ℕ) (α : GaloisField 2 (2 * k)) (i : ℕ) : ℤ :=
  if Algebra.trace (ZMod 2) (GaloisField 2 (2 * k)) (α ^ i) = 0 then 1 else -1

/-- `epsilon`: the sequence `s` changed only at the index `c`. -/
noncomputable def flipSign (k : ℕ) (α : GaloisField 2 (2 * k)) (i : ℕ) : ℤ :=
  if i = flipPos k then - traceSign k α i else traceSign k α i

/-- `G = sum_{i<T} epsilon_i X^i` over `ℚ`. -/
noncomputable def genPoly (k : ℕ) (α : GaloisField 2 (2 * k)) : ℚ[X] :=
  ∑ i ∈ Finset.range (bigT k), C ((flipSign k α i : ℤ) : ℚ) * X ^ i

/-- Claim L11743: every nonzero rational contact pair `(Q, R)` of `G`
against `X^T` has grade at least `c - k`. -/
def statement : Prop :=
  ∀ k : ℕ, 3 ≤ k → ∀ α : GaloisField 2 (2 * k),
    (∀ x : GaloisField 2 (2 * k), x ≠ 0 → ∃ n : ℕ, α ^ n = x) →
    ∀ Q R : ℚ[X], (Q ≠ 0 ∨ R ≠ 0) →
      X ^ bigT k ∣ Q * genPoly k α - R →
      ((flipPos k - k : ℕ) : WithBot ℕ) ≤ max Q.degree (R.degree + 1)

end Collatz.L11743
