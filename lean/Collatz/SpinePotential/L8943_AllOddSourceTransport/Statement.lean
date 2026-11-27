/-
Collatz/SpinePotential/L8943_AllOddSourceTransport/Statement.lean -- the
statement of claim L8943 (all-odd source transport).

Wiki claim: wiki/theory/spine_potential/L8943_all_odd_source_transport.
Statement field: For the positive shortcut map T, with o_t(m) the number of odd inputs among the first t steps from m and lambda_t(m)=3^o_t(m)/2^t, put alpha=5/4, s=1/4, v(m)=2^v_3(m+1)/(m+1)^alpha, G(m)=sum_(t>=0)lambda_t(m)^s, c=sqrt(32/27), z=2^(-alpha), and b0=(3/2)^s. Define u(n)=1_(3 does not divide n+1)*(n+1)^(-alpha)*sum_(r=0)^v_2(n+1)c^r. Then sum_n u(n)G(n)=sum_m v(m)G(m)+Delta as an equality of extended nonnegative quantities, where Delta=(1-3^(-alpha))*zeta(alpha)*zc/((1-zc)(1-zcb0)) is finite and less than 15. Moreover u(n)<13(n+1)^(-9/8). The equality follows from actual all-odd prefixes, retaining each original source's whole future; it asserts no finiteness of either full Green sum.

Rendering notes:

* `T` is `collatzT`; `o_t(m)` is `oddCount t m` (the odd inputs among the
  steps `T^i m`, `i < t`), `lambda_t(m)` is the real `lam t m`, and
  `alpha = 5/4`, `s = 1/4`, `c`, `z`, `b0` are `alphaExp`, `sExp`,
  `cConst`, `zConst`, `b0Const`.
* The sources `m` and `n` are the positive integers, carried by sequences
  on `ℕ` with `v 0 = 0` and `u 0 = 0` (index `0` is junk: its Green sum is
  infinite and the identity is for positive sources). `v_3` and `v_2` are
  `padicValNat 3` and `padicValNat 2`; the indicator "3 does not divide
  n+1" is the `if` in `u`, so `u n = 0` when `3 ∣ n + 1`.
* `G(m)` is the `ℝ≥0∞` sum `green m` of `ENNReal.ofReal (lambda_t(m)^s)`
  over `t`, so it may be `⊤`; `v` and `u` are carried into `ℝ≥0∞` by
  `ENNReal.ofReal`. The identity is the equality in `ℝ≥0∞` of
  `sum_n u(n) G(n)` with `sum_m v(m) G(m) + ofReal Delta`; no finiteness
  of either full sum is asserted.
* `zeta(alpha)` is the real part of Mathlib's `riemannZeta` at the real
  point `alpha`. "Delta is finite" is rendered by `Delta` being the real
  number `delta`, with `0 ≤ delta` so that the `ℝ≥0∞` value is `delta`,
  and `delta < 15`.
* The majorant `u(n) < 13 (n+1)^(-9/8)` is for every positive `n`, with
  the real power `(n+1)^(-(9/8))`.
-/
import Mathlib
import Collatz.Core

open scoped ENNReal

namespace Collatz.L8943

/-- `alpha = 5/4`. -/
noncomputable def alphaExp : ℝ := 5 / 4

/-- `s = 1/4`. -/
noncomputable def sExp : ℝ := 1 / 4

/-- `o_t(m)`: the number of odd inputs among the first `t` steps of the
shortcut map from `m`. -/
def oddCount (t m : ℕ) : ℕ :=
  ((Finset.range t).filter fun i => collatzT^[i] m % 2 = 1).card

/-- `lambda_t(m) = 3^(o_t(m)) / 2^t`. -/
noncomputable def lam (t m : ℕ) : ℝ := (3 : ℝ) ^ oddCount t m / 2 ^ t

/-- `G(m) = sum_(t >= 0) lambda_t(m)^s`, an extended nonnegative sum. -/
noncomputable def green (m : ℕ) : ℝ≥0∞ :=
  ∑' t : ℕ, ENNReal.ofReal (lam t m ^ sExp)

/-- `v(m) = 2^(v_3(m+1)) / (m+1)^(5/4)` for `m ≥ 1`, and `v 0 = 0`. -/
noncomputable def v (m : ℕ) : ℝ :=
  if 1 ≤ m then (2 : ℝ) ^ padicValNat 3 (m + 1) / ((m : ℝ) + 1) ^ alphaExp else 0

/-- `c = sqrt(32/27)`. -/
noncomputable def cConst : ℝ := Real.sqrt (32 / 27)

/-- `z = 2^(-alpha)`. -/
noncomputable def zConst : ℝ := (2 : ℝ) ^ (-alphaExp)

/-- `b0 = (3/2)^s`. -/
noncomputable def b0Const : ℝ := (3 / 2 : ℝ) ^ sExp

/-- `u(n) = 1_(3 does not divide n+1) (n+1)^(-alpha) sum_(r=0)^(v_2(n+1)) c^r`
for `n ≥ 1`, and `u 0 = 0`. -/
noncomputable def u (n : ℕ) : ℝ :=
  if 1 ≤ n ∧ ¬ 3 ∣ n + 1 then
    ((n : ℝ) + 1) ^ (-alphaExp) *
      ∑ r ∈ Finset.range (padicValNat 2 (n + 1) + 1), cConst ^ r
  else 0

/-- `zeta(alpha)`, the Riemann zeta function at the real point `alpha`. -/
noncomputable def zetaAlpha : ℝ := (riemannZeta (alphaExp : ℂ)).re

/-- `Delta = (1 - 3^(-alpha)) zeta(alpha) zc / ((1 - zc)(1 - zc b0))`. -/
noncomputable def delta : ℝ :=
  (1 - (3 : ℝ) ^ (-alphaExp)) * zetaAlpha * (zConst * cConst) /
    ((1 - zConst * cConst) * (1 - zConst * cConst * b0Const))

/-- Claim L8943: the all-odd source transport is an exact identity in
`ℝ≥0∞` with the finite prefix correction `Delta < 15`, and the transported
source price `u` has the power majorant `13 (n+1)^(-9/8)`. -/
def statement : Prop :=
  ∑' n : ℕ, ENNReal.ofReal (u n) * green n =
      ∑' m : ℕ, ENNReal.ofReal (v m) * green m + ENNReal.ofReal delta ∧
    0 ≤ delta ∧ delta < 15 ∧
    ∀ n : ℕ, 1 ≤ n → u n < 13 * ((n : ℝ) + 1) ^ (-(9 / 8 : ℝ))

end Collatz.L8943
