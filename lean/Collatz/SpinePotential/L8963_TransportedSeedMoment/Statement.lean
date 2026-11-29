/-
Collatz/SpinePotential/L8963_TransportedSeedMoment/Statement.lean -- the
statement of claim L8963 (transported seed moment).

Wiki claim: wiki/theory/spine_potential/L8963_transported_seed_moment.
Statement field: For positive shortcut Collatz put s=1/4, lambda_t(m)=3^o_t(m)/2^t,
a(m)=2^v_3(m+1), B_K={m in positive integers:2^K<=m<2^(K+1)},
v(m)=a(m)/(m+1)^(5/4), h(m)=floor(log_2 m), z(m)=T^h(m)(m),
and nu(y)=sum_(z(m)=y)v(m)lambda_h(m)(m)^s.
Let phi_p=(2^(-p)+(3/2)^p)/2, R_gamma=2*3^gamma/(1+3^gamma),
r_gamma=(2/3)R_gamma^(log_2 3). If gamma>=0 and r_gamma<1,
every K>=0 and deterministic 0<=p_i<=gamma satisfy
Phi <= 2^(-K)sum_(m in B_K)a(m)product_(i<K)c_i(m)^p_i
<= [1+R_gamma*r_gamma/(1-r_gamma)]Phi,
where c_i is the actual branch slope and Phi=product_(i<K)phi_(p_i).
In particular sum_y nu(y)y^(59/200)<infinity. For every real
theta>=log_3(2^(3/2)-1)-1/4, sum_y nu(y)y^theta=infinity.

Rendering notes:

* `T` is `collatzT`; `o_t(m)` is `oddCount t m` (the odd inputs among
  the steps `T^i m`, `i < t`), `lambda_t(m)` is the real `lam t m`,
  `s = 1/4` is `sExp`, and `alpha = 5/4` is `alphaExp`.
* `a(m) = 2^(v_3(m+1))` is `aVal m` with `v_3 = padicValNat 3`; `v(m)`
  is `vSrc m`, carried on `ℕ` with `vSrc 0 = 0` (index `0` is junk; the
  sources are the positive integers). `h(m) = floor(log_2 m)` is
  `Nat.log 2 m`, and `z(m) = T^h(m)(m)` is `zEnd m`.
* `B_K` is the finite set `Finset.Ico (2 ^ K) (2 ^ (K + 1))`; the sum
  over it is a real finite sum.
* The branch slope `c_i(m)` is `slope (T^i m)`, `1/2` at an even and
  `3/2` at an odd iterate; `F(m) = prod_(i<K) c_i(m)^p_i` is
  `branchProd K p m`, with real powers. The deterministic exponents are
  a sequence `p : ℕ → ℝ`, of which only `p i`, `i < K`, are constrained
  and used. `Phi` is `phiProd K p`.
* `phi_p`, `R_gamma`, `r_gamma` are `phi`, `rGam`, `kGam`; `2^(-p)`,
  `(3/2)^p`, `3^gamma` and `R_gamma^(log_2 3)` are real powers, with
  `log_2 3 = Real.logb 2 3`. The constant `1 + R r/(1-r)` is read in ℝ.
* `nu(y)` is the `ℝ≥0∞` sum `nu y` over the positive `m` with
  `z(m) = y` of `ofReal (v(m) * lambda_h(m)(m)^s)`; the series
  `sum_y nu(y) y^theta` is the `ℝ≥0∞` sum over `y : ℕ` of
  `nu y * ofReal (y^theta)` (real power), so "finite" is `< ⊤` and
  "infinity" is `= ⊤`. The index `y = 0` carries `nu 0 = 0`
  because every `z(m)` with `m ≥ 1` is positive; it adds nothing.
* `59/200` and `theta` are real exponents;
  `log_3(2^(3/2)-1)` is `Real.logb 3 (2 ^ (3/2) - 1)` with the real
  power `(2:ℝ)^(3/2)`.
-/
import Mathlib
import Collatz.Core

open scoped ENNReal

namespace Collatz.L8963

/-- `s = 1/4`. -/
noncomputable def sExp : ℝ := 1 / 4

/-- `alpha = 5/4`. -/
noncomputable def alphaExp : ℝ := 5 / 4

/-- `o_t(m)`: the number of odd inputs among the first `t` steps of the
shortcut map from `m`. -/
def oddCount (t m : ℕ) : ℕ :=
  ((Finset.range t).filter fun i => collatzT^[i] m % 2 = 1).card

/-- `lambda_t(m) = 3^(o_t(m)) / 2^t`. -/
noncomputable def lam (t m : ℕ) : ℝ := (3 : ℝ) ^ oddCount t m / 2 ^ t

/-- `a(m) = 2^(v_3(m+1))`. -/
noncomputable def aVal (m : ℕ) : ℝ := (2 : ℝ) ^ padicValNat 3 (m + 1)

/-- `v(m) = a(m) / (m+1)^(5/4)` for `m ≥ 1`, and `vSrc 0 = 0`. -/
noncomputable def vSrc (m : ℕ) : ℝ :=
  if 1 ≤ m then aVal m / ((m : ℝ) + 1) ^ alphaExp else 0

/-- `z(m) = T^(h(m))(m)` with `h(m) = floor(log_2 m)`. -/
def zEnd (m : ℕ) : ℕ := collatzT^[Nat.log 2 m] m

/-- `nu(y) = sum_(z(m)=y) v(m) lambda_(h(m))(m)^s`, over the positive `m`. -/
noncomputable def nu (y : ℕ) : ℝ≥0∞ :=
  ∑' m : ℕ, if 1 ≤ m ∧ zEnd m = y then
    ENNReal.ofReal (vSrc m * lam (Nat.log 2 m) m ^ sExp) else 0

/-- The actual branch slope `c`: `1/2` at an even iterate, `3/2` at an odd one. -/
noncomputable def slope (x : ℕ) : ℝ := if x % 2 = 0 then 1 / 2 else 3 / 2

/-- `F(m) = prod_(i<K) c_i(m)^(p_i)`. -/
noncomputable def branchProd (K : ℕ) (p : ℕ → ℝ) (m : ℕ) : ℝ :=
  ∏ i ∈ Finset.range K, slope (collatzT^[i] m) ^ p i

/-- `phi_p = (2^(-p) + (3/2)^p) / 2`. -/
noncomputable def phi (p : ℝ) : ℝ := ((2 : ℝ) ^ (-p) + (3 / 2 : ℝ) ^ p) / 2

/-- `Phi = prod_(i<K) phi_(p_i)`. -/
noncomputable def phiProd (K : ℕ) (p : ℕ → ℝ) : ℝ :=
  ∏ i ∈ Finset.range K, phi (p i)

/-- `R_gamma = 2 * 3^gamma / (1 + 3^gamma)`. -/
noncomputable def rGam (γ : ℝ) : ℝ := 2 * (3 : ℝ) ^ γ / (1 + (3 : ℝ) ^ γ)

/-- `r_gamma = (2/3) * R_gamma^(log_2 3)`. -/
noncomputable def kGam (γ : ℝ) : ℝ := 2 / 3 * rGam γ ^ Real.logb 2 3

/-- Claim L8963: the exact weighted parity-product bounds on `B_K` (for
`gamma ≥ 0` with `r_gamma < 1`), the finite `59/200` moment of the
transported source `nu`, and the divergence of its `theta` moment for
every `theta ≥ log_3(2^(3/2)-1) - 1/4`. -/
def statement : Prop :=
  (∀ γ : ℝ, 0 ≤ γ → kGam γ < 1 → ∀ (K : ℕ) (p : ℕ → ℝ),
      (∀ i < K, 0 ≤ p i ∧ p i ≤ γ) →
        phiProd K p ≤
            1 / 2 ^ K * ∑ m ∈ Finset.Ico (2 ^ K) (2 ^ (K + 1)), aVal m * branchProd K p m ∧
          1 / 2 ^ K * ∑ m ∈ Finset.Ico (2 ^ K) (2 ^ (K + 1)), aVal m * branchProd K p m ≤
            (1 + rGam γ * kGam γ / (1 - kGam γ)) * phiProd K p) ∧
    (∑' y : ℕ, nu y * ENNReal.ofReal ((y : ℝ) ^ (59 / 200 : ℝ)) < ⊤) ∧
    ∀ θ : ℝ, Real.logb 3 ((2 : ℝ) ^ (3 / 2 : ℝ) - 1) - 1 / 4 ≤ θ →
      ∑' y : ℕ, nu y * ENNReal.ofReal ((y : ℝ) ^ θ) = ⊤

end Collatz.L8963
