/-
Collatz/G0Cycles/L2755_GeneralSiblingReduction/Statement.lean -- the
statement of claim L2755 (sibling reduction in every failure cell).

Wiki claim: wiki/theory/g0_cycles/shifted_gcd/L2755_general_sibling_reduction.
Statement field: Let delta>=2, B=2^delta, M=B-1 and odd 0<d<M. On
positive ordinary shifted integers with exact allowed rows
2^(1+delta k)V=3U+d*(B^k-1)/M, set s=2 for odd delta and s=3 for even
delta, and c=d*(B^s-1)/(3M). Then c is integral and U and B^s U-c have
the same successor, with their exact exponents differing by delta s. A
strict crossing (u,B^l u-a) with l>=s and a=c modulo B^s reduces to a
strict crossing (u,B^(l-s)u-(a-c)/B^s) with the same two successors and
necessarily l-s>0.

Rendering notes:

* Shifted integers are `ℤ`; `allowedRow δ d U k V` is the allowed row
  `2^(1+δk) V = 3U + d (B^k-1)/M` with exponent index `k ≥ 0`
  (physical exponent `1+δk`), the quotient `(B^k-1)/M` being the exact
  integer quotient. `V` is "a successor of `U` at exponent index `k`".
* "U and B^s U - c have the same successor, with exact exponents
  differing by delta s" is rendered as the two-way transfer of rows: for
  every `U > 0`, `B^s U - c > 0` and the rows of `B^s U - c` are exactly
  the rows of `U` with the index raised by `s` (so the same successors,
  and the physical exponents `1+δk` differ by `δ s`; no row of
  `B^s U - c` has index below `s`).
* `c` is `shiftC δ d`, integral division of `d (B^s-1)` by `3M`;
  "c is integral" is `3 M ∣ d (B^s-1)`, stated first.
* A strict crossing `(u, B^l u - a)` is `StrictCrossing δ d u l a`: both
  entries positive integers (`u > 0`, `B^l u - a > 0`), `l ≥ 1`, and
  `d (B^l-1)/(3M) < a < d (B^l-1)/(2M)` cleared of denominators.
* "a = c modulo B^s" with the reduced offset `(a-c)/B^s` is rendered by
  quantifying over the integer `a'` with `a = B^s a' + c`. "The same two
  successors" is that the unchanged entry `u` is the same and the
  second entry `B^l u - a` and the reduced entry `B^(l-s) u - a'` have
  the rows transferred as above; the reduced crossing is a
  `StrictCrossing` and `s < l` (that is, `l - s > 0`) is stated
  explicitly.
-/
import Mathlib.Algebra.Ring.Parity
import Mathlib.Algebra.Order.Ring.Int

namespace Collatz.L2755

/-- The row index shift `s`: 2 for odd `delta`, 3 for even `delta`. -/
def shiftS (δ : ℕ) : ℕ := if Odd δ then 2 else 3

/-- The shift constant `c = d (B^s-1)/(3M)` with `B = 2^δ`, `M = B-1`. -/
def shiftC (δ d : ℕ) : ℤ :=
  (d : ℤ) * (((2 : ℤ) ^ δ) ^ shiftS δ - 1) / (3 * ((2 : ℤ) ^ δ - 1))

/-- The exact allowed row `2^(1+δk) V = 3U + d (B^k-1)/M`. -/
def allowedRow (δ d : ℕ) (U : ℤ) (k : ℕ) (V : ℤ) : Prop :=
  (2 : ℤ) ^ (1 + δ * k) * V =
    3 * U + (d : ℤ) * ((((2 : ℤ) ^ δ) ^ k - 1) / ((2 : ℤ) ^ δ - 1))

/-- The strict crossing `(u, B^l u - a)` at level `l ≥ 1`. -/
def StrictCrossing (δ d : ℕ) (u : ℤ) (l : ℕ) (a : ℤ) : Prop :=
  0 < u ∧ 1 ≤ l ∧ 0 < ((2 : ℤ) ^ δ) ^ l * u - a ∧
    (d : ℤ) * (((2 : ℤ) ^ δ) ^ l - 1) < 3 * ((2 : ℤ) ^ δ - 1) * a ∧
    2 * ((2 : ℤ) ^ δ - 1) * a < (d : ℤ) * (((2 : ℤ) ^ δ) ^ l - 1)

def statement : Prop :=
  ∀ δ d : ℕ, 2 ≤ δ → Odd d → 0 < d → (d : ℤ) < (2 : ℤ) ^ δ - 1 →
    3 * ((2 : ℤ) ^ δ - 1) ∣ (d : ℤ) * (((2 : ℤ) ^ δ) ^ shiftS δ - 1) ∧
    (∀ U : ℤ, 0 < U →
      0 < ((2 : ℤ) ^ δ) ^ shiftS δ * U - shiftC δ d ∧
      ∀ (k : ℕ) (V : ℤ),
        allowedRow δ d (((2 : ℤ) ^ δ) ^ shiftS δ * U - shiftC δ d) k V ↔
          ∃ k₀ : ℕ, k = k₀ + shiftS δ ∧ allowedRow δ d U k₀ V) ∧
    ∀ (u : ℤ) (l : ℕ) (a a' : ℤ), shiftS δ ≤ l →
      a = ((2 : ℤ) ^ δ) ^ shiftS δ * a' + shiftC δ d →
      StrictCrossing δ d u l a →
        shiftS δ < l ∧ StrictCrossing δ d u (l - shiftS δ) a' ∧
        ∀ (k : ℕ) (V : ℤ),
          allowedRow δ d (((2 : ℤ) ^ δ) ^ l * u - a) k V ↔
            ∃ k₀ : ℕ, k = k₀ + shiftS δ ∧
              allowedRow δ d (((2 : ℤ) ^ δ) ^ (l - shiftS δ) * u - a') k₀ V

end Collatz.L2755
