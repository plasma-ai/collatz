/-
Collatz/G0Cycles/L2658_FixedBoundHalvingObstruction/Statement.lean -- the
statement of claim L2658 (fixed-bound halving obstruction).

Wiki claim: wiki/theory/g0_cycles/L2658_fixed_bound_halving_obstruction.
Statement field: For every pair of integers C>=0 and N>=1 there are L>=1,
positive integer lifts Z_0,...,Z_L with Z_0>N, and a schedule
v_0,...,v_(L-1) in {1,2}, such that nu_2(Z_i)<=2 and
2^v_i*Z_(i+1)=3Z_i+2^nu_2(Z_i). Their odd parts form one actual
positive ordinary Collatz orbit segment. There is no integer sequence
delta_0,...,delta_L with |delta_i|<=C for which
Y_i=(Z_i+delta_i)/2 are positive integers of valuation at most two
satisfying all the same-schedule ordinary cofactor rows. The source
segment is not required to be periodic or globally canonical.

Rendering notes:

* `C` and `N` are integers (`ℤ`) with `0 ≤ C` and `1 ≤ N`; `L` is a
  natural number with `1 ≤ L`.
* The lifts are `Z : ℕ → ℤ`, the schedule `v : ℕ → ℕ`, the corrections
  `δ : ℕ → ℤ` and the targets `Y : ℕ → ℤ`; only the indices `i ≤ L`
  (for `Z`, `δ`, `Y`) and `i < L` (for `v` and the rows) are
  constrained, which is the finite segment `Z_0, ..., Z_L`.
* `nu_2` is `nu2 = padicValInt 2`. "The ordinary cofactor row" with
  exponent `v` from `Z` to `Z'` is `cofactorRow v Z Z'`:
  `2 ^ v * Z' = 3 * Z + 2 ^ nu2 Z` in `ℤ`. The source rows are
  `cofactorRow (v i) (Z i) (Z (i + 1))` for `i < L`; "the same-schedule
  ordinary cofactor rows" of the targets are
  `cofactorRow (v i) (Y i) (Y (i + 1))` for `i < L`.
* "Their odd parts form one actual positive ordinary Collatz orbit
  segment" is read with the corpus Syracuse map: each odd part
  `oddPart (Z i).toNat` (`i ≤ L`) is odd, and
  `syracuse (oddPart (Z i).toNat) = oddPart (Z (i + 1)).toNat` for
  `i < L`. The lifts are positive, so `toNat` is the lift itself, and
  an odd natural number is positive.
* "`Y_i = (Z_i + delta_i)/2` are positive integers" is
  `2 * Y i = Z i + δ i` with `Y i : ℤ` and `0 < Y i`; "of valuation at
  most two" is `nu2 (Y i) ≤ 2`.
* The final sentence ("not required to be periodic or globally
  canonical") disclaims extra properties and adds no condition.
-/
import Mathlib
import Collatz.Core

namespace Collatz.L2658

/-- The 2-adic valuation `nu_2` of an integer. -/
def nu2 (n : ℤ) : ℕ :=
  padicValInt 2 n

/-- The ordinary cofactor row with exponent `v` from `Z` to `Z'`:
`2^v * Z' = 3 Z + 2^(nu_2(Z))`. -/
def cofactorRow (v : ℕ) (Z Z' : ℤ) : Prop :=
  2 ^ v * Z' = 3 * Z + 2 ^ nu2 Z

/-- The full claim: for every bound `C ≥ 0` and every `N ≥ 1` there is a
finite positive height-at-most-two cofactor segment starting above `N`,
with schedule in {1,2}, whose odd parts are a Syracuse orbit segment, and
for which no corrections `|δ_i| ≤ C` give halved targets satisfying the
same-schedule rows. -/
def statement : Prop :=
  ∀ C N : ℤ, 0 ≤ C → 1 ≤ N →
    ∃ L : ℕ, 1 ≤ L ∧ ∃ (Z : ℕ → ℤ) (v : ℕ → ℕ),
      N < Z 0 ∧
      (∀ i ≤ L, 0 < Z i ∧ nu2 (Z i) ≤ 2) ∧
      (∀ i < L, (v i = 1 ∨ v i = 2) ∧ cofactorRow (v i) (Z i) (Z (i + 1))) ∧
      (∀ i ≤ L, Odd (oddPart (Z i).toNat)) ∧
      (∀ i < L, syracuse (oddPart (Z i).toNat) = oddPart (Z (i + 1)).toNat) ∧
      ¬ ∃ (δ : ℕ → ℤ) (Y : ℕ → ℤ),
        (∀ i ≤ L, |δ i| ≤ C ∧ 2 * Y i = Z i + δ i ∧ 0 < Y i ∧ nu2 (Y i) ≤ 2) ∧
        (∀ i < L, cofactorRow (v i) (Y i) (Y (i + 1)))

end Collatz.L2658
