/-
Collatz/G2Divergence/L13250_DivergentAdaptiveResidueNormalization/Statement.lean
-- the statement of claim L13250 (adaptive residue normalization under
divergence).

Wiki claim: wiki/theory/g2_divergence/L13250_divergent_adaptive_residue_normalization.
Statement field: Let x_t be one positive integer shortcut 3x+1 orbit,
z_t=x_t+1, epsilon_t=x_t mod 2, O(t)=sum_(j<t)epsilon_j, P_t=3^O(t),
and 2^t z_t=P_t z_0+E_t.
Set w_t=(P_t+E_t)/2^t, a_t=floor(log_3 w_t), M_t=3^a_t,
r_t=E_t 2^(-t) mod M_t in [0,M_t), and u_t=(z_t-r_t)/M_t.
Then 0<=a_t<=O(t), 1<=u_t<3z_0, and the full source weight
omega_t=(P_t+|E_t-2^t r_t|)/(M_t 2^t) is less than four.
There are e_t in {0,1} and integral d_t in {-1,0,1,2,3} with
2u_(t+1)=3^e_t u_t+d_t, e_t=epsilon_t+a_t-a_(t+1),
d_t mod 2=u_t mod 2. Put c_t=E_t/P_t, rho=log_3 2,
Q_t=log_3(1+c_t), O'_t=O(t)-a_t=ceil(rho*t-Q_t),
D(T)=sup_(v>=0)(Q_(v+T)-Q_v), R_t=z_t/w_t and
theta_t=log_3 w_t-a_t. Then R_t is nonincreasing with a limit R
in [1,z_0], and theta_(t+1)=theta_t-rho+b_t mod 1 with
b_t=Q_(t+1)-Q_t>=0.
For starts t_0<...<t_n in [0,T] put O'_i(s)=O'_(t_i+s)-O'_(t_i),
Omega_s=max_i O'_i(s), lambda_(i,s)=3^(Omega_s-O'_i(s)) and
K_s=3^(Omega_(s+1)-Omega_s). For every s the O'_i(s) differ by
at most D(T)+2, and Omega_s<rho*s+1. For integral gamma_i and mu
put N_s=sum_i gamma_i lambda_(i,s)u_(t_i+s)+mu and
delta_s=sum_i gamma_i lambda_(i,s+1)d_(t_i+s)+mu(2-K_s).
Then K_s is 1 or 3, 2N_(s+1)=K_s N_s+delta_s, and the integers
A=sum_i gamma_i 2^(T-t_i)P_(t_i)/M_(t_i) and B=2^T N_0-A z_0
satisfy |A|+|B|<=2^T W, where
W=sum_i |gamma_i|omega_(t_i)+|mu|. An odd-next selector of order m
is an integral (gamma,mu) with delta_s=0 for s<m and delta_m odd;
it has v_2(N_0)=m, so A z_0+B is nonzero on the same fixed seed.
If x_t diverges, then w_t tends to infinity, b_t tends to zero,
D(T)=o(T), and u_t mod 2 is not eventually periodic: both parities
occur infinitely often on every arithmetic progression of times.
Consequently, if x_t diverges, then for every t_0 the determinant
det(u_(t_0+i+j) mod 2)_(0<=i,j<=m) is odd for cofinally many m,
and at each such m the consecutive starts t_i=t_0+i with n>=m+1
carry an odd-next selector of order m.
No selected-vector height estimate follows from these conclusions.

Rendering notes:

* The orbit is a sequence `x : ℕ → ℕ` with `x 0 > 0` and
  `x (t + 1) = collatzT (x t)` (the shortcut map of `Collatz.Core`);
  every quantity is a definition on `x`. `E t` is defined by the
  displayed equation, `E t = 2^t z_t - P_t z_0` in ℤ; `w t` is its
  real quotient.
* `a_t = floor(log_3 w_t)` is `(⌊logb 3 (w t)⌋).toNat` (a natural
  number, so that `M_t = 3^a_t` is a natural number); the assertion
  `0 <= a_t` is stated on the integer floor itself,
  `0 ≤ ⌊logb 3 (w t)⌋`, so the `toNat` truncation is not hiding it.
* `r_t = E_t 2^(-t) mod M_t in [0, M_t)` is the `ZMod.val` of
  `E_t * (2^t)⁻¹` in `ZMod (M_t)`; `u_t = (z_t - r_t)/M_t` is the
  integer quotient `(z_t - r_t) / M_t` in ℤ, and the claim states that
  `M_t` divides `z_t - r_t`, so the quotient is exact.
* `e_t` and `d_t` are given by their formulas (`e_t` by the displayed
  one, `d_t = 2u_(t+1) - 3^e_t u_t`, the only value for which
  `2u_(t+1) = 3^e_t u_t + d_t`); the claim is that `e_t in {0,1}`,
  `d_t in [-1, 3]` and `d_t mod 2 = u_t mod 2`. The sentence
  "there are e_t, d_t" is thus the pair of memberships plus parity,
  and the equation `2u_(t+1) = 3^e_t u_t + d_t` holds by definition.
* `O'_t` is `O t - a t` in ℤ (`Op`); `D(T)` is the real `iSup` over
  `v : ℕ`, and the claim includes that each set of differences is
  bounded above, so the supremum is the genuine one. "theta_(t+1) =
  theta_t - rho + b_t mod 1" is `theta (t+1) = Int.fract (theta t -
  rho + b t)`: it is stated as equality with the fractional part, and
  `theta t` itself lies in `[0, 1)`.
* "R_t nonincreasing with a limit R in [1, z_0]" is `Antitone` plus
  a `Tendsto` to some `R` with `1 ≤ R ≤ z_0`.
* Starts are `t : Fin (n+1) → ℕ`, `StrictMono`, with `t i ≤ T`.
  `O'_i(s)`, `Omega_s` (the `Finset.sup'` over all `i`), `lambda_(i,s)`,
  `K_s` are ℤ-valued, the exponents being `toNat` of the displayed
  nonnegative differences. "Differ by at most D(T)+2" is
  `|O'_i(s) - O'_j(s)| ≤ D T + 2` for all `i, j`.
* `N_s`, `delta_s` are the displayed ℤ sums for integral `γ`, `μ`. The
  integers `A` and `B`: `A` is asserted to exist as an integer equal to
  the real sum `Σ γ_i 2^(T-t_i) P_(t_i)/M_(t_i)`, and `B` is
  `2^T N_0 - A z_0` (an integer). `W` is the real `Σ |γ_i| omega_(t_i)
  + |μ|`.
* An odd-next selector of order `m` is `IsOddNextSelector`: `delta_s = 0`
  for `s < m` and `delta_m` odd. The conclusion "`v_2(N_0) = m`, so
  `A z_0 + B` is nonzero" is stated as `N_0 ≠ 0`, `padicValInt 2 N_0 =
  m` and `A z_0 + B ≠ 0` (the nonvanishing is part of the conclusion
  because `padicValInt 2 0 = 0`).
* "x_t diverges" is the weaker hypothesis that `x_t` is unbounded
  (the proof shows that an unbounded orbit tends to infinity, so the
  two readings give the same claim).
* "u_t mod 2 is not eventually periodic" is no positive period `p`
  and threshold `N` with `u_(t+p) mod 2 = u_t mod 2` for all `t ≥ N`;
  "both parities occur infinitely often on every arithmetic
  progression of times" is that for every step `L > 0`, residue `r`
  and bound `T0` there are times `t ≥ T0` with `t mod L = r mod L` of
  each parity.
* "det(u_(t_0+i+j) mod 2) is odd" is the integer determinant of the
  0/1 matrix `(u_(t_0+i+j) % 2)` being odd. "No selected-vector height
  estimate follows" is a remark and carries no assertion.
-/
import Mathlib
import Collatz.Core

open Filter Topology

namespace Collatz.L13250

/-! ## The orbit and the integer data -/

/-- `epsilon_t = x_t mod 2`. -/
def eps (x : ℕ → ℕ) (t : ℕ) : ℕ := x t % 2

/-- `O(t) = sum_(j<t) epsilon_j`. -/
def Ocount (x : ℕ → ℕ) (t : ℕ) : ℕ := ∑ j ∈ Finset.range t, eps x j

/-- `P_t = 3^O(t)`. -/
def P (x : ℕ → ℕ) (t : ℕ) : ℕ := 3 ^ Ocount x t

/-- `z_t = x_t + 1`. -/
def zz (x : ℕ → ℕ) (t : ℕ) : ℕ := x t + 1

/-- `E_t`, defined by `2^t z_t = P_t z_0 + E_t`. -/
def E (x : ℕ → ℕ) (t : ℕ) : ℤ := 2 ^ t * (zz x t : ℤ) - (P x t : ℤ) * (zz x 0 : ℤ)

/-- `w_t = (P_t + E_t)/2^t`. -/
noncomputable def w (x : ℕ → ℕ) (t : ℕ) : ℝ := ((P x t : ℝ) + (E x t : ℝ)) / 2 ^ t

/-- `a_t = floor(log_3 w_t)`, as a natural number. -/
noncomputable def aa (x : ℕ → ℕ) (t : ℕ) : ℕ := (⌊Real.logb 3 (w x t)⌋).toNat

/-- `M_t = 3^a_t`. -/
noncomputable def MM (x : ℕ → ℕ) (t : ℕ) : ℕ := 3 ^ aa x t

/-- `r_t = E_t 2^(-t) mod M_t` in `[0, M_t)`. -/
noncomputable def rr (x : ℕ → ℕ) (t : ℕ) : ℕ :=
  (((E x t : ℤ) : ZMod (MM x t)) * ((2 : ZMod (MM x t)) ^ t)⁻¹).val

/-- `u_t = (z_t - r_t)/M_t`. -/
noncomputable def uu (x : ℕ → ℕ) (t : ℕ) : ℤ := ((zz x t : ℤ) - (rr x t : ℤ)) / (MM x t : ℤ)

/-- The full source weight `omega_t`. -/
noncomputable def omega (x : ℕ → ℕ) (t : ℕ) : ℝ :=
  ((P x t : ℝ) + |(E x t : ℝ) - 2 ^ t * (rr x t : ℝ)|) / ((MM x t : ℝ) * 2 ^ t)

/-- `e_t = epsilon_t + a_t - a_(t+1)`. -/
noncomputable def ee (x : ℕ → ℕ) (t : ℕ) : ℤ := (eps x t : ℤ) + (aa x t : ℤ) - (aa x (t + 1) : ℤ)

/-- `d_t`, determined by `2u_(t+1) = 3^e_t u_t + d_t`. -/
noncomputable def dd (x : ℕ → ℕ) (t : ℕ) : ℤ :=
  2 * uu x (t + 1) - 3 ^ (ee x t).toNat * uu x t

/-- `c_t = E_t/P_t`. -/
noncomputable def cc (x : ℕ → ℕ) (t : ℕ) : ℝ := (E x t : ℝ) / (P x t : ℝ)

/-- `rho = log_3 2`. -/
noncomputable def rho : ℝ := Real.logb 3 2

/-- `Q_t = log_3 (1 + c_t)`. -/
noncomputable def QQ (x : ℕ → ℕ) (t : ℕ) : ℝ := Real.logb 3 (1 + cc x t)

/-- `O'_t = O(t) - a_t`. -/
noncomputable def Op (x : ℕ → ℕ) (t : ℕ) : ℤ := (Ocount x t : ℤ) - (aa x t : ℤ)

/-- `D(T) = sup_(v>=0) (Q_(v+T) - Q_v)`. -/
noncomputable def DD (x : ℕ → ℕ) (T : ℕ) : ℝ := ⨆ v : ℕ, (QQ x (v + T) - QQ x v)

/-- `R_t = z_t / w_t`. -/
noncomputable def RR (x : ℕ → ℕ) (t : ℕ) : ℝ := (zz x t : ℝ) / w x t

/-- `theta_t = log_3 w_t - a_t`. -/
noncomputable def theta (x : ℕ → ℕ) (t : ℕ) : ℝ := Real.logb 3 (w x t) - (aa x t : ℝ)

/-- `b_t = Q_(t+1) - Q_t`. -/
noncomputable def bb (x : ℕ → ℕ) (t : ℕ) : ℝ := QQ x (t + 1) - QQ x t

/-! ## Aligned forms along starts -/

/-- `O'_i(s) = O'_(t_i+s) - O'_(t_i)`. -/
noncomputable def Oi (x : ℕ → ℕ) {n : ℕ} (t : Fin (n + 1) → ℕ) (i : Fin (n + 1)) (s : ℕ) : ℤ :=
  Op x (t i + s) - Op x (t i)

/-- `Omega_s = max_i O'_i(s)`. -/
noncomputable def Omega (x : ℕ → ℕ) {n : ℕ} (t : Fin (n + 1) → ℕ) (s : ℕ) : ℤ :=
  Finset.univ.sup' Finset.univ_nonempty (fun i => Oi x t i s)

/-- `lambda_(i,s) = 3^(Omega_s - O'_i(s))`. -/
noncomputable def lam (x : ℕ → ℕ) {n : ℕ} (t : Fin (n + 1) → ℕ) (i : Fin (n + 1)) (s : ℕ) : ℤ :=
  3 ^ (Omega x t s - Oi x t i s).toNat

/-- `K_s = 3^(Omega_(s+1) - Omega_s)`. -/
noncomputable def KK (x : ℕ → ℕ) {n : ℕ} (t : Fin (n + 1) → ℕ) (s : ℕ) : ℤ :=
  3 ^ (Omega x t (s + 1) - Omega x t s).toNat

/-- `N_s = sum_i gamma_i lambda_(i,s) u_(t_i+s) + mu`. -/
noncomputable def NN (x : ℕ → ℕ) {n : ℕ} (t : Fin (n + 1) → ℕ) (γ : Fin (n + 1) → ℤ) (μ : ℤ)
    (s : ℕ) : ℤ :=
  ∑ i, γ i * lam x t i s * uu x (t i + s) + μ

/-- `delta_s = sum_i gamma_i lambda_(i,s+1) d_(t_i+s) + mu (2 - K_s)`. -/
noncomputable def delta (x : ℕ → ℕ) {n : ℕ} (t : Fin (n + 1) → ℕ) (γ : Fin (n + 1) → ℤ) (μ : ℤ)
    (s : ℕ) : ℤ :=
  ∑ i, γ i * lam x t i (s + 1) * dd x (t i + s) + μ * (2 - KK x t s)

/-- `W = sum_i |gamma_i| omega_(t_i) + |mu|`. -/
noncomputable def Wt (x : ℕ → ℕ) {n : ℕ} (t : Fin (n + 1) → ℕ) (γ : Fin (n + 1) → ℤ) (μ : ℤ) : ℝ :=
  ∑ i, |(γ i : ℝ)| * omega x (t i) + |(μ : ℝ)|

/-- An odd-next selector of order `m`: `delta_s = 0` for `s < m` and
`delta_m` odd. -/
def IsOddNextSelector (x : ℕ → ℕ) {n : ℕ} (t : Fin (n + 1) → ℕ) (γ : Fin (n + 1) → ℤ) (μ : ℤ)
    (m : ℕ) : Prop :=
  (∀ s < m, delta x t γ μ s = 0) ∧ Odd (delta x t γ μ m)

/-! ## The parts of the statement -/

/-- Part 1: bounded integer quotients, full source weights below four and
the one-step relation. -/
def Normalization (x : ℕ → ℕ) : Prop :=
  ∀ t : ℕ,
    0 ≤ ⌊Real.logb 3 (w x t)⌋ ∧ aa x t ≤ Ocount x t ∧
    ((MM x t : ℤ) ∣ (zz x t : ℤ) - (rr x t : ℤ)) ∧
    1 ≤ uu x t ∧ uu x t < 3 * (zz x 0 : ℤ) ∧
    omega x t < 4 ∧
    (ee x t = 0 ∨ ee x t = 1) ∧
    (-1 ≤ dd x t ∧ dd x t ≤ 3) ∧
    dd x t % 2 = uu x t % 2

/-- Part 2: the clock, the phase and the ratio `R_t`. -/
def Clock (x : ℕ → ℕ) : Prop :=
  (∀ t : ℕ, Op x t = ⌈rho * t - QQ x t⌉ ∧ 0 ≤ bb x t ∧
    theta x (t + 1) = Int.fract (theta x t - rho + bb x t)) ∧
  (∀ T : ℕ, BddAbove (Set.range fun v : ℕ => QQ x (v + T) - QQ x v)) ∧
  Antitone (RR x) ∧
  ∃ R : ℝ, 1 ≤ R ∧ R ≤ (zz x 0 : ℝ) ∧ Tendsto (RR x) atTop (𝓝 R)

/-- Part 3: aligned transport along starts `t_0 < ... < t_n` in `[0, T]`. -/
def Aligned (x : ℕ → ℕ) (T n : ℕ) (t : Fin (n + 1) → ℕ) : Prop :=
  (∀ s : ℕ, ∀ i j : Fin (n + 1), |((Oi x t i s : ℤ) : ℝ) - (Oi x t j s : ℤ)| ≤ DD x T + 2) ∧
  (∀ s : ℕ, ((Omega x t s : ℤ) : ℝ) < rho * s + 1) ∧
  ∀ (γ : Fin (n + 1) → ℤ) (μ : ℤ),
    (∀ s : ℕ, KK x t s = 1 ∨ KK x t s = 3) ∧
    (∀ s : ℕ, 2 * NN x t γ μ (s + 1) = KK x t s * NN x t γ μ s + delta x t γ μ s) ∧
    ∃ A : ℤ, (A : ℝ) = ∑ i, (γ i : ℝ) * (2 ^ (T - t i) * (P x (t i) : ℝ) / (MM x (t i) : ℝ)) ∧
      |(A : ℝ)| + |((2 ^ T * NN x t γ μ 0 - A * (zz x 0 : ℤ) : ℤ) : ℝ)|
        ≤ 2 ^ T * Wt x t γ μ ∧
      ∀ m : ℕ, IsOddNextSelector x t γ μ m →
        NN x t γ μ 0 ≠ 0 ∧ padicValInt 2 (NN x t γ μ 0) = m ∧
        A * (zz x 0 : ℤ) + (2 ^ T * NN x t γ μ 0 - A * (zz x 0 : ℤ)) ≠ 0

/-- Part 4: the consequences of divergence. -/
def DivergentConsequences (x : ℕ → ℕ) : Prop :=
  Tendsto (w x) atTop atTop ∧ Tendsto (bb x) atTop (𝓝 0) ∧
  Tendsto (fun T : ℕ => DD x T / T) atTop (𝓝 0) ∧
  (¬ ∃ p : ℕ, 0 < p ∧ ∃ N : ℕ, ∀ t : ℕ, N ≤ t → uu x (t + p) % 2 = uu x t % 2) ∧
  (∀ L r : ℕ, 0 < L → ∀ T0 : ℕ,
    (∃ t : ℕ, T0 ≤ t ∧ t % L = r % L ∧ uu x t % 2 = 0) ∧
    (∃ t : ℕ, T0 ≤ t ∧ t % L = r % L ∧ uu x t % 2 = 1)) ∧
  ∀ t0 : ℕ,
    (∀ M0 : ℕ, ∃ m : ℕ, M0 ≤ m ∧
      Odd (Matrix.det (Matrix.of fun i j : Fin (m + 1) => uu x (t0 + i + j) % 2))) ∧
    ∀ m : ℕ, Odd (Matrix.det (Matrix.of fun i j : Fin (m + 1) => uu x (t0 + i + j) % 2)) →
      ∀ n : ℕ, m + 1 ≤ n →
        ∃ (γ : Fin (n + 1) → ℤ) (μ : ℤ),
          IsOddNextSelector x (fun i : Fin (n + 1) => t0 + i) γ μ m

/-- The statement of claim L13250. -/
def statement : Prop :=
  ∀ x : ℕ → ℕ, 0 < x 0 → (∀ t, x (t + 1) = collatzT (x t)) →
    Normalization x ∧ Clock x ∧
    (∀ (T n : ℕ) (t : Fin (n + 1) → ℕ), StrictMono t → (∀ i, t i ≤ T) → Aligned x T n t) ∧
    ((∀ B : ℕ, ∃ t : ℕ, B < x t) → DivergentConsequences x)

end Collatz.L13250
