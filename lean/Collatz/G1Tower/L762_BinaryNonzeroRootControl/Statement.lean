/-
Collatz/G1Tower/L762_BinaryNonzeroRootControl/Statement.lean -- the
statement of claim L762 (binary nonzero root control).

Wiki claim: wiki/theory/g1_tower/L762_binary_nonzero_root_control.
Statement field: For 0<=i<63 let b_i be 1 when i modulo 24 is less than 11
and 0 otherwise, except that b_32=0. Put c_0=1,
c_(i+1)=2^b_i c_i, and H=sum_(i<64)c_i z^i.
The rational row space of pairs (P,Q) of degrees at most
(31,32) with QH-P divisible by z^64 is one-dimensional.
Let (P,Q) be its primitive integer row with Q(0)>0.
Then deg P=31, deg Q=32, the pair has coefficient height
between 2^116 and 2^117, Q(0)=4 modulo 17, and the monic
gcd of P and Q over F_17 is z+5. The resultant is nonzero
and has 17-adic valuation one. At d=21, a=31, D=3^d,
x=2^a, q=x/D, one has a=floor(d log_2 3)-2 and
q=12 modulo 17. After factors 2 and 3 are removed, the
gcd of the homogeneous evaluations D^31 P(q), D^32 Q(q)
is exactly 17. Consequently any integer polynomial identity
UP+VQ=m z^s with m nonzero and s>=0 has 17 dividing m.
This is a finite short-contact control, not a lower bound
exceeding the logarithmic-window correction price.

Rendering notes:

* `b_i` is `bit i` and `c_i` is the integer `coef i`; `bit` is read
  for every `i`, but only `i < 63` enters `c_0, ..., c_63`. `H` is the
  rational polynomial `H`.
* "Pairs (P,Q) of degrees at most (31,32) with QH-P divisible by z^64"
  is `IsContactRow P Q` on `ℚ[X] × ℚ[X]`: `degree P ≤ 31`,
  `degree Q ≤ 32` and `X ^ 64 ∣ Q * H - P` in `ℚ[X]`. "The rational row
  space ... is one-dimensional" is that the `ℚ`-span of these pairs has
  `Module.finrank` one.
* "Its primitive integer row with Q(0)>0" is a pair `(P, Q)` of integer
  polynomials whose images in `ℚ[X]` form a contact row, whose
  coefficients have no common non-unit integer divisor (`IsPrimitiveRow`)
  and with `0 < Q.coeff 0`. The statement asserts that such a pair exists
  and is unique, and states every further property for it.
* `deg P = 31` and `deg Q = 32` are `Polynomial.degree`. The coefficient
  height `height P Q` is the largest absolute value of a coefficient of
  `P` or `Q`; "between 2^116 and 2^117" is read strictly.
* "Q(0)=4 modulo 17" is `(Q.coeff 0 : ZMod 17) = 4`. "The monic gcd of
  P and Q over F_17" is Mathlib's normalized `gcd` in `(ZMod 17)[X]`
  (normalized means monic for nonzero polynomials over a field) of the
  reductions `P.map (Int.castRingHom (ZMod 17))`, `Q.map ...`, and
  `z + 5` is `X + C 5`.
* "The resultant" is `Polynomial.resultant P Q` over `ℤ`, at the default
  sizes `natDegree P`, `natDegree Q`; its 17-adic valuation is
  `padicValInt 17`.
* `d`, `a`, `D = 3^d`, `x = 2^a` are natural numbers and `q = x/D` is the
  rational `q`, as in L760. `a = floor(d log_2 3) - 2` is the integer
  identity `(a : ℤ) = ⌊(d : ℝ) * Real.logb 2 3⌋ - 2`. "q = 12 modulo 17"
  is read in `Z_(17)`: the reduced denominator `q.den` is a unit modulo 17
  and `q.num = 12 q.den` in `ZMod 17`.
* `P(q)` is `aeval q P`. "The gcd of the homogeneous evaluations
  D^31 P(q), D^32 Q(q)" is `Int.gcd` of the integers `ph`, `qh` equal to
  these two rationals (their existence, i.e. integrality, is part of the
  claim). "After factors 2 and 3 are removed" is `stripTwoThree`, which
  divides out `2 ^ n.factorization 2` and `3 ^ n.factorization 3`.
* The consequence is stated for all `U V : ℤ[X]`, `m : ℤ` with `m ≠ 0`
  and `s : ℕ` with `U * P + V * Q = C m * X ^ s`.
* The closing sentence ("This is a finite short-contact control, not a
  lower bound exceeding the logarithmic-window correction price.") is a
  disclaimer about the scope of the parts above and carries no further
  mathematical content.
-/
import Mathlib

/-- `F_17 = ZMod 17` is a field. -/
instance instFactPrimeSeventeenL762 : Fact (Nat.Prime 17) := ⟨by norm_num⟩

namespace Collatz.L762

open Polynomial

/-- `b_i`: 1 when `i` modulo 24 is less than 11 and 0 otherwise, except
that `b_32 = 0`. -/
def bit (i : ℕ) : ℕ :=
  if i = 32 then 0 else if i % 24 < 11 then 1 else 0

/-- `c_0 = 1`, `c_(i+1) = 2^(b_i) c_i`. -/
def coef : ℕ → ℤ
  | 0 => 1
  | i + 1 => 2 ^ bit i * coef i

/-- `H = sum_(i<64) c_i z^i`. -/
noncomputable def H : ℚ[X] :=
  ∑ i ∈ Finset.range 64, C (coef i : ℚ) * X ^ i

/-- A pair `(P, Q)` of degrees at most `(31, 32)` with `QH - P`
divisible by `z^64`. -/
def IsContactRow (P Q : ℚ[X]) : Prop :=
  P.degree ≤ 31 ∧ Q.degree ≤ 32 ∧ X ^ 64 ∣ Q * H - P

/-- A primitive integer row: integer polynomials whose rational images
form a contact row and whose coefficients have no common non-unit
divisor. -/
def IsPrimitiveRow (P Q : ℤ[X]) : Prop :=
  IsContactRow (P.map (Int.castRingHom ℚ)) (Q.map (Int.castRingHom ℚ)) ∧
    ∀ k : ℤ, (∀ i, k ∣ P.coeff i) → (∀ i, k ∣ Q.coeff i) → IsUnit k

/-- The coefficient height of the pair: the largest absolute value of a
coefficient of `P` or `Q`. -/
def height (P Q : ℤ[X]) : ℕ :=
  max (P.support.sup fun i => (P.coeff i).natAbs) (Q.support.sup fun i => (Q.coeff i).natAbs)

/-- `d = 21`. -/
def d : ℕ := 21

/-- `a = 31`. -/
def a : ℕ := 31

/-- `D = 3^d`. -/
def D : ℕ := 3 ^ d

/-- `x = 2^a`. -/
def x : ℕ := 2 ^ a

/-- `q = x/D`. -/
def q : ℚ := (x : ℚ) / D

/-- A natural number with all factors 2 and 3 removed. -/
def stripTwoThree (n : ℕ) : ℕ :=
  n / 2 ^ n.factorization 2 / 3 ^ n.factorization 3

/-- "The rational row space of pairs (P,Q) of degrees at most (31,32)
with QH-P divisible by z^64 is one-dimensional." -/
def rowSpaceLine : Prop :=
  Module.finrank ℚ (Submodule.span ℚ {v : ℚ[X] × ℚ[X] | IsContactRow v.1 v.2}) = 1

/-- The properties of the primitive row: degrees, height, `Q(0)` modulo
17, the monic gcd over `F_17`, and the resultant. -/
def rowFacts (P Q : ℤ[X]) : Prop :=
  P.degree = 31 ∧ Q.degree = 32 ∧
    2 ^ 116 < height P Q ∧ height P Q < 2 ^ 117 ∧
    (Q.coeff 0 : ZMod 17) = 4 ∧
    gcd (P.map (Int.castRingHom (ZMod 17))) (Q.map (Int.castRingHom (ZMod 17))) = X + C 5 ∧
    resultant P Q ≠ 0 ∧ padicValInt 17 (resultant P Q) = 1

/-- "At d=21, a=31, D=3^d, x=2^a, q=x/D, one has a=floor(d log_2 3)-2
and q=12 modulo 17." -/
def plateauPoint : Prop :=
  (a : ℤ) = ⌊(d : ℝ) * Real.logb 2 3⌋ - 2 ∧
    (q.den : ZMod 17) ≠ 0 ∧ (q.num : ZMod 17) = 12 * (q.den : ZMod 17)

/-- "After factors 2 and 3 are removed, the gcd of the homogeneous
evaluations D^31 P(q), D^32 Q(q) is exactly 17." -/
def evaluatedGcd (P Q : ℤ[X]) : Prop :=
  ∃ ph qh : ℤ, (ph : ℚ) = (D : ℚ) ^ 31 * aeval q P ∧ (qh : ℚ) = (D : ℚ) ^ 32 * aeval q Q ∧
    stripTwoThree (Int.gcd ph qh) = 17

/-- "Any integer polynomial identity UP+VQ=m z^s with m nonzero and
s>=0 has 17 dividing m." -/
def certificateFactor (P Q : ℤ[X]) : Prop :=
  ∀ (U V : ℤ[X]) (m : ℤ) (s : ℕ), m ≠ 0 → U * P + V * Q = C m * X ^ s → (17 : ℤ) ∣ m

/-- The full claim: the row space is a line; its primitive integer row
with `Q(0) > 0` exists, is unique, and has the stated degrees, height,
residue, modular gcd and resultant; the plateau point hits the root
`12 = -5` modulo 17 with evaluated gcd 17 away from 2 and 3; and every
integer certificate `UP + VQ = m z^s` has `17 ∣ m`. -/
def statement : Prop :=
  rowSpaceLine ∧
    ∃ P Q : ℤ[X], IsPrimitiveRow P Q ∧ 0 < Q.coeff 0 ∧
      (∀ P' Q' : ℤ[X], IsPrimitiveRow P' Q' → 0 < Q'.coeff 0 → P' = P ∧ Q' = Q) ∧
      rowFacts P Q ∧ plateauPoint ∧ evaluatedGcd P Q ∧ certificateFactor P Q

end Collatz.L762
