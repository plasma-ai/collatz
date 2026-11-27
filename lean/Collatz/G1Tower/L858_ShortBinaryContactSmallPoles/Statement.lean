/-
Collatz/G1Tower/L858_ShortBinaryContactSmallPoles/Statement.lean -- the
statement of claim L858 (short binary contact with small poles).

Wiki claim: wiki/theory/g1_tower/L858_short_binary_contact_small_poles.
Statement field: Define b_0=1, b_1=2, b_2=4 and
b_j=2b_(j-1)+2b_(j-2) for j>=3.
For every integer m>=1 put h=2m+2,
u_h=sum_(j=1)^(h-2)(-1)^j b_j,
A_h(z)=1-sum_(i=1)^m 2^i z^(2i)-2^m z^(2m+1),
T_h=2^(3m+1), and
Q_h(z)=1+u_h z+sum_(j=2)^h (-1)^(j+1)2^(j-1)b_(h-j)z^j.
Then P_h=(A_h Q_h-T_h z^(2h-1))/(1-2z) is in Z[z],
deg P_h<=h-1, deg Q_h=h, P_h(0)=Q_h(0)=1,
and gcd(P_h,Q_h)=1. The first 2h Taylor coefficients of
P_h/Q_h have c_0=1 and adjacent ratios 2^epsilon_i for
the bit word (10)^m 0 1^(h-1) 0. The next ratio is
2+u_h>2, so this binary contact is maximal.
Q_h has exactly one negative real zero -r_h, with
0<r_h<min(1/4,2^(3-h)), and
(product_(Q_h(zeta)=0)|zeta|)^(1/h)=2^(-1+1/h),
with roots counted with multiplicity.

Rendering notes:

* The family is indexed by `m : ℕ` with `1 ≤ m`; `h m = 2m + 2`. The
  integers `b_j`, `u_h`, `T_h` are `b`, `u`, `T`; `A_h`, `Q_h` are the
  integer polynomials `A`, `Q`, written term by term as in the card.
* "P_h = (A_h Q_h - T_h z^(2h-1))/(1-2z) is in Z[z]" is the existence of
  `P : ℤ[X]` with `(1 - 2X) P = A_h Q_h - T_h X^(2h-1)`; since `ℤ[X]` is a
  domain and `1 - 2X ≠ 0`, such a `P` is unique, so every later clause is
  about the card's `P_h`.
* `deg P_h <= h-1` and `deg Q_h = h` use `Polynomial.degree`;
  `P_h(0) = Q_h(0) = 1` is evaluation at `0`.
* `gcd(P_h, Q_h) = 1` in `Z[z]` is `IsRelPrime P Q` in `ℤ[X]`: every common
  divisor is a unit (the gcd is defined up to the units `±1`).
* The Taylor coefficients `c_n` of `P_h/Q_h` are `taylorCoeff P Q n`, the
  coefficients of the formal power series `P · Q⁻¹` over `ℚ` (`Q(0) = 1`, so
  this is the Taylor expansion at `0`).
* The bit word is `bitWord m : List Bool` (`true` is the letter 1), of length
  `2h - 1`, so its ratios cover exactly the first `2h` coefficients
  `c_0, …, c_(2h-1)`. "Adjacent ratios 2^epsilon_i" is
  `c_(i+1) / c_i = 2 ^ epsilon_i` for each letter `epsilon_i` (as `0`/`1`);
  in `ℚ` this forces `c_i ≠ 0`.
* "The next ratio is 2+u_h>2" is `c_(2h) / c_(2h-1) = 2 + u_h` together
  with `2 < 2 + u_h`; "so this binary contact is maximal" is the
  interpretation of these two facts (the ratio is neither 1 nor 2) and adds
  no further clause.
* "Exactly one negative real zero -r_h" of `Q_h` (as a real polynomial) is
  `∃ r, 0 < r ∧ r < min (1/4) (2^(3-h)) ∧ ∀ x < 0, Q(x) = 0 ↔ x = -r`, with
  `2^(3-h)` an integer power of the real `2`.
* The product runs over the complex roots of `Q_h` counted with
  multiplicity (`Polynomial.roots`, a multiset), with `|zeta|` the complex
  norm; both `1/h` exponents are real powers.
-/
import Mathlib

namespace Collatz.L858

open Polynomial

/-- `b_0 = 1`, `b_1 = 2`, `b_2 = 4` and `b_j = 2 b_(j-1) + 2 b_(j-2)` for
`j ≥ 3`. -/
def b : ℕ → ℤ
  | 0 => 1
  | 1 => 2
  | 2 => 4
  | j + 3 => 2 * b (j + 2) + 2 * b (j + 1)

/-- `h = 2m + 2`. -/
def h (m : ℕ) : ℕ := 2 * m + 2

/-- `u_h = ∑_{j=1}^{h-2} (-1)^j b_j`. -/
def u (m : ℕ) : ℤ := ∑ j ∈ Finset.Icc 1 (h m - 2), (-1) ^ j * b j

/-- `A_h(z) = 1 - ∑_{i=1}^m 2^i z^(2i) - 2^m z^(2m+1)`. -/
noncomputable def A (m : ℕ) : ℤ[X] :=
  1 - ∑ i ∈ Finset.Icc 1 m, C ((2 : ℤ) ^ i) * X ^ (2 * i) - C ((2 : ℤ) ^ m) * X ^ (2 * m + 1)

/-- `T_h = 2^(3m+1)`. -/
def T (m : ℕ) : ℤ := 2 ^ (3 * m + 1)

/-- `Q_h(z) = 1 + u_h z + ∑_{j=2}^h (-1)^(j+1) 2^(j-1) b_(h-j) z^j`. -/
noncomputable def Q (m : ℕ) : ℤ[X] :=
  1 + C (u m) * X +
    ∑ j ∈ Finset.Icc 2 (h m), C ((-1) ^ (j + 1) * 2 ^ (j - 1) * b (h m - j)) * X ^ j

/-- The bit word `(10)^m 0 1^(h-1) 0`; `true` is the letter 1. -/
def bitWord (m : ℕ) : List Bool :=
  (List.replicate m [true, false]).flatten ++ [false] ++ List.replicate (h m - 1) true ++
    [false]

/-- The Taylor coefficient `c_n = [z^n] (P/Q)`: the `n`-th coefficient of the
formal power series `P · Q⁻¹` over `ℚ`. -/
noncomputable def taylorCoeff (P Q : ℤ[X]) (n : ℕ) : ℚ :=
  PowerSeries.coeff n
    ((P.map (Int.castRingHom ℚ) : PowerSeries ℚ) * (Q.map (Int.castRingHom ℚ) : PowerSeries ℚ)⁻¹)

/-- The full claim: for every `m ≥ 1`, with `h = 2m + 2`, the exact quotient
`P_h` exists in `ℤ[X]` with the stated degrees, constant terms and
coprimality; the first `2h` Taylor coefficients of `P_h/Q_h` follow the bit
word `(10)^m 0 1^(h-1) 0` and the next ratio is `2 + u_h > 2`; `Q_h` has
exactly one negative real zero `-r_h` with `0 < r_h < min(1/4, 2^(3-h))`; and
the geometric mean of the moduli of the complex roots of `Q_h` is
`2^(-1+1/h)`. -/
def statement : Prop :=
  ∀ m : ℕ, 1 ≤ m →
    ∃ P : ℤ[X],
      (1 - 2 * X) * P = A m * Q m - C (T m) * X ^ (2 * h m - 1) ∧
      P.degree ≤ ((h m - 1 : ℕ) : WithBot ℕ) ∧
      (Q m).degree = (h m : WithBot ℕ) ∧
      P.eval 0 = 1 ∧ (Q m).eval 0 = 1 ∧
      IsRelPrime P (Q m) ∧
      taylorCoeff P (Q m) 0 = 1 ∧
      (bitWord m).length = 2 * h m - 1 ∧
      (∀ (i : ℕ) (hi : i < (bitWord m).length),
        taylorCoeff P (Q m) (i + 1) / taylorCoeff P (Q m) i = 2 ^ ((bitWord m)[i]).toNat) ∧
      taylorCoeff P (Q m) (2 * h m) / taylorCoeff P (Q m) (2 * h m - 1) = 2 + (u m : ℚ) ∧
      (2 : ℚ) < 2 + (u m : ℚ) ∧
      (∃ r : ℝ, 0 < r ∧ r < min (1 / 4) ((2 : ℝ) ^ ((3 : ℤ) - h m)) ∧
        ∀ x : ℝ, x < 0 → (((Q m).map (Int.castRingHom ℝ)).eval x = 0 ↔ x = -r)) ∧
      (((Q m).map (Int.castRingHom ℂ)).roots.map (fun ζ => ‖ζ‖)).prod ^ ((1 : ℝ) / h m) =
        (2 : ℝ) ^ (-1 + (1 : ℝ) / h m)

end Collatz.L858
