/-
Collatz/G0Cycles/L933_StrictInverseRateAncestorGrowth/Statement.lean --
the statement of claim L933 (strict inverse rate and ancestor growth).

Wiki claim: wiki/theory/g0_cycles/L933_strict_inverse_rate_ancestor_growth.
Statement field: Let U(z)=(3z+1)/2^(v_2(3z+1)) on positive odd integers, let
F={1,3,...,199999}, and for u>0 let
T_u f(n)=sum_{a>=1, 3 divides 2^a n-1} (3/2^a)^u f((2^a n-1)/3).
For positive odd n and m>=0 let Pred_m(n) be the set of positive odd
z with U^m(z)=n, and let omega_n(m) be its least element, or infinity
if it is empty. (a) For every u>0, n and m,
T_u^m 1(n)=sum_{z in Pred_m(n)} (n/z)^u prod_{i<m}(1+1/(3U^i(z)))^(-u),
and if n is not U-periodic each product lies in
[e^(-u/3)(2m+1)^(-u/6),1]. (b) If n is not U-periodic and
T_u^m 1(n)<=C e^(-dm) for all m>=0, with 0<C<infinity and d real,
then omega_n(m)>=n C^(-1/u) e^(-1/3)(2m+1)^(-1/6) e^(dm/u) for all
m>=0. (c) If u>1, c>0, eta is real and omega_n(m)>=c e^(eta m) for all
m>=0, then T_u^m 1(n)<=(1+1/(2(u-1))) n^u c^(1-u) e^(-(u-1)eta m) for
all m>=0. (d) The following are equivalent: (i) for some u>0 and
d>u/600000 there are finite C(n) with T_u^m 1(n)<=C(n)e^(-dm) for
every positive odd n not in F and every m>=0; (ii) for some
eta_0>1/600000 there are c(n)>0 with omega_n(m)>=c(n)e^(eta_0 m) for
every positive odd n not in F and every m>=0. (e) Put
p_*=ln 2/(ln 3+1/600000), sigma_*=-log_2(1-p_*),
alpha_*=1+[p_* ln p_*+(1-p_*)ln(1-p_*)]/(p_* ln 3), and f_m=P^m 1 with
P f(n)=sum_{a>=1, 3 divides 2^a n-1} 3p_*(1-p_*)^(a-1) f((2^a n-1)/3).
If some epsilon<alpha_* and finite C(n) satisfy
f_m(n)<=C(n)3^(epsilon m) for every positive odd n not in F and every
m>=0, then (ii) holds; conversely, (ii) with
eta_0>sigma_*/((sigma_*-1)600000) gives such epsilon and C(n).
(f) Every positive odd integer at most 200000 reaches one under U, and
L526 holds if and only if omega_n(m) tends to infinity as m tends to
infinity for every positive odd n not in F; in particular (ii)
implies L526.

Rendering notes:

* `U` is the corpus Syracuse map `syracuse` (`oddPart (3z+1)`, the
  odd part being division by `2^(v_2(3z+1))`). "Positive odd" is `Odd`
  on ℕ, which forces positivity. `F` is the set of odd `n ≤ 199999`,
  and "positive odd `n` not in `F`" is `Odd n ∧ n ∉ F`.
* The operators act on functions `ℕ → ℝ≥0∞`: the sums over `a` are
  sums of nonnegative terms, read as `tsum` in `[0, ∞]`, so no
  summability side condition is introduced; the admissible exponents
  are the `a ≥ 1` with `3 ∣ 2^a n - 1`, and the child is the exact
  quotient `(2^a n - 1) / 3`. `T_u^m 1(n)` is `(Tu u)^[m] (fun _ => 1) n`
  and `f_m(n)` is `Pgeo^[m] (fun _ => 1) n`. Every power with a real
  exponent is `Real.rpow`; `(1-p_*)^(a-1)` is a natural power.
* `Pred_m(n)` is `Pred m n`, and the sum over it in (a) is the `tsum`
  over that subtype. `omega_n(m)` is `omega n m : ℕ∞`, the `sInf` of the
  nonempty set (its least element) and `⊤` for the empty set. The
  real lower bounds on `omega_n(m)` in (b), (c) and (d)(ii) compare
  `ENNReal.ofReal` of the bound with `omega n m` cast to `ℝ≥0∞`; the
  upper bounds on `T_u^m 1(n)` and `f_m(n)` compare it with
  `ENNReal.ofReal` of the right side.
* "`n` is U-periodic" is `IsUPeriodic n`: `U^p(n) = n` for some
  `p ≥ 1`. The product of (a) is `pathProd u m z`, the product of the
  `(-u)`-th powers, and "each product lies in" the interval is stated
  for every `z ∈ Pred m n`.
* In (a), (b) and (c) the root `n` is a positive odd integer and
  `m : ℕ`; (b) and (c) carry the setup's `u > 0` (in (c) through
  `u > 1`). "Finite `C(n)`" and "finite `C`" are real-valued; (b)
  keeps the hypothesis `0 < C`, and (d)(i) and (e) impose no sign on
  `C(n)`.
* (d)(ii) at a given rate is `ancestorLawAt eta_0`, and (ii) is
  `ancestorLaw`. In (e), "(ii) with `eta_0 > sigma_*/((sigma_*-1)600000)`
  gives such epsilon and C(n)" is: for every such `eta_0`,
  `ancestorLawAt eta_0` yields some `epsilon < alpha_*` and `C` with the
  geometric bound.
* `log_2` is `Real.logb 2`, `ln` is `Real.log`. "Reaches one under U"
  is the corpus `ReachesOne syracuse`. L526 is the corpus statement
  `Collatz.L526.statement`, and "`omega_n(m)` tends to infinity" is
  `Filter.Tendsto (omega n) atTop (𝓝 ⊤)` in `ℕ∞`.
-/
import Mathlib
import Collatz.Core
import Collatz.SpinePotential.L526_NoNontrivialTCycles.Statement

namespace Collatz.L933

open scoped ENNReal

/-- `F = {1, 3, ..., 199999}`, the odd integers at most `199999`. -/
def F : Set ℕ := {n | Odd n ∧ n ≤ 199999}

/-- `T_u f(n) = sum_{a>=1, 3 | 2^a n - 1} (3/2^a)^u f((2^a n - 1)/3)`,
a sum of nonnegative terms in `[0, ∞]`. -/
noncomputable def Tu (u : ℝ) (f : ℕ → ℝ≥0∞) (n : ℕ) : ℝ≥0∞ :=
  ∑' a : ℕ, if 1 ≤ a ∧ 3 ∣ 2 ^ a * n - 1 then
    ENNReal.ofReal (((3 : ℝ) / 2 ^ a) ^ u) * f ((2 ^ a * n - 1) / 3) else 0

/-- `Pred_m(n)`: the positive odd `z` with `U^m(z) = n`. -/
def Pred (m n : ℕ) : Set ℕ := {z | Odd z ∧ syracuse^[m] z = n}

open Classical in
/-- `omega_n(m)`: the least element of `Pred_m(n)`, or infinity if it is
empty. -/
noncomputable def omega (n m : ℕ) : ℕ∞ :=
  if (Pred m n).Nonempty then ((sInf (Pred m n) : ℕ) : ℕ∞) else ⊤

/-- `n` is `U`-periodic: `U^p(n) = n` for some `p ≥ 1`. -/
def IsUPeriodic (n : ℕ) : Prop :=
  ∃ p : ℕ, 1 ≤ p ∧ syracuse^[p] n = n

/-- The positivity product `prod_{i<m} (1 + 1/(3 U^i(z)))^(-u)`. -/
noncomputable def pathProd (u : ℝ) (m z : ℕ) : ℝ :=
  ∏ i ∈ Finset.range m, (1 + 1 / (3 * (syracuse^[i] z : ℝ))) ^ (-u)

/-- (a) "For every u>0, n and m,
T_u^m 1(n)=sum_{z in Pred_m(n)} (n/z)^u prod_{i<m}(1+1/(3U^i(z)))^(-u),
and if n is not U-periodic each product lies in
[e^(-u/3)(2m+1)^(-u/6),1]". -/
def pathIdentity : Prop :=
  ∀ u : ℝ, 0 < u → ∀ n : ℕ, Odd n → ∀ m : ℕ,
    (Tu u)^[m] (fun _ => 1) n =
        ∑' z : Pred m n, ENNReal.ofReal (((n : ℝ) / z) ^ u * pathProd u m z) ∧
      (¬ IsUPeriodic n → ∀ z ∈ Pred m n,
        pathProd u m z ∈
          Set.Icc (Real.exp (-u / 3) * (2 * m + 1 : ℝ) ^ (-u / 6)) 1)

/-- (b) "If n is not U-periodic and T_u^m 1(n)<=C e^(-dm) for all m>=0,
with 0<C<infinity and d real, then
omega_n(m)>=n C^(-1/u) e^(-1/3)(2m+1)^(-1/6) e^(dm/u) for all m>=0". -/
def rateToGrowth : Prop :=
  ∀ u : ℝ, 0 < u → ∀ n : ℕ, Odd n → ¬ IsUPeriodic n → ∀ C d : ℝ, 0 < C →
    (∀ m : ℕ, (Tu u)^[m] (fun _ => 1) n ≤ ENNReal.ofReal (C * Real.exp (-d * m))) →
    ∀ m : ℕ,
      ENNReal.ofReal ((n : ℝ) * C ^ (-1 / u) * Real.exp (-1 / 3) *
          (2 * m + 1 : ℝ) ^ (-1 / 6 : ℝ) * Real.exp (d * m / u)) ≤
        (omega n m : ℝ≥0∞)

/-- (c) "If u>1, c>0, eta is real and omega_n(m)>=c e^(eta m) for all
m>=0, then T_u^m 1(n)<=(1+1/(2(u-1))) n^u c^(1-u) e^(-(u-1)eta m) for
all m>=0". -/
def growthToRate : Prop :=
  ∀ u : ℝ, 1 < u → ∀ n : ℕ, Odd n → ∀ c η : ℝ, 0 < c →
    (∀ m : ℕ, ENNReal.ofReal (c * Real.exp (η * m)) ≤ (omega n m : ℝ≥0∞)) →
    ∀ m : ℕ, (Tu u)^[m] (fun _ => 1) n ≤
      ENNReal.ofReal ((1 + 1 / (2 * (u - 1))) * (n : ℝ) ^ u * c ^ (1 - u) *
        Real.exp (-(u - 1) * η * m))

/-- (d)(i) "for some u>0 and d>u/600000 there are finite C(n) with
T_u^m 1(n)<=C(n)e^(-dm) for every positive odd n not in F and every
m>=0". -/
def rateLaw : Prop :=
  ∃ u : ℝ, 0 < u ∧ ∃ d : ℝ, u / 600000 < d ∧ ∃ C : ℕ → ℝ,
    ∀ n : ℕ, Odd n → n ∉ F → ∀ m : ℕ,
      (Tu u)^[m] (fun _ => 1) n ≤ ENNReal.ofReal (C n * Real.exp (-d * m))

/-- (d)(ii) at the rate `eta_0`: "there are c(n)>0 with
omega_n(m)>=c(n)e^(eta_0 m) for every positive odd n not in F and every
m>=0". -/
def ancestorLawAt (η₀ : ℝ) : Prop :=
  ∃ c : ℕ → ℝ, ∀ n : ℕ, Odd n → n ∉ F → 0 < c n ∧
    ∀ m : ℕ, ENNReal.ofReal (c n * Real.exp (η₀ * m)) ≤ (omega n m : ℝ≥0∞)

/-- (d)(ii) "for some eta_0>1/600000 there are c(n)>0 with
omega_n(m)>=c(n)e^(eta_0 m) for every positive odd n not in F and every
m>=0". -/
def ancestorLaw : Prop :=
  ∃ η₀ : ℝ, 1 / 600000 < η₀ ∧ ancestorLawAt η₀

/-- (d) "The following are equivalent: (i) ...; (ii) ...". -/
def rateIffAncestor : Prop :=
  rateLaw ↔ ancestorLaw

/-- `p_* = ln 2/(ln 3 + 1/600000)`. -/
noncomputable def pStar : ℝ :=
  Real.log 2 / (Real.log 3 + 1 / 600000)

/-- `sigma_* = -log_2(1 - p_*)`. -/
noncomputable def sigmaStar : ℝ :=
  -Real.logb 2 (1 - pStar)

/-- `alpha_* = 1 + [p_* ln p_* + (1-p_*) ln(1-p_*)]/(p_* ln 3)`. -/
noncomputable def alphaStar : ℝ :=
  1 + (pStar * Real.log pStar + (1 - pStar) * Real.log (1 - pStar)) /
    (pStar * Real.log 3)

/-- `P f(n) = sum_{a>=1, 3 | 2^a n - 1} 3p_*(1-p_*)^(a-1) f((2^a n - 1)/3)`,
a sum of nonnegative terms in `[0, ∞]`. -/
noncomputable def Pgeo (f : ℕ → ℝ≥0∞) (n : ℕ) : ℝ≥0∞ :=
  ∑' a : ℕ, if 1 ≤ a ∧ 3 ∣ 2 ^ a * n - 1 then
    ENNReal.ofReal (3 * pStar * (1 - pStar) ^ (a - 1)) * f ((2 ^ a * n - 1) / 3)
  else 0

/-- "`f_m(n) <= C(n) 3^(epsilon m)` for every positive odd n not in F and
every m>=0", with `f_m = P^m 1`. -/
def geometricBound (ε : ℝ) (C : ℕ → ℝ) : Prop :=
  ∀ n : ℕ, Odd n → n ∉ F → ∀ m : ℕ,
    Pgeo^[m] (fun _ => 1) n ≤ ENNReal.ofReal (C n * (3 : ℝ) ^ (ε * m))

/-- (e) "If some epsilon<alpha_* and finite C(n) satisfy
f_m(n)<=C(n)3^(epsilon m) for every positive odd n not in F and every
m>=0, then (ii) holds; conversely, (ii) with
eta_0>sigma_*/((sigma_*-1)600000) gives such epsilon and C(n)". -/
def geometricForm : Prop :=
  ((∃ ε : ℝ, ε < alphaStar ∧ ∃ C : ℕ → ℝ, geometricBound ε C) → ancestorLaw) ∧
    ∀ η₀ : ℝ, sigmaStar / ((sigmaStar - 1) * 600000) < η₀ → ancestorLawAt η₀ →
      ∃ ε : ℝ, ε < alphaStar ∧ ∃ C : ℕ → ℝ, geometricBound ε C

/-- (f), first clause: "Every positive odd integer at most 200000
reaches one under U". -/
def finiteEntry : Prop :=
  ∀ n : ℕ, Odd n → n ≤ 200000 → ReachesOne syracuse n

/-- "omega_n(m) tends to infinity as m tends to infinity for every
positive odd n not in F". -/
def ancestorsUnbounded : Prop :=
  ∀ n : ℕ, Odd n → n ∉ F → Filter.Tendsto (omega n) Filter.atTop (nhds ⊤)

/-- (f) "Every positive odd integer at most 200000 reaches one under U,
and L526 holds if and only if omega_n(m) tends to infinity as m tends
to infinity for every positive odd n not in F; in particular (ii)
implies L526". -/
def rateFreeForm : Prop :=
  finiteEntry ∧ (L526.statement ↔ ancestorsUnbounded) ∧ (ancestorLaw → L526.statement)

/-- The full claim: parts (a)-(f). -/
def statement : Prop :=
  pathIdentity ∧ rateToGrowth ∧ growthToRate ∧ rateIffAncestor ∧ geometricForm ∧
    rateFreeForm

end Collatz.L933
