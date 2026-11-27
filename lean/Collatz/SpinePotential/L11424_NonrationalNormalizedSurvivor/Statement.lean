/-
Collatz/SpinePotential/L11424_NonrationalNormalizedSurvivor/Statement.lean --
the statement of claim L11424 (nonrational normalized survivor series).

Wiki claim: wiki/theory/spine_potential/paid_excursion/L11424_nonrational_normalized_survivor.
Statement field: For the positive-integer shortcut map T, with o_u the number of odd
values among T^0(m),...,T^(u-1)(m), let sigma(m) be the first u>=1
with 3^o_u/2^u<1, and sigma(m)=infinity when no such u exists.
Put X_n=T^(4n)(m), O_n=o_(4n),
16X_(n+1)=3^(O_(n+1)-O_n)X_n+b_n,
Y_n=X_n/3^O_n and g_n=b_n/3^O_(n+1).
If m is one fixed positive integer and sigma(m)=infinity, then
sum Y_n z^n and sum g_n z^n are nonrational over Q(z).

Rendering notes:

* The map is the corpus shortcut map `collatzT` on ℕ; the positive
  integers enter through the hypothesis `0 < m` (T maps positive
  integers to positive integers). "m is one fixed positive integer" is
  the universally quantified `m`.
* `o_u` is the corpus count `oddSteps m u`, the sum over `i < u` of the
  parities `T^i(m) mod 2`, which is the number of odd values among
  `T^0(m), …, T^(u-1)(m)`.
* `sigma(m)` is `sigma m : ℕ∞`: the least `u ≥ 1` with
  `3^(o_u) / 2^u < 1` (read in ℚ) when such a `u` exists, and `⊤`
  (infinity) otherwise.
* `X_n` is `blockX m n = T^(4n)(m)` and `O_n` is `blockO m n = o_(4n)`.
  The displayed identity defines `b_n`: `blockB m n` is the integer
  `16 X_(n+1) - 3^(O_(n+1)-O_n) X_n`. The exponent is the natural-number
  difference `O_(n+1) - O_n`, which is the true difference since `o_u`
  is nondecreasing in `u`.
* `Y_n` (`seriesY`) and `g_n` (`seriesG`) are rationals, and
  `sum Y_n z^n`, `sum g_n z^n` are the formal power series
  `PowerSeries.mk` over ℚ.
* A formal power series `F` over ℚ is rational over `Q(z)`
  (`IsRationalSeries`) when `Q F = P` for polynomials `P, Q` over ℚ
  with `Q ≠ 0`, that is, when `F` equals the rational function `P/Q`
  in the field of formal Laurent series; "nonrational" is the negation.
-/
import Mathlib.RingTheory.PowerSeries.Basic
import Mathlib.Algebra.Polynomial.Basic
import Mathlib.Data.ENat.Basic
import Collatz.Core

namespace Collatz.L11424

/-- `sigma(m)`: the least `u ≥ 1` with `3^(o_u) / 2^u < 1`, and
infinity when no such `u` exists. -/
noncomputable def sigma (m : ℕ) : ℕ∞ := by
  classical
  exact if h : ∃ u : ℕ, 1 ≤ u ∧ (3 : ℚ) ^ oddSteps m u / 2 ^ u < 1 then
    ((Nat.find h : ℕ) : ℕ∞) else ⊤

/-- `X_n = T^(4n)(m)`. -/
def blockX (m n : ℕ) : ℕ :=
  collatzT^[4 * n] m

/-- `O_n = o_(4n)`. -/
def blockO (m n : ℕ) : ℕ :=
  oddSteps m (4 * n)

/-- `b_n`, defined by `16 X_(n+1) = 3^(O_(n+1)-O_n) X_n + b_n`. -/
def blockB (m n : ℕ) : ℤ :=
  16 * (blockX m (n + 1) : ℤ) - 3 ^ (blockO m (n + 1) - blockO m n) * (blockX m n : ℤ)

/-- `Y_n = X_n / 3^(O_n)`. -/
def seriesY (m n : ℕ) : ℚ :=
  (blockX m n : ℚ) / 3 ^ blockO m n

/-- `g_n = b_n / 3^(O_(n+1))`. -/
def seriesG (m n : ℕ) : ℚ :=
  (blockB m n : ℚ) / 3 ^ blockO m (n + 1)

/-- A formal power series over ℚ is rational over `Q(z)` when it equals
`P/Q` for polynomials `P, Q` with `Q ≠ 0`. -/
def IsRationalSeries (F : PowerSeries ℚ) : Prop :=
  ∃ P Q : Polynomial ℚ, Q ≠ 0 ∧ (Q : PowerSeries ℚ) * F = (P : PowerSeries ℚ)

/-- The full claim: for a positive integer `m` with `sigma(m) = ∞`, the
normalized state series `∑ Y_n z^n` and carry series `∑ g_n z^n` are
both nonrational over `Q(z)`. -/
def statement : Prop :=
  ∀ m : ℕ, 0 < m → sigma m = ⊤ →
    ¬ IsRationalSeries (PowerSeries.mk (seriesY m)) ∧
      ¬ IsRationalSeries (PowerSeries.mk (seriesG m))

end Collatz.L11424
