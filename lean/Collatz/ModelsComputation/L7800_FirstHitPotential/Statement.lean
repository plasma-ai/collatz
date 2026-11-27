/-
Collatz/ModelsComputation/L7800_FirstHitPotential/Statement.lean -- the
statement of claim L7800 (first-hit potential).

Wiki claim: wiki/theory/models_computation/pair_trace/L7800_first_hit_potential.
Statement field: For the positive shortcut Collatz map T, let tau_x(y), the first hit
 of x from y, be the least m>=0 with T^m(y)=x, let O_x(y) be the number
 of odd inputs among y,...,T^(tau_x(y)-1)(y), and let
 h_x(y)=3^(O_x(y))/2^(tau_x(y)) be its affine clock, or h_x(y)=0 if
 there is no hit.
 For 1<p<=2, F_p(x)=sum_y h_x(y)^p and f_p(x)=F_p(x)/x^p are finite,
 1<=F_p(x)<=zeta(p)x^p, and f_p(Tx)>=g(x)^p f_p(x), where
 g(x)=c(x)x/T(x), c(x)=1/2 for even x and 3/2 for odd x.
 In particular Phi(x)=f_(3/2)(x)^(-1/3) satisfies
 g(x)^2 Phi(Tx)<=Phi(x) and sum_y Phi(y)/y^2<=zeta(3/2).
 Using L6000 at its recorded scope, f_p(x) tends to zero as x tends to
 infinity if and only if every positive orbit is bounded. Thus coercivity
 of this particular Phi is target-equivalent and remains open.

Rendering notes:

* `T` is the corpus shortcut map `collatzT`. The sources `y`, the endpoints
  `x` and the points of the plane are positive integers: sums over `y` run
  over `ℕ+`, and every statement about an endpoint `x` carries `0 < x`.
  `x` and `T x` are natural numbers cast to `ℝ` where they enter a quotient
  or a power.
* `tau_x(y)` is `firstHit x y`, the least element of `{m | T^[m] y = x}`
  (`sInf` on `ℕ`, meaningful only when the set is nonempty); `O_x(y)` is
  `oddCount y (firstHit x y)`, the number of `i < tau` with `T^[i] y` odd.
  `h_x(y)` is `hitClock x y`: `3^O / 2^tau` when some `m` has `T^[m] y = x`,
  and `0` otherwise.
* `1 < p ≤ 2` is a real exponent, and `h^p`, `x^p` are real powers. "`F_p(x)`
  is finite" is the summability of `y ↦ h_x(y)^p` over `ℕ+` (the `tsum` of a
  non-summable family is `0` in Lean); `f_p(x)` is `f p x = F p x / x^p`.
  The bounds `1 ≤ F_p(x) ≤ zeta(p) x^p` and the transfer inequality are
  asserted for every positive `x`, with `zeta(p)` the real part of
  `riemannZeta p` at real `p` (which is real there).
* `c(x)` is `stepFactor x`, `g(x)` is `g x = c(x) x / T(x)`, read in `ℝ`.
* `Phi(x) = f_(3/2)(x)^(-1/3)` is `Phi x`, a real power; the Bellman
  inequality is asserted for every positive `x`, and the summability of
  `y ↦ Phi(y)/y^2` over `ℕ+` accompanies the bound of its sum by
  `zeta(3/2)`.
* "`f_p(x)` tends to zero as `x → ∞`" is `Tendsto (f p) atTop (nhds 0)` on
  `ℕ`, for each `p` with `1 < p ≤ 2`; "every positive orbit is bounded" is
  that for every `n > 0` some `B` bounds `T^[m] n` for all `m`. L6000 is
  used in the proof, not as a hypothesis. The closing sentence on the
  coercivity of `Phi` being target-equivalent and open is commentary and
  is not part of `statement`.
-/
import Collatz.Core
import Mathlib.NumberTheory.LSeries.RiemannZeta
import Mathlib.Analysis.SpecialFunctions.Pow.Real

namespace Collatz.L7800

open Filter

/-- `tau_x(y)`: the least `m ≥ 0` with `T^m(y) = x` (junk `0` when there is
no such `m`). -/
noncomputable def firstHit (x y : ℕ) : ℕ :=
  sInf {m | collatzT^[m] y = x}

/-- `O`: the number of odd inputs among `y, ..., T^(m-1)(y)`. -/
def oddCount (y m : ℕ) : ℕ :=
  ((Finset.range m).filter (fun i => collatzT^[i] y % 2 = 1)).card

open scoped Classical in
/-- The affine clock `h_x(y) = 3^O / 2^tau` at the first hit of `x` from `y`,
and `0` when `x` is not hit. -/
noncomputable def hitClock (x y : ℕ) : ℝ :=
  if ∃ m, collatzT^[m] y = x then
    (3 : ℝ) ^ oddCount y (firstHit x y) / 2 ^ firstHit x y
  else 0

/-- `F_p(x) = sum_y h_x(y)^p`, over positive sources `y`. -/
noncomputable def F (p : ℝ) (x : ℕ) : ℝ :=
  ∑' y : ℕ+, hitClock x (y : ℕ) ^ p

/-- `f_p(x) = F_p(x) / x^p`. -/
noncomputable def f (p : ℝ) (x : ℕ) : ℝ :=
  F p x / (x : ℝ) ^ p

/-- `c(x) = 1/2` for even `x` and `3/2` for odd `x`. -/
noncomputable def stepFactor (x : ℕ) : ℝ :=
  if x % 2 = 0 then 1 / 2 else 3 / 2

/-- `g(x) = c(x) x / T(x)`. -/
noncomputable def g (x : ℕ) : ℝ :=
  stepFactor x * (x : ℝ) / (collatzT x : ℝ)

/-- `Phi(x) = f_(3/2)(x)^(-1/3)`. -/
noncomputable def Phi (x : ℕ) : ℝ :=
  f (3 / 2) x ^ (-(1 : ℝ) / 3)

/-- The full claim: the finiteness and two-sided bounds of `F_p`, the
transfer inequality for `f_p`, the Bellman inequality and charge bound for
`Phi`, and the equivalence of `f_p → 0` with boundedness of every positive
orbit. -/
def statement : Prop :=
  (∀ p : ℝ, 1 < p → p ≤ 2 → ∀ x : ℕ, 0 < x →
    Summable (fun y : ℕ+ => hitClock x (y : ℕ) ^ p) ∧
    1 ≤ F p x ∧
    F p x ≤ (riemannZeta (p : ℂ)).re * (x : ℝ) ^ p ∧
    g x ^ p * f p x ≤ f p (collatzT x)) ∧
  (∀ x : ℕ, 0 < x → g x ^ 2 * Phi (collatzT x) ≤ Phi x) ∧
  Summable (fun y : ℕ+ => Phi (y : ℕ) / ((y : ℕ) : ℝ) ^ 2) ∧
  ∑' y : ℕ+, Phi (y : ℕ) / ((y : ℕ) : ℝ) ^ 2 ≤ (riemannZeta (((3 / 2 : ℝ)) : ℂ)).re ∧
  (∀ p : ℝ, 1 < p → p ≤ 2 →
    (Tendsto (f p) atTop (nhds 0) ↔
      ∀ n : ℕ, 0 < n → ∃ B : ℕ, ∀ m : ℕ, collatzT^[m] n ≤ B))

end Collatz.L7800
