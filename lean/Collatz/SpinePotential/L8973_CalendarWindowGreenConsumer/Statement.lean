/-
Collatz/SpinePotential/L8973_CalendarWindowGreenConsumer/Statement.lean --
the statement of claim L8973 (calendar-window Green consumer).

Wiki claim: wiki/theory/spine_potential/L8973_calendar_window_green_consumer.
Statement field: With T, s, lambda_t, B_H, ell, R, r, G, kappa and the transform a_hat
as in L8972, put v(x)=2^v_3(x+1)/(x+1)^(5/4) and, for each m>=1,
tau_0(m)=0 and tau_(j+1)(m)=tau_j(m)+ell(R^j(m)). Put
A_L(x)=sum_m sum_(j:tau_j(m)<=L)v(m)lambda_tau_j(m)^s 1_(R^j(m)=x).
Let B_L retain the next window endpoint of every original source after its last
included start, at its full original coefficient. Then A_L,B_L,GA_L are finite
measures, GA_L=A_L-v+B_L, and sum_x(1-r(x))A_L(x)=||v||_1-||B_L||_1.
Every fixed finite core has uniformly bounded mass and a uniformly bounded
positive part of its flux defect.
If some H0 and rho<1 give sum_(x in B_H)A_L(x)r(x)<=rho A_L(B_H)
for all L>=0,H>=H0, then Gtot=sum_j||G^j v||_1<infinity and L529 holds.
In fact Gtot finite implies the orbit-height bound EXC(8 log_2 3):
some finite C gives T^t(m)+1<=C(m+1)^(8 log_2 3) for all m>=1 and t>=0.
If some S0<infinity bounds
sum_(xi subset [0,H))|kappa|^|xi||A_L,H_hat(xi)|/A_L(B_H)
for all L and all sufficiently large H with nonzero band mass, then the
full ordinary-time Green norm M=sum_m v(m)sum_(t>=0)lambda_t(m)^s is
finite. Here A_L,H is A_L restricted to B_H.
None of these suppliers is proved.

Rendering notes:

* The vocabulary of L8972 is imported from its statement module and used
  unchanged: `collatzT`, `s = 1/4` (`s`), `lambda_t(x)` (`lam t x`),
  `B_H` (`sizeBand H`), `ell`, `R` (`retR`), `r` (`rWeight`), `kappa`
  and the transform `a_hat` (`walsh`). The orbit exponent `t` of
  `lambda_t(m)` is the ordinary time, so `lambda_(tau_j(m))(m)^s` is
  `lam (tau m j) m ^ s`; `R^j` is `retR^[j]`.
* `v(x)` is `vW x` for a natural number `x`, with `v_3` the 3-adic
  valuation `padicValNat 3` and `(x+1)^(5/4)` a real power; `tau_j(m)`
  is `tau m j`.
* The source index `m` ranges over `ℕ+` and the points `x` over `ℕ+`.
  A measure on the positive integers is a function `ℕ+ → ℝ≥0∞`; it is
  finite when its total mass (the `tsum`) is not `⊤`. `A_L`, `B_L` and
  the weights `v(m) lambda_(tau_j(m))^s` are therefore `ℝ≥0∞`-valued
  sums (`AL L`, `BL L`), with each weight `ENNReal.ofReal` of a
  nonnegative real, so that every total mass is meaningful before any
  finiteness is known.
* `B_L` retains, for every source `m`, the endpoint `R^(j+1)(m)` of the
  last included start `j` (the `j` with `tau_j(m) <= L < tau_(j+1)(m)`,
  which exists and is unique because `tau_0 = 0` and `tau_j` is
  strictly increasing), carrying the coefficient
  `v(m) lambda_(tau_(j+1)(m))(m)^s`, the full original coefficient of
  that next start.
* `G` on measures is `opGE`, the `ℝ≥0∞` form of `(Ga)(y) = sum_(R(x)=y)
  r(x) a(x)` of L8972; on nonnegative functions whose sums converge it
  is L8972's `opG`. `||G^j v||_1` is the total mass of `opGE^[j]` applied
  to `v`, and `Gtot` is `gtot`, their sum over `j`, in `ℝ≥0∞`;
  "Gtot finite" is `gtot ≠ ⊤`.
* "`A_L, B_L, GA_L` are finite measures" is `finiteMeasures`. The
  identity `GA_L = A_L - v + B_L` is read pointwise in `ℝ` on the
  (finite) values (`calendarIdentity`), and `||v||_1` is the real
  `tsum` of `vW`; its summability is part of the claim
  (`vSummable`). The mass identity is `massIdentity`.
* "Every fixed finite core" is every finite set `S` of positive
  integers (`coreBounds`). "Mass" is `sum_(x in S) A_L(x)`. The flux
  defect at `x` is read as the excess `(r(x)-1) A_L(x)` of the flux
  `r(x) A_L(x)` over the mass `A_L(x)` (the reading of the card's proof,
  `Ccore`), and its positive part is `max (r x - 1) 0 * A_L x`;
  the positive part of the opposite sign convention `(1 - r(x)) A_L(x)`
  is bounded as well, so both readings are stated.
* `A_L(B_H)` is the band mass `bandMass L H`, the real `tsum` of the
  finite values of `A_L` over `B_H`; `sum_(x in B_H) A_L(x) r(x)` is
  `bandFlux L H`. The drift hypothesis `driftHyp` is "some `H0` and real
  `rho < 1` with `bandFlux L H <= rho * bandMass L H` for all `L` and all
  `H >= H0`" (`L >= 0` is every natural `L`). The consequence is
  `gtot ≠ ⊤` and L529 (`Collatz.L529.statement`, the corpus statement
  of L529, whose own claim is open) (`driftConsumer`).
* `EXC(8 log_2 3)` is `excConsumer`: if `gtot ≠ ⊤` then some real `C`
  gives `T^t(m) + 1 <= C (m+1)^(8 log_2 3)` for all `m >= 1`, `t >= 0`,
  with `8 log_2 3 = 8 * Real.logb 2 3` and `T^t` the iterate
  `collatzT^[t]`.
* `A_L,H` is `bandRestrict (A_L as real values) H`: the function equal
  to `A_L` on `B_H` and `0` elsewhere, on `ℕ+ → ℝ`; its transform is
  `walsh`. The `S0` hypothesis `absoluteHyp` is: some real `S0` and
  some `H1` such that for all `L` and `H >= H1` with
  `bandMass L H ≠ 0`, the ratio of the sum over `xi subset [0,H)`
  (`(Finset.range H).powerset`) of `|kappa|^|xi| |a_hat(xi)|` to
  `bandMass L H` is at most `S0`. The consequence is `greenM ≠ ⊤` for
  `greenM = sum_m v(m) sum_(t>=0) lambda_t(m)^s` (`ℝ≥0∞`-valued)
  (`absoluteConsumer`).
* The closing sentence "None of these suppliers is proved" is a scope
  remark and asserts nothing.
-/
import Mathlib
import Collatz.Core
import Collatz.SpinePotential.L8972_SizeWindowWalshIdentity.Statement
import Collatz.SpinePotential.L529_NoDivergentOrbit.Statement

namespace Collatz.L8973

open Collatz.L8972

/-- `v(x) = 2^(v_3(x+1)) / (x+1)^(5/4)`. -/
noncomputable def vW (x : ℕ) : ℝ :=
  (2 : ℝ) ^ padicValNat 3 (x + 1) / ((x : ℝ) + 1) ^ (5 / 4 : ℝ)

/-- `tau_0(m) = 0` and `tau_(j+1)(m) = tau_j(m) + ell(R^j(m))`. -/
def tau (m : ℕ) : ℕ → ℕ
  | 0 => 0
  | j + 1 => tau m j + ell (retR^[j] m)

/-- `A_L(x) = sum_m sum_(j : tau_j(m) <= L) v(m) lambda_(tau_j(m))^s
1_(R^j(m) = x)`. -/
noncomputable def AL (L : ℕ) (x : ℕ+) : ENNReal :=
  ∑' m : ℕ+, ∑' j : ℕ,
    if tau m j ≤ L ∧ retR^[j] m = (x : ℕ) then
      ENNReal.ofReal (vW m * lam (tau m j) m ^ s)
    else 0

/-- `B_L`: the next window endpoint `R^(j+1)(m)` of every original source
`m` after its last included start `j` (`tau_j(m) <= L < tau_(j+1)(m)`),
at its full original coefficient `v(m) lambda_(tau_(j+1)(m))^s`. -/
noncomputable def BL (L : ℕ) (x : ℕ+) : ENNReal :=
  ∑' m : ℕ+, ∑' j : ℕ,
    if tau m j ≤ L ∧ L < tau m (j + 1) ∧ retR^[j + 1] m = (x : ℕ) then
      ENNReal.ofReal (vW m * lam (tau m (j + 1)) m ^ s)
    else 0

/-- `(Ga)(y) = sum_(R(x)=y) r(x) a(x)` on `ℝ≥0∞`-valued measures. -/
noncomputable def opGE (a : ℕ+ → ENNReal) (y : ℕ+) : ENNReal :=
  ∑' x : ℕ+, if retR x = (y : ℕ) then ENNReal.ofReal (rWeight x) * a x else 0

/-- `Gtot = sum_j ||G^j v||_1`. -/
noncomputable def gtot : ENNReal :=
  ∑' j : ℕ, ∑' y : ℕ+, (opGE^[j] (fun x : ℕ+ => ENNReal.ofReal (vW x))) y

/-- The full ordinary-time Green norm `M = sum_m v(m) sum_(t>=0)
lambda_t(m)^s`. -/
noncomputable def greenM : ENNReal :=
  ∑' m : ℕ+, ∑' t : ℕ, ENNReal.ofReal (vW m * lam t m ^ s)

open Classical in
/-- `A_L(B_H)`, the mass of `A_L` on the band `B_H`. -/
noncomputable def bandMass (L H : ℕ) : ℝ :=
  ∑' x : ℕ+, if (x : ℕ) ∈ sizeBand H then (AL L x).toReal else 0

open Classical in
/-- `sum_(x in B_H) A_L(x) r(x)`. -/
noncomputable def bandFlux (L H : ℕ) : ℝ :=
  ∑' x : ℕ+, if (x : ℕ) ∈ sizeBand H then (AL L x).toReal * rWeight x else 0

open Classical in
/-- `A_L,H`: `A_L` restricted to `B_H`, as a real function. -/
noncomputable def bandRestrict (L H : ℕ) (x : ℕ+) : ℝ :=
  if (x : ℕ) ∈ sizeBand H then (AL L x).toReal else 0

/-- `||v||_1` is finite. -/
def vSummable : Prop :=
  Summable fun x : ℕ+ => vW x

/-- `A_L`, `B_L`, `GA_L` are finite measures. -/
def finiteMeasures : Prop :=
  ∀ L : ℕ, (∑' x : ℕ+, AL L x ≠ ⊤) ∧ (∑' x : ℕ+, BL L x ≠ ⊤) ∧
    (∑' x : ℕ+, opGE (AL L) x ≠ ⊤)

/-- `GA_L = A_L - v + B_L`. -/
def calendarIdentity : Prop :=
  ∀ (L : ℕ) (x : ℕ+),
    (opGE (AL L) x).toReal = (AL L x).toReal - vW x + (BL L x).toReal

/-- `sum_x (1 - r(x)) A_L(x) = ||v||_1 - ||B_L||_1`. -/
def massIdentity : Prop :=
  ∀ L : ℕ, ∑' x : ℕ+, (1 - rWeight x) * (AL L x).toReal =
    ∑' x : ℕ+, vW x - ∑' x : ℕ+, (BL L x).toReal

/-- Every fixed finite core has uniformly bounded mass and a uniformly
bounded positive part of its flux defect. -/
def coreBounds : Prop :=
  ∀ S : Finset ℕ+, ∃ C : ℝ, ∀ L : ℕ,
    ∑ x ∈ S, (AL L x).toReal ≤ C ∧
      ∑ x ∈ S, max (rWeight x - 1) 0 * (AL L x).toReal ≤ C ∧
      ∑ x ∈ S, max (1 - rWeight x) 0 * (AL L x).toReal ≤ C

/-- Some `H0` and `rho < 1` give `sum_(x in B_H) A_L(x) r(x) <=
rho A_L(B_H)` for all `L >= 0`, `H >= H0`. -/
def driftHyp : Prop :=
  ∃ (H0 : ℕ) (ρ : ℝ), ρ < 1 ∧ ∀ L H : ℕ, H0 ≤ H → bandFlux L H ≤ ρ * bandMass L H

/-- The drift hypothesis gives `Gtot < ∞` and L529. -/
def driftConsumer : Prop :=
  driftHyp → gtot ≠ ⊤ ∧ Collatz.L529.statement

/-- `Gtot` finite implies `EXC(8 log_2 3)`. -/
def excConsumer : Prop :=
  gtot ≠ ⊤ → ∃ C : ℝ, ∀ m : ℕ, 1 ≤ m → ∀ t : ℕ,
    (collatzT^[t] m : ℝ) + 1 ≤ C * ((m : ℝ) + 1) ^ (8 * Real.logb 2 3)

/-- Some `S0` bounds `sum_(xi subset [0,H)) |kappa|^|xi| |A_L,H_hat(xi)|
/ A_L(B_H)` for all `L` and all sufficiently large `H` with nonzero band
mass. -/
def absoluteHyp : Prop :=
  ∃ (S0 : ℝ) (H1 : ℕ), ∀ L H : ℕ, H1 ≤ H → bandMass L H ≠ 0 →
    (∑ xi ∈ (Finset.range H).powerset,
      |kappa| ^ xi.card * |walsh (bandRestrict L H) xi|) / bandMass L H ≤ S0

/-- The absolute supplier gives the full Green norm `M` finite. -/
def absoluteConsumer : Prop :=
  absoluteHyp → greenM ≠ ⊤

/-- The full claim. -/
def statement : Prop :=
  vSummable ∧ finiteMeasures ∧ calendarIdentity ∧ massIdentity ∧ coreBounds ∧
    driftConsumer ∧ excConsumer ∧ absoluteConsumer

end Collatz.L8973
