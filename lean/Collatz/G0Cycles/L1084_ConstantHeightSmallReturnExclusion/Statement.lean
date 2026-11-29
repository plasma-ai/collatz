/-
Collatz/G0Cycles/L1084_ConstantHeightSmallReturnExclusion/Statement.lean
-- the statement of claim L1084 (constant-height small-return
exclusion).

Wiki claim: wiki/theory/g0_cycles/L1084_constant_height_small_return_exclusion.
Statement field: Let w=(e_0,...,e_(2t-1)) be a word of positive integers
of total 2a, with D=2^a-3^t>0. Define E_j=sum_(i<j)e_i and
rho(w)=sum_(j<2t)3^(2t-1-j)2^E_j, and suppose every
x_i=rho(rotation_i(w))/((2^a-3^t)(2^a+3^t)) is a positive integer.
Put h_i=sum_(j<t)e_(i+j)-a and suppose |h_i|=H>0 for every i.
Set b=3^v_3(2^H-1), c=(2^H-1)/b,
U_i=2^(-min(h_i,0))(x_i-2^h_i*x_(i+t)),
W_i=sign(h_i)*U_i/b.
Then at some height-sign change h_(i+1)=-h_i,
the output W_(i+1) is positive and 3W_(i+1)>=c.

Rendering notes:

* The word is `w : List ℕ` with `w.length = 2 * t`, every letter
  positive and `w.sum = 2 * a`, and `0 < t` as in claim L1069, whose
  vocabulary this module reuses (`Collatz.L1069.cx`, `halfExp`,
  `cycD`, `cycM`): `x_i` is `cx w a t i = rho_i / Delta` with
  `Delta = D M`, `D = cycD a t = 2^a - 3^t`, and `h_i` is
  `halfExp w a t i = (e_i + ... + e_(i+t-1)) - a`, both with cyclic
  indices `i : ℕ` read modulo `2t`. Every `∀ i` and the `∃ i` range
  over `i : ℕ`, which covers every phase of the cycle; `rho(w)` and
  `E_j` enter only through `x_i`.
* "with `D > 0`" is the hypothesis `0 < cycD a t`.
* "every `x_i` is a positive integer" is: for every `i`, `cx w a t i`
  equals an integer `n` with `0 < n`.
* `H` is a natural number with `0 < H`, and "`|h_i| = H` for every `i`"
  is `|halfExp w a t i| = H` in `ℤ` for every `i : ℕ`.
* `b` is the rational `hb H = 3^(padicValNat 3 (2^H - 1))`, the
  3-part of the positive integer `2^H - 1`, and `c` is the rational
  `hc H = (2^H - 1) / b` (an exact quotient; the prose's integer).
* `U_i` is `hU` and `W_i` is `hW`, both rational: `2^(-min(h_i,0))`
  and `2^h_i` are rational integer powers (`zpow`), and `sign(h_i)` is
  `Int.sign (halfExp w a t i)` cast to `ℚ`.
* "at some height-sign change `h_(i+1) = -h_i`, the output `W_(i+1)` is
  positive and `3 W_(i+1) >= c`" is
  `∃ i, halfExp (i+1) = -halfExp i ∧ 0 < W_(i+1) ∧ c ≤ 3 W_(i+1)`.
-/
import Mathlib
import Collatz.G0Cycles.L1069_HalfArcConductorSplit.Statement

namespace Collatz.L1084

/-- `b = 3^(v_3(2^H - 1))`. -/
def hb (H : ℕ) : ℚ :=
  3 ^ padicValNat 3 (2 ^ H - 1)

/-- `c = (2^H - 1) / b`. -/
def hc (H : ℕ) : ℚ :=
  ((2 : ℚ) ^ H - 1) / hb H

/-- `U_i = 2^(-min(h_i,0)) (x_i - 2^(h_i) x_(i+t))`. -/
def hU (w : List ℕ) (a t i : ℕ) : ℚ :=
  (2 : ℚ) ^ (-min (Collatz.L1069.halfExp w a t i) 0) *
    (Collatz.L1069.cx w a t i -
      (2 : ℚ) ^ Collatz.L1069.halfExp w a t i * Collatz.L1069.cx w a t (i + t))

/-- `W_i = sign(h_i) U_i / b`. -/
def hW (w : List ℕ) (a t H i : ℕ) : ℚ :=
  (Int.sign (Collatz.L1069.halfExp w a t i) : ℚ) * hU w a t i / hb H

/-- The full claim: for every word of `2t` positive letters of total
`2a` with `D > 0` whose rotations give positive integer values `x_i`
and whose half-word heights all have absolute value `H > 0`, some
height-sign change has a positive output `W` with `3 W >= c`. -/
def statement : Prop :=
  ∀ (t a : ℕ) (w : List ℕ), 0 < t → w.length = 2 * t → (∀ e ∈ w, 0 < e) →
    w.sum = 2 * a → 0 < Collatz.L1069.cycD a t →
    (∀ i : ℕ, ∃ n : ℤ, 0 < n ∧ Collatz.L1069.cx w a t i = n) →
    ∀ H : ℕ, 0 < H → (∀ i : ℕ, |Collatz.L1069.halfExp w a t i| = (H : ℤ)) →
      ∃ i : ℕ, Collatz.L1069.halfExp w a t (i + 1) = -Collatz.L1069.halfExp w a t i ∧
        0 < hW w a t H (i + 1) ∧ hc H ≤ 3 * hW w a t H (i + 1)

end Collatz.L1084
