/-
Collatz/ModelsComputation/L10429_OrderedPairEnergy/Statement.lean -- the
statement of claim L10429 (ordered pair energy).

Wiki claim: wiki/theory/models_computation/pair_trace/L10429_ordered_pair_energy.
Statement field: For positive shortcut T and s=1/4 put M_n={2,5,...,3*2^n-1},
x_n(m)=T^n(m), lambda_n=3^{o_n}/2^n with o_n the odd-input count,
w_n=lambda_n^s, theta_n=x_n/lambda_n, h_n=w_n/theta_n,
S_n=sum_{m in M_n}h_n(m), t_n=theta_n/(3*2^n),
kappa=2^{-1/4}(1+3^{1/4})/2, mu_n(m)=3^{o_n/4}/(1+3^{1/4})^n and
mu_n=sum_{m in M_n}mu_n(m)delta_{t_n(m)}, a measure on (0,1).
For a measure nu let F_nu(t)=nu((0,t]). Define
D_n=sum_{m,l in M_n}w_n(m)w_n(l)/max(theta_n(m),theta_n(l))^2,
E_n=kappa^{2n} integral_0^1 F_mu_n(t)^2 dt/t^3.
Then E_n=(9/2)D_n-kappa^{2n}/2, and
D_n=sum_{m,l}h_n(m)h_n(l)exp(-|log theta_n(m)-log theta_n(l)|).
In particular h_n(m)^2<=D_n<=S_n^2 for m in M_n.
If H_j=sum_{2^j<=theta_n<2^{j+1}}h_n, then
(1/2)sum_j H_j^2<=D_n<=5sum_j H_j^2.
With sigma_n^0=2^{-n}sum_{m in M_n}delta_{t_n(m)}, the actual fair law
on M_n placed at the points t_n(m), integral_0^1
(kappa^n F_sigma_n^0)^2 dt/t^3 <=(9/4)kappa^{2n}log(3*2^{n-1})->0.
Thus the square roots of E_n and the squared norm of
kappa^n(F_mu_n-F_sigma_n^0) differ by a quantity tending to zero.

Rendering notes:

* `T` is the corpus shortcut map `collatzT`; the orbit data are the
  vocabulary of claim L10427: `x_n(m)` is `orbit m n`, `o_n` is
  `oddCount m n`, and `lambda_n`, `theta_n`, `h_n` are `lam m n`,
  `theta m n`, `energy m n` (the fractional power `lambda_n^{1/4}` is a
  real power of a positive real); `w_n(m) = lambda_n^{1/4}` is `wt`.
  Everything is asserted for every `n : ℕ`, `m` ranging over `M n`.
* `M n` is the Finset `{3k+2 : k < 2^n}`, that is `{2, 5, ..., 3*2^n - 1}`.
* `t_n(m)` is `tn n m`; `mu_n(m)` is `muWt n m` with the real power
  `3^{o_n/4}`; the measures `mu_n` and `sigma_n^0` are Mathlib `Measure ℝ`
  finite sums of Dirac masses with `ENNReal.ofReal` weights, and
  "a measure on (0,1)" is rendered as: every atom `t_n(m)` lies in
  `(0,1)`. `F_nu(t) = nu((0,t])` is `cdf nu t`, the real part of
  `nu (Set.Ioc 0 t)` (the measures here are finite).
* The integrals over `[0,1]` are interval integrals `∫ t in 0..1`
  (Lebesgue integrals over `(0,1]`) of `F^2 / t^3` written with the
  prose's powers.
* "In particular h_n(m)^2 <= D_n <= S_n^2 for m in M_n" is stated as the
  pair of inequalities for every `m ∈ M n`.
* `H_j` is `bandSum n j` for `j : ℤ`, summing `h_n(m)` over `m ∈ M n`
  with `2^j <= theta_n(m) < 2^{j+1}` (integer power); the sum over `j` of
  `H_j^2` is the `finsum` over `ℤ` (only finitely many `H_j` are
  nonzero).
* The fair-reference bound is asserted for `n >= 1` (so that the prose's
  `3*2^{n-1}` is a natural power); "-> 0" is the `Tendsto` of the bound
  as `n -> infinity`, with `n` from `ℕ`. `kappa^n F_sigma_n^0` is
  `kappa ^ n * cdf (sigma0 n) t`.
* "The square roots of E_n and the squared norm of
  kappa^n(F_mu_n-F_sigma_n^0) differ by a quantity tending to zero" is read
  as: the difference of `sqrt E_n` and the square root of the squared norm
  `∫_0^1 (kappa^n (F_mu_n - F_sigma_n^0))^2 dt/t^3` (so the norm itself)
  tends to zero in absolute value; this is the comparison the triangle
  inequality in the weighted L2 space proves.
-/
import Mathlib
import Collatz.Core
import Collatz.ModelsComputation.L10427_IntegerEnergyConsumer.Statement

namespace Collatz.L10429

open Filter Topology MeasureTheory Collatz.L10427

/-- `M_n = {2, 5, ..., 3 * 2^n - 1}`. -/
def M (n : ℕ) : Finset ℕ :=
  (Finset.range (2 ^ n)).image (fun k => 3 * k + 2)

/-- `w_n(m) = lambda_n^{1/4}`. -/
noncomputable def wt (m n : ℕ) : ℝ :=
  lam m n ^ ((1 : ℝ) / 4)

/-- `S_n = sum_{m in M_n} h_n(m)`. -/
noncomputable def S (n : ℕ) : ℝ :=
  ∑ m ∈ M n, energy m n

/-- `t_n(m) = theta_n(m) / (3 * 2^n)`. -/
noncomputable def tn (n m : ℕ) : ℝ :=
  theta m n / (3 * 2 ^ n)

/-- `kappa = 2^{-1/4} (1 + 3^{1/4}) / 2`. -/
noncomputable def kappa : ℝ :=
  (2 : ℝ) ^ (-((1 : ℝ) / 4)) * (1 + (3 : ℝ) ^ ((1 : ℝ) / 4)) / 2

/-- `mu_n(m) = 3^{o_n/4} / (1 + 3^{1/4})^n`. -/
noncomputable def muWt (n m : ℕ) : ℝ :=
  (3 : ℝ) ^ ((oddCount m n : ℝ) / 4) / (1 + (3 : ℝ) ^ ((1 : ℝ) / 4)) ^ n

/-- `mu_n = sum_{m in M_n} mu_n(m) delta_{t_n(m)}`. -/
noncomputable def muMeasure (n : ℕ) : Measure ℝ :=
  ∑ m ∈ M n, ENNReal.ofReal (muWt n m) • Measure.dirac (tn n m)

/-- `sigma_n^0 = 2^{-n} sum_{m in M_n} delta_{t_n(m)}`. -/
noncomputable def sigma0 (n : ℕ) : Measure ℝ :=
  ∑ m ∈ M n, ENNReal.ofReal ((1 / 2 : ℝ) ^ n) • Measure.dirac (tn n m)

/-- `F_nu(t) = nu((0, t])`. -/
noncomputable def cdf (ν : Measure ℝ) (t : ℝ) : ℝ :=
  (ν (Set.Ioc 0 t)).toReal

/-- `D_n = sum_{m,l in M_n} w_n(m) w_n(l) / max(theta_n(m), theta_n(l))^2`. -/
noncomputable def D (n : ℕ) : ℝ :=
  ∑ m ∈ M n, ∑ l ∈ M n, wt m n * wt l n / (max (theta m n) (theta l n)) ^ 2

/-- `E_n = kappa^{2n} integral_0^1 F_{mu_n}(t)^2 dt / t^3`. -/
noncomputable def E (n : ℕ) : ℝ :=
  kappa ^ (2 * n) * ∫ t in (0 : ℝ)..1, cdf (muMeasure n) t ^ 2 / t ^ 3

/-- `H_j = sum_{2^j <= theta_n < 2^{j+1}} h_n`. -/
noncomputable def bandSum (n : ℕ) (j : ℤ) : ℝ :=
  ∑ m ∈ (M n).filter (fun m => (2 : ℝ) ^ j ≤ theta m n ∧ theta m n < (2 : ℝ) ^ (j + 1)),
    energy m n

/-- The fair-reference bound `(9/4) kappa^{2n} log(3 * 2^{n-1})`. -/
noncomputable def fairBound (n : ℕ) : ℝ :=
  9 / 4 * kappa ^ (2 * n) * Real.log (3 * 2 ^ (n - 1))

/-- The squared weighted norm
`integral_0^1 (kappa^n (F_{mu_n} - F_{sigma_n^0}))^2 dt / t^3`. -/
noncomputable def diffNormSq (n : ℕ) : ℝ :=
  ∫ t in (0 : ℝ)..1,
    (kappa ^ n * (cdf (muMeasure n) t - cdf (sigma0 n) t)) ^ 2 / t ^ 3

/-- The full claim, for every `n`: the atoms lie in `(0,1)`, the energy
identity `E_n = (9/2) D_n - kappa^{2n}/2`, the exponential-kernel form of
`D_n`, the diagonal and `S_n^2` bounds, the dyadic-band comparison, the
fair-reference bound, and its limit with the square-root comparison. -/
def statement : Prop :=
  (∀ n : ℕ,
    (∀ m ∈ M n, 0 < tn n m ∧ tn n m < 1) ∧
    E n = 9 / 2 * D n - kappa ^ (2 * n) / 2 ∧
    D n = ∑ m ∈ M n, ∑ l ∈ M n,
      energy m n * energy l n * Real.exp (-|Real.log (theta m n) - Real.log (theta l n)|) ∧
    (∀ m ∈ M n, energy m n ^ 2 ≤ D n ∧ D n ≤ S n ^ 2) ∧
    (1 / 2 * ∑ᶠ j : ℤ, bandSum n j ^ 2 ≤ D n ∧ D n ≤ 5 * ∑ᶠ j : ℤ, bandSum n j ^ 2) ∧
    (1 ≤ n → ∫ t in (0 : ℝ)..1, (kappa ^ n * cdf (sigma0 n) t) ^ 2 / t ^ 3 ≤ fairBound n)) ∧
  Tendsto fairBound atTop (𝓝 0) ∧
  Tendsto (fun n => |Real.sqrt (E n) - Real.sqrt (diffNormSq n)|) atTop (𝓝 0)

end Collatz.L10429
