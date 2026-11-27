/-
Collatz/G1Tower/L3444_ParameterPolynomialSuppliers/Statement.lean -- the
statement of claim L3444 (parameter polynomial suppliers).

Wiki claim: wiki/theory/g1_tower/L3444_parameter_polynomial_suppliers.
Statement field: Put h=256/6561 and F(X)=sum_(k>=0)6^k(9X^(k^2+2k)+8X^(k^2+3k+1)).
For the reset tape d_j=4j+5+(j mod 2), g_j=1, its original bank satisfies
F(h)=-2187rho. For every D>=1 let L=floor(9D/5)+1, n=D+1,
C_L=17*6^floor(sqrt(L)), B=(2nC_L+1)^4 and K=nC_L B.
There exist integral P,Q of degree at most D with Q nonzero,
QF-P=O(X^L), coefficient supremum norms at most K, and
(P(h),Q(h)) nonzero. Their integer evaluations a=6561^D P(h),
b=9*6561^D Q(h) satisfy v2(a+243b rho)>=8L and
|a|+243|b|<2^12 K*6561^D. Thus the guaranteed precision minus
logarithmic height tends to infinity. Primitive division cannot reduce
this margin. No nonvanishing at rho is asserted.
Positive bounded coefficients and formal nonrationality do not remove
the exception: u_0=-2187, c_j=u_j mod 256 in {0,...,255},
u_(j+1)=6561(u_j-c_j)/256 define a nonrational integral series C(X)
with C(h)=-2187 in Q_2 and positive real value at h.
For this series, all parameter pairs of the same degrees and cancellation
order with coefficient norms at most 2^D satisfy P(h)+2187Q(h)=0
whenever D>20. This is an analytic control, not a Collatz tape.

Rendering notes:

* `F` is `fSeries`, the formal power series over ℤ with coefficient
  `fCoef n` (the sum over `k` of the two indicator terms; the two
  exponent sequences are disjoint, so at most one term is nonzero),
  and `h` is the rational `hPar`. `F(h)` in `ℚ_2` is the sum of
  `fCoef n * h^n`, stated as a `HasSum`, so convergence is part of the
  claim.
* The reset tape `d_j = 4j+5+(j mod 2)`, `g_j = 1` is the binary tape
  of claim L3435 with `b_j = j mod 2` (`resetBit`, `b_0 = 0`), and its
  original bank is `L3435.bank resetBit`. The symbol `ρ` is defined
  by the card's relation `f = -243 ρ` between the original bank `f` and
  `ρ`: `rho = -f/243`.
* `L, n, C_L, B, K` are the naturals `degL D`, `D + 1`, `cL D`,
  `boxB D`, `normK D` (natural division is the floor, `Nat.sqrt` the
  integer square root).
* "Integral `P, Q` of degree at most `D`" is `P Q : ℤ[X]` with
  `natDegree ≤ D`; "`Q` nonzero" is `Q ≠ 0`; "`QF - P = O(X^L)`" is
  `X^L ∣ Q F - P` in `ℤ⟦X⟧`; "coefficient supremum norms at most `K`"
  is the bound on every coefficient; "`(P(h), Q(h))` nonzero" is that
  `P(h) ≠ 0` or `Q(h) ≠ 0`, evaluated in `ℚ` by `aeval hPar`.
* `a, b` are integers with `a = 6561^D P(h)` and `b = 9 * 6561^D Q(h)`
  in `ℚ`. "`v2(x) ≥ k`" for `x ∈ ℚ_2` is `PrecAtLeast x k`: `x = 0` (the
  valuation is infinite) or `k ≤ Padic.valuation x`. The precision
  clause uses `x = a + 243 b ρ`, and the height bound is the strict
  integer inequality `|a| + 243 |b| < 2^12 K 6561^D`; all of these
  are fields of `IsSupplier`, so the existence clause is
  `∀ D ≥ 1, ∃ P Q a b, IsSupplier D P Q a b`.
* "The guaranteed precision minus logarithmic height tends to infinity"
  is read uniformly over all such pairs: for every real `M` there is
  `D₀` such that for all `D ≥ D₀` and every `IsSupplier D P Q a b`,
  `8L - log_2(|a| + 243|b|) ≥ M`. (The height of the pair is
  `|a| + 243|b|`, positive since the pair is nonzero.)
* "Primitive division cannot reduce this margin" is `PrimitiveMargin`
  for every supplier pair: if `g = gcd(a, b)` and `a = g a'`,
  `b = g b'`, the pair `(a', b')` has guaranteed precision `8L - v2(g)`
  (that is, `PrecAtLeast (a' + 243 b' ρ) (8L - v2 g)`), and its margin
  `(8L - v2 g) - log_2(|a'| + 243|b'|)` is at least `8L - log_2(|a| + 243|b|)`.
* The bounded-digit series is `digitSeries`, with `u_j = digitU j`,
  `c_j = digitC j = u_j mod 256` (the integer remainder, in
  `{0, ..., 255}`) and the exact integer division by `256`. "Nonrational"
  is formal: there are no `p, q ∈ ℚ[X]` with `q ≠ 0` and `q C = p` in
  `ℚ⟦X⟧`. `C(h) = -2187` in `ℚ_2` and the real positive value are
  `HasSum` statements, so convergence is part of the claim.
* The control quantifies over every `D > 20` and all `P, Q : ℤ[X]` of
  degree at most `D` with `X^L ∣ Q C - P` and every coefficient of
  absolute value at most `2^D`; the conclusion is the rational identity
  `P(h) + 2187 Q(h) = 0`.
-/
import Mathlib
import Collatz.G1Tower.L3435_BorderedBitBankPairs.Statement

namespace Collatz.L3444

open Polynomial

/-- `h = 256/6561`. -/
def hPar : ℚ :=
  256 / 6561

/-- The coefficient of `X^n` in `F(X) = ∑_(k≥0) 6^k (9 X^(k^2+2k) + 8 X^(k^2+3k+1))`. -/
def fCoef (n : ℕ) : ℤ :=
  ∑ k ∈ Finset.range (n + 1),
    ((if k ^ 2 + 2 * k = n then 9 * 6 ^ k else 0) +
      (if k ^ 2 + 3 * k + 1 = n then 8 * 6 ^ k else 0))

/-- The formal series `F(X)`. -/
def fSeries : PowerSeries ℤ :=
  PowerSeries.mk fCoef

/-- The bit `b_j = j mod 2` of the reset tape `d_j = 4j + 5 + (j mod 2)`. -/
def resetBit (j : ℕ) : ℕ :=
  j % 2

/-- `ρ`, defined by `f = -243 ρ` for the original bank `f` of the reset tape. -/
noncomputable def rho : ℚ_[2] :=
  -(L3435.bank resetBit) / 243

/-- `L = floor(9D/5) + 1`. -/
def degL (D : ℕ) : ℕ :=
  9 * D / 5 + 1

/-- `C_L = 17 * 6^floor(sqrt(L))`. -/
def cL (D : ℕ) : ℕ :=
  17 * 6 ^ Nat.sqrt (degL D)

/-- `B = (2 n C_L + 1)^4` with `n = D + 1`. -/
def boxB (D : ℕ) : ℕ :=
  (2 * (D + 1) * cL D + 1) ^ 4

/-- `K = n C_L B` with `n = D + 1`. -/
def normK (D : ℕ) : ℕ :=
  (D + 1) * cL D * boxB D

/-- "`v2(x) ≥ k`" in `ℚ_2`, with `x = 0` having infinite valuation. -/
def PrecAtLeast (x : ℚ_[2]) (k : ℤ) : Prop :=
  x = 0 ∨ k ≤ Padic.valuation x

/-- The parameter pair `(P, Q)` of degree at most `D` with its integer
evaluations `a, b`, and all the stated properties. -/
def IsSupplier (D : ℕ) (P Q : ℤ[X]) (a b : ℤ) : Prop :=
  P.natDegree ≤ D ∧ Q.natDegree ≤ D ∧ Q ≠ 0 ∧
  (PowerSeries.X : PowerSeries ℤ) ^ degL D ∣
    (Q : PowerSeries ℤ) * fSeries - (P : PowerSeries ℤ) ∧
  (∀ i, |P.coeff i| ≤ (normK D : ℤ) ∧ |Q.coeff i| ≤ (normK D : ℤ)) ∧
  (aeval hPar P ≠ 0 ∨ aeval hPar Q ≠ 0) ∧
  (a : ℚ) = 6561 ^ D * aeval hPar P ∧
  (b : ℚ) = 9 * 6561 ^ D * aeval hPar Q ∧
  PrecAtLeast ((a : ℚ_[2]) + 243 * b * rho) ((8 * degL D : ℕ) : ℤ) ∧
  |a| + 243 * |b| < 2 ^ 12 * (normK D : ℤ) * 6561 ^ D

/-- Primitive division cannot reduce the margin: dividing by `g = gcd(a, b)`
lowers the guaranteed precision by `v2(g)` and does not lower the margin. -/
def PrimitiveMargin (D : ℕ) (a b : ℤ) : Prop :=
  ∀ g a' b' : ℤ, g = Int.gcd a b → a = g * a' → b = g * b' →
    PrecAtLeast ((a' : ℚ_[2]) + 243 * b' * rho)
        ((8 * degL D : ℕ) - (padicValInt 2 g : ℤ)) ∧
      (8 * (degL D : ℝ)) - Real.logb 2 ((|a| + 243 * |b| : ℤ) : ℝ) ≤
        ((8 * (degL D : ℝ)) - (padicValInt 2 g : ℝ)) -
          Real.logb 2 ((|a'| + 243 * |b'| : ℤ) : ℝ)

/-- The digit sequence `u_0 = -2187`, `u_(j+1) = 6561 (u_j - c_j)/256`,
`c_j = u_j mod 256`. -/
def digitU : ℕ → ℤ
  | 0 => -2187
  | j + 1 => 6561 * (digitU j - digitU j % 256) / 256

/-- `c_j = u_j mod 256`. -/
def digitC (j : ℕ) : ℤ :=
  digitU j % 256

/-- The series `C(X) = ∑_j c_j X^j`. -/
def digitSeries : PowerSeries ℤ :=
  PowerSeries.mk digitC

/-- The bounded-digit control: `c_j ∈ {0, ..., 255}`, `C` is nonrational,
`C(h) = -2187` in `ℚ_2`, the real value at `h` is positive, and every
admissible parameter pair for `C` with norms at most `2^D` and `D > 20`
satisfies `P(h) + 2187 Q(h) = 0`. -/
def Control : Prop :=
  (∀ j, 0 ≤ digitC j ∧ digitC j ≤ 255) ∧
  (¬ ∃ p q : ℚ[X], q ≠ 0 ∧
    (q : PowerSeries ℚ) * PowerSeries.map (Int.castRingHom ℚ) digitSeries = (p : PowerSeries ℚ)) ∧
  HasSum (fun j => (digitC j : ℚ_[2]) * (hPar : ℚ_[2]) ^ j) (-2187) ∧
  (∃ v : ℝ, HasSum (fun j => (digitC j : ℝ) * (hPar : ℝ) ^ j) v ∧ 0 < v) ∧
  ∀ D : ℕ, 20 < D → ∀ P Q : ℤ[X], P.natDegree ≤ D → Q.natDegree ≤ D →
    (PowerSeries.X : PowerSeries ℤ) ^ degL D ∣
      (Q : PowerSeries ℤ) * digitSeries - (P : PowerSeries ℤ) →
    (∀ i, |P.coeff i| ≤ 2 ^ D ∧ |Q.coeff i| ≤ 2 ^ D) →
    aeval hPar P + 2187 * aeval hPar Q = 0

/-- The full claim: the reset-tape series evaluates to `-2187 ρ`; for every
`D ≥ 1` there is an admissible supplier pair; primitive division does not
reduce the margin; the margin tends to infinity; and the bounded-digit
control holds. -/
def statement : Prop :=
  HasSum (fun n => (fCoef n : ℚ_[2]) * (hPar : ℚ_[2]) ^ n) (-2187 * rho) ∧
  (∀ D : ℕ, 1 ≤ D → ∃ P Q : ℤ[X], ∃ a b : ℤ, IsSupplier D P Q a b) ∧
  (∀ D : ℕ, 1 ≤ D → ∀ P Q : ℤ[X], ∀ a b : ℤ, IsSupplier D P Q a b →
    PrimitiveMargin D a b) ∧
  (∀ M : ℝ, ∃ D₀ : ℕ, ∀ D : ℕ, D₀ ≤ D → ∀ P Q : ℤ[X], ∀ a b : ℤ,
    IsSupplier D P Q a b →
      M ≤ (8 * (degL D : ℝ)) - Real.logb 2 ((|a| + 243 * |b| : ℤ) : ℝ)) ∧
  Control

end Collatz.L3444
