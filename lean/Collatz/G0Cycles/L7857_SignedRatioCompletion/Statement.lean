/-
Collatz/G0Cycles/L7857_SignedRatioCompletion/Statement.lean -- the
statement of claim L7857 (signed ratio completion).

Wiki claim: wiki/theory/g0_cycles/unit_support/L7857_signed_ratio_completion.
Statement field: For positive integer parameters t_i and integers h_i,
suppose R=product ((t_i+1)/t_i)^h_i > 1 and T=1/(R-1) is an integer.
Every prime dividing T(T+1) then divides some t_i(t_i+1).
If t_i=3n_i with all n_i positive odd and prime to 3, sum h_i=1 and
E=sum h_i*v_2(t_i+1)>0, then T/3 is positive odd and prime to 3 and
3(T/3)+1=2^E*odd(T+1).
The positive integral specializations Psi(a,b)=ab/(a+b+1) and
Xi(a,b;c)=ab(c+1)/(c(a+b+1)-ab) satisfy this support conclusion.

Rendering notes:

* The finite family of parameters is indexed by `Fin k`, with
  `t : Fin k → ℕ` (positive by hypothesis) and `h : Fin k → ℤ`; `R` is
  `ratio t h` in ℚ, with integer powers as `zpow`. "T = 1/(R-1) is an
  integer" is `T : ℤ` with `(T : ℚ) = 1 / (ratio t h - 1)`; positivity of
  `T` follows from `R > 1`.
* "Every prime dividing T(T+1) divides some t_i(t_i+1)" is
  `SupportedBy`, for a natural prime `p` dividing `T * (T + 1)` in ℤ.
* The second part keeps the first part's setting (`R > 1`, `T` an
  integer), and writes `t_i = 3 n_i` as `t i = 3 * n i` with `n i`
  positive, odd and not divisible by 3. `E` is the integer
  `∑ h i * v_2(t i + 1)` with `v_2` the natural 2-adic valuation, and
  `2^E` is `2 ^ E.toNat` (`E > 0`). `T/3` is the integer `m` with
  `T = 3 * m`; `odd(T+1)` is the corpus `oddPart` of the natural number
  `(T + 1).toNat`.
* `Psi a b` and `Xi a b c` are the rational functions of the prose on
  natural arguments. "Positive integral specialization" is a positive
  natural `T` with `(T : ℚ) = Psi a b` (resp. `Xi a b c`), for positive
  parameters; "satisfy this support conclusion" is that every prime
  dividing `T * (T + 1)` divides `a * (a + 1)`, `b * (b + 1)` (and
  `c * (c + 1)` for `Xi`). The parameter list of `Psi` is `(a, b)` and of
  `Xi` is `(a, b, c)`, the three ratios `R(a) R(b) R(c)^(-1)`.
-/
import Collatz.Core
import Mathlib.Algebra.BigOperators.Fin

namespace Collatz.L7857

/-- The ratio product `R = ∏ ((t_i + 1) / t_i) ^ h_i` in ℚ. -/
def ratio {k : ℕ} (t : Fin k → ℕ) (h : Fin k → ℤ) : ℚ :=
  ∏ i, (((t i : ℚ) + 1) / (t i : ℚ)) ^ (h i)

/-- Every prime dividing `T (T + 1)` divides some `t_i (t_i + 1)`. -/
def SupportedBy {k : ℕ} (t : Fin k → ℕ) (T : ℤ) : Prop :=
  ∀ p : ℕ, p.Prime → (p : ℤ) ∣ T * (T + 1) → ∃ i, p ∣ t i * (t i + 1)

/-- The weight-two product `Psi(a, b) = ab / (a + b + 1)`. -/
def Psi (a b : ℕ) : ℚ :=
  (a : ℚ) * b / ((a : ℚ) + b + 1)

/-- The signed triple `Xi(a, b; c) = ab(c + 1) / (c(a + b + 1) - ab)`. -/
def Xi (a b c : ℕ) : ℚ :=
  (a : ℚ) * b * ((c : ℚ) + 1) / ((c : ℚ) * ((a : ℚ) + b + 1) - (a : ℚ) * b)

/-- The statement of claim L7857. -/
def statement : Prop :=
  (∀ (k : ℕ) (t : Fin k → ℕ) (h : Fin k → ℤ) (T : ℤ),
      (∀ i, 0 < t i) → 1 < ratio t h → (T : ℚ) = 1 / (ratio t h - 1) →
      SupportedBy t T) ∧
    (∀ (k : ℕ) (t n : Fin k → ℕ) (h : Fin k → ℤ) (T : ℤ),
      (∀ i, 0 < n i ∧ Odd (n i) ∧ ¬ 3 ∣ n i ∧ t i = 3 * n i) →
      1 < ratio t h → (T : ℚ) = 1 / (ratio t h - 1) →
      ∑ i, h i = 1 →
      0 < ∑ i, h i * (padicValNat 2 (t i + 1) : ℤ) →
      ∃ m : ℤ, T = 3 * m ∧ 0 < m ∧ Odd m ∧ ¬ (3 : ℤ) ∣ m ∧
        3 * m + 1 = 2 ^ (∑ i, h i * (padicValNat 2 (t i + 1) : ℤ)).toNat *
          (oddPart (T + 1).toNat : ℤ)) ∧
    (∀ a b T : ℕ, 0 < a → 0 < b → 0 < T → (T : ℚ) = Psi a b →
      ∀ p : ℕ, p.Prime → p ∣ T * (T + 1) →
        p ∣ a * (a + 1) ∨ p ∣ b * (b + 1)) ∧
    (∀ a b c T : ℕ, 0 < a → 0 < b → 0 < c → 0 < T → (T : ℚ) = Xi a b c →
      ∀ p : ℕ, p.Prime → p ∣ T * (T + 1) →
        p ∣ a * (a + 1) ∨ p ∣ b * (b + 1) ∨ p ∣ c * (c + 1))

end Collatz.L7857
