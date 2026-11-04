/-
Collatz/G1Tower/L760_ShiftedWrongSignControl/Statement.lean -- the
statement of claim L760 (shifted wrong-sign control).

Wiki claim: wiki/theory/g1_tower/L760_shifted_wrong_sign_control.
Statement field: Put d=1990028, a=3154117, D=3^d, x=2^a, q=x/D,
g=a-d, N=D-2^d,
P=1-8z+6z^2+14z^3+16z^4, and
Q=1-10z+24z^2-16z^3+16z^4-16z^5.
Then a=floor(d log_2 3)-2, 1/8<q<1/4, and
QH-P is divisible by z^9 for
H=1+2z+2z^2+2z^3+4z^4+8z^5+16z^6+32z^7+32z^8.
The polynomials are coprime, P(q)<0<Q(q), and
xi=-(N/D)P(q)/Q(q) is positive, is a unit at 3,
and satisfies 2^g xi+1=0 modulo 3^d in Z_(3).
Its reduced denominator is greater than one.
Thus wrong sign need not be accompanied by failure of the
preceding-run 3-adic congruence. This finite control is not
an integer realizer or a counterexample at the required
logarithmic-window contact scale.

Rendering notes:

* `d`, `a`, `D = 3^d`, `x = 2^a`, `g = a - d` and `N = D - 2^d` are
  natural numbers (no truncation: `a > d` and `2^d ≤ 3^d`); `q = x/D`
  is the rational `q`. `P`, `Q`, `H` are integer polynomials in `ℤ[X]`,
  and evaluation at `q` is `Polynomial.aeval q`, as in L759.
* `a = floor(d log_2 3) - 2` is the integer identity
  `(a : ℤ) = ⌊(d : ℝ) * Real.logb 2 3⌋ - 2`; `1/8 < q < 1/4` is in `ℚ`.
* "QH-P is divisible by z^9" is `X ^ 9 ∣ Q * H - P` in `ℤ[X]`.
* "The polynomials are coprime" is read for `P` and `Q`, as polynomials
  over `ℚ`: `IsCoprime` of their images in `ℚ[X]` (no common
  nonconstant factor). `P` and `Q` are also coprime in `ℤ[X]`
  (`u * P + v * Q = 1` with `u = -170004 + 552064X - 351976X^2 +
  343152X^3 - 402784X^4` and `v = 170005 - 212046X - 412068X^2 -
  402784X^3`); the field-coefficient reading is the weaker of the two.
* `xi = -(N/D) P(q)/Q(q)` is the rational `xi`. "Is a unit at 3" is
  `padicValRat 3 xi = 0`. "2^g xi + 1 = 0 modulo 3^d in Z_(3)" is
  `ZeroModThreePow d (2^g xi + 1)`: the rational is `0` or has 3-adic
  valuation at least `d`, i.e. it lies in `3^d Z_(3)`.
* "Its reduced denominator" is `xi.den`, the denominator of `xi` in
  lowest terms.
* The closing two sentences ("Thus wrong sign need not be accompanied by
  failure of the preceding-run 3-adic congruence. This finite control is
  not an integer realizer or a counterexample at the required
  logarithmic-window contact scale.") are interpretation of the parts
  above and carry no further mathematical content; their nonintegrality
  is the clause `1 < xi.den`.
-/
import Mathlib

namespace Collatz.L760

open Polynomial

/-- `d = 1990028`. -/
def d : ℕ := 1990028

/-- `a = 3154117`. -/
def a : ℕ := 3154117

/-- `D = 3^d`. -/
def D : ℕ := 3 ^ d

/-- `x = 2^a`. -/
def x : ℕ := 2 ^ a

/-- `q = x/D`. -/
def q : ℚ := (x : ℚ) / D

/-- `g = a - d`. -/
def g : ℕ := a - d

/-- `N = D - 2^d`. -/
def N : ℕ := D - 2 ^ d

/-- `P = 1 - 8z + 6z^2 + 14z^3 + 16z^4`. -/
noncomputable def P : ℤ[X] :=
  1 - 8 * X + 6 * X ^ 2 + 14 * X ^ 3 + 16 * X ^ 4

/-- `Q = 1 - 10z + 24z^2 - 16z^3 + 16z^4 - 16z^5`. -/
noncomputable def Q : ℤ[X] :=
  1 - 10 * X + 24 * X ^ 2 - 16 * X ^ 3 + 16 * X ^ 4 - 16 * X ^ 5

/-- `H = 1 + 2z + 2z^2 + 2z^3 + 4z^4 + 8z^5 + 16z^6 + 32z^7 + 32z^8`. -/
noncomputable def H : ℤ[X] :=
  1 + 2 * X + 2 * X ^ 2 + 2 * X ^ 3 + 4 * X ^ 4 + 8 * X ^ 5 + 16 * X ^ 6 +
    32 * X ^ 7 + 32 * X ^ 8

/-- `xi = -(N/D) P(q)/Q(q)`. -/
noncomputable def xi : ℚ :=
  -((N : ℚ) / D) * (aeval q P / aeval q Q)

/-- `r = 0` modulo `3^k` in `Z_(3)`: the rational `r` is `0` or has
3-adic valuation at least `k`. -/
def ZeroModThreePow (k : ℕ) (r : ℚ) : Prop :=
  r = 0 ∨ (k : ℤ) ≤ padicValRat 3 r

/-- The full claim: the floor identity for `a`, the bracket for `q`, the
order-nine contact `z^9 ∣ QH - P`, the coprimality of `P` and `Q`, the
wrong sign `P(q) < 0 < Q(q)`, and the positivity, 3-unit property,
preceding-run congruence and nonintegrality of `xi`. -/
def statement : Prop :=
  (a : ℤ) = ⌊(d : ℝ) * Real.logb 2 3⌋ - 2 ∧
    (1 / 8 : ℚ) < q ∧ q < 1 / 4 ∧
    X ^ 9 ∣ Q * H - P ∧
    IsCoprime (P.map (Int.castRingHom ℚ)) (Q.map (Int.castRingHom ℚ)) ∧
    aeval q P < 0 ∧ 0 < aeval q Q ∧
    0 < xi ∧ padicValRat 3 xi = 0 ∧
    ZeroModThreePow d ((2 : ℚ) ^ g * xi + 1) ∧
    1 < xi.den

end Collatz.L760
