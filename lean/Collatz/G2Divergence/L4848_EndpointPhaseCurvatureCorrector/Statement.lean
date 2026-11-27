/-
Collatz/G2Divergence/L4848_EndpointPhaseCurvatureCorrector/Statement.lean
-- the statement of claim L4848 (endpoint phase curvature corrector).

Wiki claim: wiki/theory/g2_divergence/L4848_endpoint_phase_curvature_corrector.
Statement field: On the normalized two-torus let F_N=sum_(t<N)s^t u^(x_t),
m_N=s^N u^(x_N), Y_N=|F_N|^2, for any integer sequence x_t
and nonnegative integer N. All scalar inequalities below have
real y,z>=0 and integer J>=0. Put
D(y)=sqrt(y^2+4), alpha(y)=2/(y+2+D(y)),
beta_N=alpha(Y_N) conjugate(F_N), and
Phi(y)=(y-D(y)+2)/2+log((D(y)+2)/4).
Then 1+|F_N+m_N|^2=alpha(Y_N)^-1 |1+m_N beta_N|^2,
|beta_N|<=sqrt(2)-1, and the endpoint logarithm has an
absolutely uniform harmonic expansion. Truncating it after
H_N=2ceil(log_2(N+1))+6 has total error at most1/16 over all N.
With C_j=binom(2j,j)/(j+1), the rational sums
alpha_J(y)=sum_(j=0)^J C_j y^j/(y+2)^(2j+1) satisfy
0<=alpha-alpha_J<=2^-J/(y+2).
Moreover 0<=log(1+y)-Phi(y)<=log4-1 and Phi'=alpha.
Define B_Phi(y,z)=Phi(y)+alpha(y)(z-y)-Phi(z)>=0,
P_N=integral Phi(Y_N), A_N=integral alpha(Y_N),
H1_N=integral m_N beta_N and D_N^Phi=integral B_Phi(Y_N,Y_(N+1)).
Exactly P_(N+1)-P_N=A_N+2Re H1_N-D_N^Phi.
Replacing alpha by alpha_(J_N), J_N=2ceil(log_2(N+1))+7,
in integral alpha(Y_N)(Y_(N+1)-Y_N), leaving D_N^Phi exact,
has total error at most1/64 over all N.
These identities do not bound P_N or logarithmic mass on an orbit.

Rendering notes:

* The normalized two-torus is the unit square `[0,1]^2` with Lebesgue
  measure (total mass 1), through the Haar-measure-preserving parametrization
  `s = e(p.1)`, `u = e(p.2)` with `e(x) = exp(2 pi i x)` (`e`, `torus`);
  every integral is `∫ p in torus, ...`, and every pointwise clause is
  stated at every parameter `p : ℝ × ℝ`, hence at every point of the torus.
  The integer power `u^(x_t)` is the integer power `e p.2 ^ x t`.
* The sequence is `x : ℕ → ℤ` and `N : ℕ`; `F`, `m`, `Y`, `beta` are
  `F x N p`, `m x N p`, `Y x N p = ‖F x N p‖ ^ 2`,
  `beta x N p = alpha (Y x N p) * conj (F x N p)`.
* The "endpoint logarithm" is `log(1 + m_N beta_N)` (principal branch);
  its harmonic expansion is `∑_{k>=1} (-1)^(k+1) (m_N beta_N)^k / k`, indexed
  from `k = 0` as `harmTerm` (the power is `k + 1`). The clause on the
  expansion states (i) the Weierstrass bound: a summable sequence `M` bounds
  every term at every point, for every `x` and `N` (absolute uniform
  convergence); (ii) the series sums to `log(1 + m_N beta_N)` at every point;
  (iii) the real endpoint logarithm splits as
  `log(1 + |F_N + m_N|^2) = -log alpha(Y_N) + 2 Re log(1 + m_N beta_N)`.
* "Truncating after `H_N` with total error at most `1/16`" is stated
  twice, for the harmonics up to power `H_N` (`range (H N)`): pointwise, as a
  bound `eps N` on the sup-norm of the real truncation error
  `2 Re (log(1 + m_N beta_N) - partial sum)` with `∑_{N<K} eps N <= 1/16` for
  every `K`; and for the integrated endpoint logarithm
  `Xi_N = ∫ 2 Re log(1 + m_N beta_N)`, with the sum over `N < K` of the
  absolute errors at most `1/16` for every `K`.
* `ceil(log_2(N+1))` is `⌈Real.logb 2 (N + 1)⌉₊` (`ceilLog`).
* `C_j` is `binom(2j,j)/(j+1)` in `ℝ` (`cat`); `2^-J` is `1 / 2^J`.
* `Phi' = alpha` is `HasDerivAt Phi (alpha y) y` at every real `y >= 0`.
* `P_N, A_N, D_N^Phi` are real integrals, `H1_N` a complex integral, and
  `Re H1_N` its real part.
* The weight-replacement clause is: for every `K`, the sum over `N < K` of
  `|∫ alpha(Y_N)(Y_(N+1) - Y_N) - ∫ alpha_(J_N)(Y_N)(Y_(N+1) - Y_N)|` is at
  most `1/64`; `D_N^Phi` is untouched, so it cancels in the error.
* The closing sentence of the statement field (the identities do not bound
  `P_N` or logarithmic mass) is a scope remark, not an assertion, and is not
  part of `statement`.
-/
import Mathlib

namespace Collatz.L4848

open MeasureTheory

/-- The unit-circle parametrization `e(x) = exp(2 pi i x)`. -/
noncomputable def e (x : ℝ) : ℂ := Complex.exp (2 * Real.pi * Complex.I * x)

/-- The normalized two-torus as the unit square, with Lebesgue measure. -/
def torus : Set (ℝ × ℝ) := Set.Icc (0 : ℝ) 1 ×ˢ Set.Icc (0 : ℝ) 1

/-- `F_N = ∑_{t<N} s^t u^(x_t)` at the torus point `(s, u) = (e p.1, e p.2)`. -/
noncomputable def F (x : ℕ → ℤ) (N : ℕ) (p : ℝ × ℝ) : ℂ :=
  ∑ t ∈ Finset.range N, e p.1 ^ t * e p.2 ^ x t

/-- `m_N = s^N u^(x_N)`. -/
noncomputable def m (x : ℕ → ℤ) (N : ℕ) (p : ℝ × ℝ) : ℂ :=
  e p.1 ^ N * e p.2 ^ x N

/-- `Y_N = |F_N|^2`. -/
noncomputable def Y (x : ℕ → ℤ) (N : ℕ) (p : ℝ × ℝ) : ℝ :=
  ‖F x N p‖ ^ 2

/-- `D(y) = sqrt(y^2 + 4)`. -/
noncomputable def D (y : ℝ) : ℝ := Real.sqrt (y ^ 2 + 4)

/-- `alpha(y) = 2 / (y + 2 + D(y))`. -/
noncomputable def alpha (y : ℝ) : ℝ := 2 / (y + 2 + D y)

/-- `beta_N = alpha(Y_N) conjugate(F_N)`. -/
noncomputable def beta (x : ℕ → ℤ) (N : ℕ) (p : ℝ × ℝ) : ℂ :=
  (alpha (Y x N p) : ℂ) * (starRingEnd ℂ) (F x N p)

/-- `Phi(y) = (y - D(y) + 2)/2 + log((D(y) + 2)/4)`. -/
noncomputable def Phi (y : ℝ) : ℝ :=
  (y - D y + 2) / 2 + Real.log ((D y + 2) / 4)

/-- `C_j = binom(2j, j) / (j + 1)`. -/
noncomputable def cat (j : ℕ) : ℝ := ((2 * j).choose j : ℝ) / (j + 1)

/-- `alpha_J(y) = ∑_{j=0}^J C_j y^j / (y + 2)^(2j+1)`. -/
noncomputable def alphaJ (J : ℕ) (y : ℝ) : ℝ :=
  ∑ j ∈ Finset.range (J + 1), cat j * y ^ j / (y + 2) ^ (2 * j + 1)

/-- `B_Phi(y, z) = Phi(y) + alpha(y)(z - y) - Phi(z)`. -/
noncomputable def BPhi (y z : ℝ) : ℝ := Phi y + alpha y * (z - y) - Phi z

/-- `ceil(log_2(N + 1))`. -/
noncomputable def ceilLog (N : ℕ) : ℕ := ⌈Real.logb 2 ((N : ℝ) + 1)⌉₊

/-- The truncation index `H_N = 2 ceil(log_2(N+1)) + 6`. -/
noncomputable def H (N : ℕ) : ℕ := 2 * ceilLog N + 6

/-- The weight index `J_N = 2 ceil(log_2(N+1)) + 7`. -/
noncomputable def Jn (N : ℕ) : ℕ := 2 * ceilLog N + 7

/-- The `k`-th term (power `k + 1`) of the harmonic expansion
`∑_{k>=1} (-1)^(k+1) (m_N beta_N)^k / k` of `log(1 + m_N beta_N)`. -/
noncomputable def harmTerm (x : ℕ → ℤ) (N : ℕ) (p : ℝ × ℝ) (k : ℕ) : ℂ :=
  (-1) ^ k * (m x N p * beta x N p) ^ (k + 1) / ((k : ℂ) + 1)

/-- The truncation of the harmonic expansion after `H_N`. -/
noncomputable def harmPartial (x : ℕ → ℤ) (N : ℕ) (p : ℝ × ℝ) : ℂ :=
  ∑ k ∈ Finset.range (H N), harmTerm x N p k

/-- `P_N = ∫ Phi(Y_N)`. -/
noncomputable def P (x : ℕ → ℤ) (N : ℕ) : ℝ := ∫ p in torus, Phi (Y x N p)

/-- `A_N = ∫ alpha(Y_N)`. -/
noncomputable def A (x : ℕ → ℤ) (N : ℕ) : ℝ := ∫ p in torus, alpha (Y x N p)

/-- `H1_N = ∫ m_N beta_N`. -/
noncomputable def H1 (x : ℕ → ℤ) (N : ℕ) : ℂ :=
  ∫ p in torus, m x N p * beta x N p

/-- `D_N^Phi = ∫ B_Phi(Y_N, Y_(N+1))`. -/
noncomputable def Dphi (x : ℕ → ℤ) (N : ℕ) : ℝ :=
  ∫ p in torus, BPhi (Y x N p) (Y x (N + 1) p)

/-- The full claim: the exact endpoint factorization, the uniform harmonic
expansion with its truncation error, the rational weights, the bounded
corrector, the exact curvature identity and the weight-replacement error. -/
def statement : Prop :=
  (∀ (x : ℕ → ℤ) (N : ℕ) (p : ℝ × ℝ),
    1 + ‖F x N p + m x N p‖ ^ 2 =
      (alpha (Y x N p))⁻¹ * ‖1 + m x N p * beta x N p‖ ^ 2) ∧
  (∀ (x : ℕ → ℤ) (N : ℕ) (p : ℝ × ℝ), ‖beta x N p‖ ≤ Real.sqrt 2 - 1) ∧
  (∃ M : ℕ → ℝ, Summable M ∧
    ∀ (x : ℕ → ℤ) (N : ℕ) (p : ℝ × ℝ) (k : ℕ), ‖harmTerm x N p k‖ ≤ M k) ∧
  (∀ (x : ℕ → ℤ) (N : ℕ) (p : ℝ × ℝ),
    HasSum (harmTerm x N p) (Complex.log (1 + m x N p * beta x N p)) ∧
    Real.log (1 + ‖F x N p + m x N p‖ ^ 2) =
      -Real.log (alpha (Y x N p)) +
        2 * (Complex.log (1 + m x N p * beta x N p)).re) ∧
  (∀ x : ℕ → ℤ, ∃ eps : ℕ → ℝ,
    (∀ (N : ℕ) (p : ℝ × ℝ),
      |2 * (Complex.log (1 + m x N p * beta x N p) - harmPartial x N p).re| ≤
        eps N) ∧
    ∀ K : ℕ, ∑ N ∈ Finset.range K, eps N ≤ 1 / 16) ∧
  (∀ (x : ℕ → ℤ) (K : ℕ),
    ∑ N ∈ Finset.range K,
      |(∫ p in torus, 2 * (Complex.log (1 + m x N p * beta x N p)).re) -
        ∫ p in torus, 2 * (harmPartial x N p).re| ≤ 1 / 16) ∧
  (∀ (J : ℕ) (y : ℝ), 0 ≤ y →
    0 ≤ alpha y - alphaJ J y ∧ alpha y - alphaJ J y ≤ 1 / 2 ^ J / (y + 2)) ∧
  (∀ y : ℝ, 0 ≤ y →
    0 ≤ Real.log (1 + y) - Phi y ∧
    Real.log (1 + y) - Phi y ≤ Real.log 4 - 1 ∧
    HasDerivAt Phi (alpha y) y) ∧
  (∀ y z : ℝ, 0 ≤ y → 0 ≤ z → 0 ≤ BPhi y z) ∧
  (∀ (x : ℕ → ℤ) (N : ℕ),
    P x (N + 1) - P x N = A x N + 2 * (H1 x N).re - Dphi x N) ∧
  (∀ (x : ℕ → ℤ) (K : ℕ),
    ∑ N ∈ Finset.range K,
      |(∫ p in torus, alpha (Y x N p) * (Y x (N + 1) p - Y x N p)) -
        ∫ p in torus, alphaJ (Jn N) (Y x N p) * (Y x (N + 1) p - Y x N p)| ≤
      1 / 64)

end Collatz.L4848
