/-
Collatz/ModelsComputation/L12437_InversePriceMeasure/Statement.lean -- the
statement of claim L12437 (a squared-price bound for inverse ternary
cylinders).

Wiki claim: wiki/theory/models_computation/source_elimination/L12437_inverse_price_measure.
Statement field: Let E(H)=2H-1 and O(H)=2H/3, the latter admitted only when
H is divisible by 3. On Haar-uniform H in Z_3, for every real K>=1
the set admitting some finite native inverse word W of length l and
b odd divisions with 2^l/3^b<1/K has measure at most K^-2.

Rendering notes:

* `ℤ_[3]` is Mathlib's ring of 3-adic integers. "Haar-uniform" is a
  measure `μ` on the Borel sets of `ℤ_[3]` that is an additive Haar
  measure and a probability measure (it is unique); the statement
  quantifies over every such `μ`, with the Borel structure an arbitrary
  `MeasurableSpace` that is a `BorelSpace`.
* The letters are `Letter.E` and `Letter.O`. `Step E H H'` is
  `H' = 2H - 1`; `Step O H H'` is "H is divisible by 3, `H = 3k`, and
  `H' = 2H/3 = 2k`". A word `W` is applied to `H` front letter first,
  and `Run W H H'` says every step is admitted and ends at `H'`;
  "the set admitting some word" is `{H | ∃ W, ... ∃ H', Run W H H'}`.
  The family of words is closed under reversal, so reading the word
  back to front gives the same set once the length and odd-division
  count are the same.
* The length `l` is `W.length` and the number `b` of odd divisions is
  the number of `O` letters, `W.count Letter.O`; the size condition
  `2^l/3^b < 1/K` is on reals.
* The bound `K^-2` is `ENNReal.ofReal (K ^ 2)⁻¹`; the quantifier
  `∀ K, 1 ≤ K` is over reals.
-/
import Mathlib.NumberTheory.Padics.RingHoms
import Mathlib.MeasureTheory.Group.Measure

open MeasureTheory

namespace Collatz.L12437

/-- The two inverse letters: `E` (always admitted) and `O` (admitted only
when the current value is divisible by 3). -/
inductive Letter : Type
  | E
  | O
  deriving DecidableEq

/-- One native inverse step on 3-adic integers: `E(H) = 2H - 1`, and
`O(H) = 2H/3` admitted only when `H = 3k`, giving `2k`. -/
def Step : Letter → ℤ_[3] → ℤ_[3] → Prop
  | Letter.E, H, H' => H' = 2 * H - 1
  | Letter.O, H, H' => ∃ k : ℤ_[3], H = 3 * k ∧ H' = 2 * k

/-- `Run W H H'`: the word `W` is admitted at `H`, applied front letter
first, and ends at `H'`. -/
inductive Run : List Letter → ℤ_[3] → ℤ_[3] → Prop
  | nil (H : ℤ_[3]) : Run [] H H
  | cons (a : Letter) (W : List Letter) (H H' H'' : ℤ_[3]) :
      Step a H H' → Run W H' H'' → Run (a :: W) H H''

/-- Claim L12437: for every Haar probability measure on `ℤ_[3]` and every
real `K ≥ 1`, the set of `H` admitting a finite native inverse word of
length `l` with `b` odd divisions and `2^l/3^b < 1/K` has measure at most
`K^-2`. -/
def statement : Prop :=
  ∀ (_m : MeasurableSpace ℤ_[3]) [BorelSpace ℤ_[3]] (μ : Measure ℤ_[3]),
    μ.IsAddHaarMeasure → IsProbabilityMeasure μ →
    ∀ K : ℝ, 1 ≤ K →
      μ {H : ℤ_[3] | ∃ W : List Letter,
          (2 : ℝ) ^ W.length / 3 ^ (W.count Letter.O) < 1 / K ∧
            ∃ H' : ℤ_[3], Run W H H'} ≤
        ENNReal.ofReal ((K ^ 2)⁻¹)

end Collatz.L12437
