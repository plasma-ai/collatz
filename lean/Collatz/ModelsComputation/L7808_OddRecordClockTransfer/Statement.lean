/-
Collatz/ModelsComputation/L7808_OddRecordClockTransfer/Statement.lean -- the
statement of claim L7808 (odd and record clock transfer).

Wiki claim: wiki/theory/models_computation/pair_trace/L7808_odd_record_clock_transfer.
Statement field: For the positive shortcut map, let h_x(y) be the full clock of the first
 hit of x from y, O_x(y) its odd count, R_x(y) its strict running-record
 count, and m_x(y) its maximum. Fix a=O or a=R. For each source let
 q_y(0)=1, q_y be nonnegative and nonincreasing, and q_y(j)->0.
 Then f_a(x)=x^(-2) sum_(y hits x) h_x(y)^2 q_y(a_x(y)) satisfies
 x^(-2)<=f_a(x)<=zeta(2), f_a(x)->0, and
 sum_y f_a(y)^(-1/4)/y^2<=zeta(3/2).
 At noncyclic x, z=Tx, set rho=1_(x odd) for a=O and
 rho=1_(z>m_x(y)) for a=R. Put
 d_a(x)=x^(-2) sum h_x(y)^2(q_y(a_x(y))-q_y(a_x(y)+rho)).
 Then f_a(z)=g(x)^2(f_a(x)-d_a(x))+B_a(x), where B_a is the
 contribution at z from sources never hitting x. Even edges have d_a=0.
 At odd noncyclic x, x^2 B_a(x)/g(x)^2>=16/27. If z is noncyclic,
 B_a(x)=z^(-2)+f_a(3x+1); this equality is not asserted for cyclic z.
 The Bellman inequality f_a(z)>=g(x)^8 f_a(x) is equivalent to
 x^2 d_a(x)<=x^2 B_a(x)/g(x)^2+(1-g(x)^6)x^2 f_a(x).
 For q_y(j)=2^y/(2^y+j), it holds at every noncyclic x<2^200000
 by an exact finite source-height certificate and analytic source bound.
 No global Bellman inequality is established.

Rendering notes:

* `T` is the corpus shortcut map `collatzT`. Sources `y` and points `x` are
  positive integers: sums over `y` run over `ℕ+`, and every statement about a
  point `x` carries `0 < x`. Casts to `ℝ` are inserted where a quotient or a
  power is taken.
* `h_x(y)` is `hitClock x y` of claim L7800 (the affine clock `3^O/2^tau` at
  the first hit, `0` when `x` is not hit), `g` and `c` are L7800's `g` and
  `stepFactor`, and `O_x(y)` is `oddCount y (firstHit x y)`.
* `m_x(y)` is `runMax y (firstHit x y)`, the maximum of `y, ..., x` along the
  path to the first hit of `x` (`x` included).
* The strict running-record count `R_x(y)` is `recordCount y (firstHit x y)`,
  the number of indices `1 ≤ i ≤ tau` with `T^i(y)` strictly larger than every
  earlier `T^j(y)`; the start `y` is not counted, so the self-source has
  age `0` for both clocks.
* "Fix `a = O` or `a = R`" is a quantifier over `Clock`; the age `a_x(y)` is
  `age a x y`, and `rho` is `rho a x y` (it depends on the source only for
  `a = R`).
* The schedules `q_y` are `q : ℕ → ℕ → ℝ` with `q y j = q_y(j)`, under
  `IsSchedule q`: for every positive `y`, `q_y(0) = 1`, `q_y ≥ 0`, `q_y`
  antitone and `q_y(j) → 0`.
* `f_a(x)` is `fPot q a x`, a quotient of the `tsum` over `y : ℕ+` of the
  summands `demand`; non-hitting sources have `h = 0` and contribute nothing.
  Since the `tsum` of a non-summable family is `0`, the finiteness of every
  sum used (`f_a`, `d_a`, `B_a`) is stated as `Summable`.
* `x^(-2) ≤ f_a(x) ≤ zeta(2)` is asserted for every positive `x`, with
  `zeta(2)` and `zeta(3/2)` the real parts of `riemannZeta` at the real
  points (real there); `f_a(x) → 0` is `Tendsto (fPot q a) atTop (nhds 0)`;
  `f_a(y)^(-1/4)` is a real power and `Summable` accompanies the bound of
  `sum_y f_a(y)^(-1/4)/y^2`.
* "Noncyclic" `x` is `Noncyclic x`: `T^k(x) ≠ x` for every `k ≥ 1`.
* `B_a(x)` is `bPot q a x`: `(Tx)^(-2)` times the sum of the `demand`
  summands at `z = Tx` over those sources `y` that never hit `x` (`outside`).
* The conjuncts about `d_a`, `B_a` and the Bellman inequality carry the
  hypothesis that `x` is noncyclic. The sentence "even edges have
  `d_a = 0`" is stated for even noncyclic `x`; the lower bound `16/27` and
  the formula `B_a(x) = z^(-2) + f_a(3x+1)` are for odd noncyclic `x` (the
  formula under the extra hypothesis that `z = Tx` is noncyclic; for even `x`
  the point `3x+1` is not the other predecessor of `z`).
* The Bellman inequality is `g x ^ 8 * fPot q a x ≤ fPot q a (T x)`; its
  displayed equivalent is the `↔` with the inequality in `x^2 d_a`,
  `x^2 B_a / g^2` and `(1 - g^6) x^2 f_a` form, for every schedule.
* The harmonic schedule is `harmonic y j = 2^y/(2^y + j)`; the final part
  asserts the Bellman inequality for it, for both clocks, at every noncyclic
  positive `x < 2^200000`. The justification (finite certificate and
  analytic bound) is the proof, not part of `statement`, and the closing
  sentence "No global Bellman inequality is established" is commentary.
-/
import Collatz.Core
import Collatz.ModelsComputation.L7800_FirstHitPotential.Statement
import Mathlib.NumberTheory.LSeries.RiemannZeta
import Mathlib.Analysis.SpecialFunctions.Pow.Real

namespace Collatz.L7808

open Filter Collatz.L7800

/-- `m`: the maximum of `y, T(y), ..., T^m(y)`. -/
def runMax (y m : ℕ) : ℕ :=
  (Finset.range (m + 1)).sup (fun i => collatzT^[i] y)

/-- `R`: the number of strict running records among `T(y), ..., T^m(y)`. -/
def recordCount (y m : ℕ) : ℕ :=
  ((Finset.Icc 1 m).filter (fun i => ∀ j < i, collatzT^[j] y < collatzT^[i] y)).card

/-- The two clocks: `O` (odd count) and `R` (strict running-record count). -/
inductive Clock
  | O
  | R

/-- The age `a_x(y)` of the first hit of `x` from `y`. -/
noncomputable def age : Clock → ℕ → ℕ → ℕ
  | Clock.O, x, y => oddCount y (firstHit x y)
  | Clock.R, x, y => recordCount y (firstHit x y)

/-- The increment `rho` of the age on the edge `x → Tx`. -/
noncomputable def rho : Clock → ℕ → ℕ → ℕ
  | Clock.O, x, _ => if x % 2 = 1 then 1 else 0
  | Clock.R, x, y => if runMax y (firstHit x y) < collatzT x then 1 else 0

/-- `x` lies on no cycle of `T`. -/
def Noncyclic (x : ℕ) : Prop :=
  ∀ k : ℕ, 0 < k → collatzT^[k] x ≠ x

/-- The hypotheses on a family of schedules `q_y`, for positive sources. -/
def IsSchedule (q : ℕ → ℕ → ℝ) : Prop :=
  ∀ y : ℕ, 0 < y → q y 0 = 1 ∧ (∀ j, 0 ≤ q y j) ∧ Antitone (q y) ∧
    Tendsto (q y) atTop (nhds 0)

/-- The summand `h_x(y)^2 q_y(a_x(y))` of `x^2 f_a(x)`. -/
noncomputable def demand (q : ℕ → ℕ → ℝ) (a : Clock) (x y : ℕ) : ℝ :=
  hitClock x y ^ 2 * q y (age a x y)

/-- The summand `h_x(y)^2 (q_y(a_x(y)) - q_y(a_x(y) + rho))` of `x^2 d_a(x)`. -/
noncomputable def paid (q : ℕ → ℕ → ℝ) (a : Clock) (x y : ℕ) : ℝ :=
  hitClock x y ^ 2 * (q y (age a x y) - q y (age a x y + rho a x y))

open scoped Classical in
/-- The summand at `z = Tx` of a source that never hits `x`. -/
noncomputable def outside (q : ℕ → ℕ → ℝ) (a : Clock) (x y : ℕ) : ℝ :=
  if ∃ m, collatzT^[m] y = x then 0 else demand q a (collatzT x) y

/-- `f_a(x) = x^(-2) sum_y h_x(y)^2 q_y(a_x(y))`. -/
noncomputable def fPot (q : ℕ → ℕ → ℝ) (a : Clock) (x : ℕ) : ℝ :=
  (∑' y : ℕ+, demand q a x (y : ℕ)) / (x : ℝ) ^ 2

/-- `d_a(x) = x^(-2) sum_y h_x(y)^2 (q_y(a_x(y)) - q_y(a_x(y) + rho))`. -/
noncomputable def dPot (q : ℕ → ℕ → ℝ) (a : Clock) (x : ℕ) : ℝ :=
  (∑' y : ℕ+, paid q a x (y : ℕ)) / (x : ℝ) ^ 2

/-- `B_a(x)`: the contribution at `z = Tx` from the sources never hitting `x`. -/
noncomputable def bPot (q : ℕ → ℕ → ℝ) (a : Clock) (x : ℕ) : ℝ :=
  (∑' y : ℕ+, outside q a x (y : ℕ)) / (collatzT x : ℝ) ^ 2

/-- The schedule `q_y(j) = 2^y / (2^y + j)`. -/
noncomputable def harmonic (y j : ℕ) : ℝ :=
  (2 : ℝ) ^ y / ((2 : ℝ) ^ y + j)

/-- The full claim: for every clock and every schedule family, the
coercivity bounds, the exact extension identity with its consequences, the
equivalent form of the Bellman inequality, and the Bellman inequality for the
harmonic schedule below `2^200000`. -/
def statement : Prop :=
  (∀ (a : Clock) (q : ℕ → ℕ → ℝ), IsSchedule q →
    (∀ x : ℕ, 0 < x →
      Summable (fun y : ℕ+ => demand q a x (y : ℕ)) ∧
      ((x : ℝ) ^ 2)⁻¹ ≤ fPot q a x ∧ fPot q a x ≤ (riemannZeta 2).re) ∧
    Tendsto (fPot q a) atTop (nhds 0) ∧
    Summable (fun y : ℕ+ => fPot q a (y : ℕ) ^ (-(1 / 4 : ℝ)) / ((y : ℕ) : ℝ) ^ 2) ∧
    ∑' y : ℕ+, fPot q a (y : ℕ) ^ (-(1 / 4 : ℝ)) / ((y : ℕ) : ℝ) ^ 2 ≤
      (riemannZeta (((3 / 2 : ℝ)) : ℂ)).re ∧
    (∀ x : ℕ, 0 < x → Noncyclic x →
      Summable (fun y : ℕ+ => paid q a x (y : ℕ)) ∧
      Summable (fun y : ℕ+ => outside q a x (y : ℕ)) ∧
      fPot q a (collatzT x) = g x ^ 2 * (fPot q a x - dPot q a x) + bPot q a x ∧
      (x % 2 = 0 → dPot q a x = 0) ∧
      (x % 2 = 1 →
        16 / 27 ≤ (x : ℝ) ^ 2 * bPot q a x / g x ^ 2 ∧
        (Noncyclic (collatzT x) →
          bPot q a x = ((collatzT x : ℝ) ^ 2)⁻¹ + fPot q a (3 * x + 1))) ∧
      (g x ^ 8 * fPot q a x ≤ fPot q a (collatzT x) ↔
        (x : ℝ) ^ 2 * dPot q a x ≤
          (x : ℝ) ^ 2 * bPot q a x / g x ^ 2 +
            (1 - g x ^ 6) * ((x : ℝ) ^ 2 * fPot q a x)))) ∧
  (∀ a : Clock, ∀ x : ℕ, 0 < x → Noncyclic x → x < 2 ^ 200000 →
    g x ^ 8 * fPot harmonic a x ≤ fPot harmonic a (collatzT x))

end Collatz.L7808
