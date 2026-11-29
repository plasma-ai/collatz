/-
Collatz/ModelsComputation/L7600_ExpandingPeriodicLocalOrder/Statement.lean
-- the statement of claim L7600 (expanding periodic points obstruct
locally numerical Collatz orders).

Wiki claim: wiki/theory/models_computation/L7600_expanding_periodic_local_order.
Statement field: Let T(n)=n/2 for even n and T(n)=(3n+1)/2 for odd n, and let R be a
transitive relation on the positive integers with R(n,T(n)) for every
n>1. For a parity word w of length L with k odd steps and 3^k>2^L,
write its affine iterate as F(x)=(3^k*x+C)/2^L and put
rho=C/(2^L-3^k) in Z_2. For every h>=0 there exist positive integers
x<y with x congruent to y congruent to rho modulo 2^h and R(x,y).
The set of such expanding periodic points rho is dense in Z_2.
Consequently R cannot be locally numerical at any of these points,
where locally numerical means that some such residue neighbourhood
contains no accepted pair x<y.

Rendering notes:

* `R : ℕ → ℕ → Prop` with transitivity required only on positive
  integers (`IsPosTrans`) and `R n (T n)` for `n > 1`; the conclusions
  only mention positive integers, so this is the relation on the
  positive integers. `T` is `collatzT`.
* A parity word is `w : List Bool` (`true` is an odd step, listed in
  order of application); `k` is `w.count true`, `L` is `w.length`, and
  the word is expanding when `2 ^ L < 3 ^ k`.
* The affine iterate is the composite `affIter w` of the rational
  affine maps `x ↦ x / 2` and `x ↦ (3 x + 1) / 2`; "write it as
  `(3^k x + C) / 2^L`" is the existence of a natural number `C` with
  `affIter w x = (3 ^ k * x + C) / 2 ^ L` for every rational `x`
  (`C` is then unique, and is nonnegative).
* `rho = C / (2^L - 3^k)` in `ℤ_[2]` (the denominator is an odd
  integer, hence a unit) is rendered as the unique solution of
  `(2^L - 3^k) * rho = C` (`IsRho w rho`); the points `rho` are the
  elements of `expandingPoints`.
* "x congruent to rho modulo 2^h" is `(2 : ℤ_[2]) ^ h ∣ x - rho`
  (`Cong`), for `x` cast from `ℕ`; the pair `x < y` consists of
  positive naturals.
* "Dense in Z_2" is `Dense` for the topology of `ℤ_[2]`.
* "Locally numerical at rho" is `LocallyNumerical R rho`: for some
  `h`, no positive naturals `x < y` that are both congruent to `rho`
  modulo `2 ^ h` have `R x y`; the conclusion is that this fails at
  every point of `expandingPoints`.
-/
import Mathlib
import Collatz.Core

namespace Collatz.L7600

/-- Transitivity of `R` on the positive integers. -/
def IsPosTrans (R : ℕ → ℕ → Prop) : Prop :=
  ∀ a b c : ℕ, 0 < a → 0 < b → 0 < c → R a b → R b c → R a c

/-- One step of the affine iterate: `x ↦ (3 x + 1) / 2` for an odd step
(`true`) and `x ↦ x / 2` for an even one. -/
def affStep (b : Bool) (x : ℚ) : ℚ :=
  if b then (3 * x + 1) / 2 else x / 2

/-- The affine iterate of a parity word, the steps applied in list
order. -/
def affIter : List Bool → ℚ → ℚ
  | [], x => x
  | b :: w, x => affIter w (affStep b x)

/-- `rho` is the 2-adic point `C / (2^L - 3^k)` of the word `w`, where
`C` is the constant of the affine iterate of `w`. -/
def IsRho (w : List Bool) (rho : ℤ_[2]) : Prop :=
  ∃ C : ℕ, (∀ x : ℚ, affIter w x = (3 ^ w.count true * x + C) / 2 ^ w.length) ∧
    (((2 : ℤ) ^ w.length - 3 ^ w.count true : ℤ) : ℤ_[2]) * rho = (C : ℤ_[2])

/-- The expanding periodic points: the `rho` of the words with
`3 ^ k > 2 ^ L`. -/
def expandingPoints : Set ℤ_[2] :=
  {rho | ∃ w : List Bool, 2 ^ w.length < 3 ^ w.count true ∧ IsRho w rho}

/-- A natural number is congruent to a 2-adic integer modulo `2 ^ h`. -/
def Cong (h : ℕ) (x : ℕ) (rho : ℤ_[2]) : Prop :=
  (2 : ℤ_[2]) ^ h ∣ (x : ℤ_[2]) - rho

/-- `R` is locally numerical at `rho`: some residue neighbourhood
contains no accepted pair `x < y` of positive integers. -/
def LocallyNumerical (R : ℕ → ℕ → Prop) (rho : ℤ_[2]) : Prop :=
  ∃ h : ℕ, ∀ x y : ℕ, 0 < x → x < y → Cong h x rho → Cong h y rho → ¬ R x y

/-- The statement of claim L7600. -/
def statement : Prop :=
  ∀ R : ℕ → ℕ → Prop, IsPosTrans R → (∀ n : ℕ, 1 < n → R n (collatzT n)) →
    (∀ (w : List Bool) (rho : ℤ_[2]), 2 ^ w.length < 3 ^ w.count true → IsRho w rho →
      ∀ h : ℕ, ∃ x y : ℕ, 0 < x ∧ x < y ∧ Cong h x rho ∧ Cong h y rho ∧ R x y) ∧
    Dense expandingPoints ∧
    (∀ rho ∈ expandingPoints, ¬ LocallyNumerical R rho)

end Collatz.L7600
