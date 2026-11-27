/-
Collatz/ModelsComputation/L10427_IntegerEnergyConsumer/Statement.lean --
the statement of claim L10427 (integer energy consumer).

Wiki claim: wiki/theory/models_computation/pair_trace/L10427_integer_energy_consumer.
Statement field: Let T(x)=x/2 for even x and (3x+1)/2 for odd x. For one
positive integer m let o_n count the odd inputs before time n and put
x_n=T^n(m), lambda_n=3^{o_n}/2^n, theta_n=x_n/lambda_n and
h_n=lambda_n^{1/4}/theta_n. At every strict record n>=1,
h_n>=exp(-5/9)m^{-5/4}x_n^{1/9}.
Thus sup_n h_n<=C implies max_n x_n<=max(m,exp(5)C^9 m^{45/4}).
A bounded orbit has h_n tending to zero; hence bounded h is equivalent
to a bounded orbit. If the orbit is unbounded, then for every H>=1,
sum_{n=1}^H h_n^2 >= (2/3)exp(-10/9)3^{-5/18}m^{-5/2}H^{11/9}.
In particular h_n^2=o(n^{2/9}), or a zero lower limit of
H^{-11/9}sum_{n=1}^H h_n^2, excludes an unbounded orbit.
For 3 not dividing m, the constants exp(-5/9), exp(5), exp(-10/9)
improve to exp(-5/12), exp(15/4), exp(-5/6), respectively.

Rendering notes:

* `T` is the corpus shortcut map `collatzT`; `x_n` is
  `orbit m n = collatzT^[n] m`, and `o_n` is `oddCount m n`, the number
  of `j < n` with `x_j` odd ("odd inputs before time n").
* `lambda_n`, `theta_n` and `h_n` are the reals `lam m n`, `theta m n`
  and `energy m n`; the fractional powers are real powers (`rpow`) of
  positive reals.
* "Strict record n" is `IsStrictRecord m n`: `x_j < x_n` for every
  `j < n`; the record bound is asserted for every such `n ≥ 1`.
* "sup_n h_n <= C implies max_n x_n <= max(...)" is read for every real
  `C`: if `h_n ≤ C` for all `n`, then every `x_n` is at most the stated
  maximum (`C ^ 9` is a natural power).
* "Bounded orbit" is `BoundedOrbit m`: some natural `B` bounds every
  `x_n`; "unbounded" is its negation. "h_n tending to zero" is
  `Tendsto (energy m) atTop (𝓝 0)`, and "bounded h" is an upper bound
  `C` for every `h_n` (each `h_n` is positive).
* The occupation bound is asserted for every natural `H ≥ 1`, the sum
  over `n = 1, …, H` being `Finset.Icc 1 H`.
* "h_n^2 = o(n^{2/9})" is Mathlib's little-o along `atTop` on ℕ. "A zero
  lower limit of H^{-11/9} sum_{n=1}^H h_n^2" is stated as: for every
  `ε > 0`, the quantity is `< ε` for infinitely many `H`; for this
  nonnegative sequence that is exactly a zero lower limit (Mathlib's
  `Filter.liminf` on ℝ is not used, since it also returns 0 for a
  sequence tending to infinity). "Excludes an unbounded orbit" is: the
  premise implies `BoundedOrbit m`.
* The improved constants for `3 ∤ m` are stated as the same three
  assertions (record bound, sup bound, occupation bound) with
  `exp(-5/12)`, `exp(15/4)`, `exp(-5/6)` in place of `exp(-5/9)`,
  `exp(5)`, `exp(-10/9)`; the shared shapes are `recordBound`,
  `supBound` and `occupationBound`, each taking the constant's exponent.
-/
import Mathlib
import Collatz.Core

namespace Collatz.L10427

open Filter Topology

/-- `x_n = T^n(m)` for the shortcut map `T = collatzT`. -/
def orbit (m n : ℕ) : ℕ :=
  collatzT^[n] m

/-- `o_n`: the number of odd inputs `x_j` with `j < n`. -/
def oddCount (m n : ℕ) : ℕ :=
  ((Finset.range n).filter (fun j => orbit m j % 2 = 1)).card

/-- `lambda_n = 3^{o_n} / 2^n`. -/
noncomputable def lam (m n : ℕ) : ℝ :=
  (3 : ℝ) ^ oddCount m n / 2 ^ n

/-- `theta_n = x_n / lambda_n`. -/
noncomputable def theta (m n : ℕ) : ℝ :=
  (orbit m n : ℝ) / lam m n

/-- `h_n = lambda_n^{1/4} / theta_n`. -/
noncomputable def energy (m n : ℕ) : ℝ :=
  lam m n ^ ((1 : ℝ) / 4) / theta m n

/-- `n` is a strict record: `x_j < x_n` for every `j < n`. -/
def IsStrictRecord (m n : ℕ) : Prop :=
  ∀ j < n, orbit m j < orbit m n

/-- The orbit of `m` is bounded. -/
def BoundedOrbit (m : ℕ) : Prop :=
  ∃ B : ℕ, ∀ n, orbit m n ≤ B

/-- "At every strict record n>=1, h_n >= exp(c) m^{-5/4} x_n^{1/9}". -/
def recordBound (m : ℕ) (c : ℝ) : Prop :=
  ∀ n, 1 ≤ n → IsStrictRecord m n →
    Real.exp c * (m : ℝ) ^ (-(5 / 4 : ℝ)) * (orbit m n : ℝ) ^ ((1 : ℝ) / 9) ≤ energy m n

/-- "sup_n h_n <= C implies max_n x_n <= max(m, exp(c) C^9 m^{45/4})". -/
def supBound (m : ℕ) (c : ℝ) : Prop :=
  ∀ C : ℝ, (∀ n, energy m n ≤ C) →
    ∀ n, (orbit m n : ℝ) ≤ max (m : ℝ) (Real.exp c * C ^ 9 * (m : ℝ) ^ ((45 : ℝ) / 4))

/-- "If the orbit is unbounded, then for every H>=1,
sum_{n=1}^H h_n^2 >= (2/3) exp(c) 3^{-5/18} m^{-5/2} H^{11/9}". -/
def occupationBound (m : ℕ) (c : ℝ) : Prop :=
  ¬ BoundedOrbit m → ∀ H : ℕ, 1 ≤ H →
    (2 / 3 : ℝ) * Real.exp c * (3 : ℝ) ^ (-(5 / 18 : ℝ)) * (m : ℝ) ^ (-(5 / 2 : ℝ)) *
        (H : ℝ) ^ ((11 : ℝ) / 9) ≤
      ∑ n ∈ Finset.Icc 1 H, energy m n ^ 2

/-- The full claim, for every positive integer `m`: the record bound, the
sup bound, the bounded-orbit limit and equivalence, the occupation bound,
its two consumers, and the improved constants when `3 ∤ m`. -/
def statement : Prop :=
  ∀ m : ℕ, 0 < m →
    recordBound m (-5 / 9) ∧
    supBound m 5 ∧
    (BoundedOrbit m → Tendsto (energy m) atTop (𝓝 0)) ∧
    ((∃ C : ℝ, ∀ n, energy m n ≤ C) ↔ BoundedOrbit m) ∧
    occupationBound m (-10 / 9) ∧
    ((fun n => energy m n ^ 2) =o[atTop] (fun n : ℕ => (n : ℝ) ^ ((2 : ℝ) / 9)) →
      BoundedOrbit m) ∧
    ((∀ ε : ℝ, 0 < ε → ∃ᶠ H : ℕ in atTop,
        (H : ℝ) ^ (-(11 / 9 : ℝ)) * ∑ n ∈ Finset.Icc 1 H, energy m n ^ 2 < ε) →
      BoundedOrbit m) ∧
    (¬ 3 ∣ m → recordBound m (-5 / 12) ∧ supBound m (15 / 4) ∧ occupationBound m (-5 / 6))

end Collatz.L10427
