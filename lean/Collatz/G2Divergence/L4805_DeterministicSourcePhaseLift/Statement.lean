/-
Collatz/G2Divergence/L4805_DeterministicSourcePhaseLift/Statement.lean -- the statement of
claim L4805 (deterministic source-phase lift and its logarithmic baseline).

Wiki claim: wiki/theory/g2_divergence/L4805_deterministic_source_phase_lift.
Statement field: For a positive integer orbit of T_a,c(x)=x/2 on even x and (a*x+c)/2
on odd x, where a>=3 is odd and c is 1 or -1, let o_t count odd steps
before t, n=x_0, F_N=sum_(0<=t<N)s^t*u^x_t,
A_(N,t)=2^(N-t)*a^o_t for 0<=t<=N, and P_N=sum_(t<N)s^t*u^x_t*v^A_(N,t).
Then P_N(s,u,1)=F_N(s,u), s*Lhat(P_N)=P_N+s^N*u^x_N*v^a^o_N-u^n*v^2^N,
and P_(N+1)=P_N(s,u,v^2)+s^N*u^x_N*v^(2*a^o_N), with
Lhat(u^x*v^A)=u^T_a,c(x)*v^(a^(x mod 2)*A/2) on the finite even-A support.
The first N+1 states from n+2^N*h, h>=0 integer, are x_t+h*A_(N,t).
Normalized torus moments satisfy integral |P_N|^2=N and
integral |P_N|^4=2*N^2-N. Writing W_N=integral log(1+|P_N|^2),
W_N/log N tends to 1 as N tends to infinity. This limit also holds
for any deterministic choice of integer tapes and odd multiplier at each N,
with A_(N,t) defined by their parity counts; forcing is asserted only for orbits.
No additive bound W_N=log N+O(1) is asserted.

Rendering notes:

* `Laur` is the ring of Laurent polynomials in `(s, u, v)`: finitely
  supported coefficients on exponent vectors `(i, j, k) : ℤ × ℤ × ℤ`,
  with `mono i j k` the monomial `s^i u^j v^k`. `P_N(s, u, 1)` and
  `P_N(s, u, v^2)` are `vPow 0` and `vPow 2` of `P_N`, the substitutions
  `v ↦ v^m` on exponent vectors; `s * Lhat(P_N)` is the ring product with
  `mono 1 0 0`.
* The orbit is `orbit a c n t = T_{a,c}^t(n)` on `ℤ` (`step` is `T_{a,c}`,
  with `x / 2` exact on the branches it is applied to), `n` positive,
  `a ≥ 3` odd and `c = 1 ∨ c = -1`. `o_t` is `oddCount x t`, the number
  of `i < t` with `x i` odd; `A_{N,t}` is `srcExp x a N t`; `F_N` is
  `srcF` and `P_N` is `liftP`, all defined for an arbitrary integer tape
  `x : ℕ → ℤ` so the same objects serve the orbit and the deterministic
  claims, and the orbit claims use `x = orbit a c n`.
* `Lhat` is the linear extension to `Laur` of the monomial rule, acting
  on `(u, v)` and leaving `s` alone; a monomial with odd `v`-exponent is
  sent to `0`. The monomial rule is stated as the conjunct on even `A`;
  that `P_N` is supported on even `v`-exponents is its own conjunct
  (`∀ k ∈ (liftP ..).support, Even k.2.2`), so `Lhat` meets no odd
  exponent on `P_N`. `a^(x mod 2)` is `a ^ (x % 2).toNat`.
* "The first `N+1` states from `n + 2^N h`" are the orbit values at
  `t = 0, …, N`, with `h : ℕ`.
* The torus is `UnitAddCircle ^ 3` with the product of the normalized
  Haar measures (`torusMeasure`, a probability measure), and a point
  `(θ₁, θ₂, θ₃)` stands for `(s, u, v) = (e(θ₁), e(θ₂), e(θ₃))`,
  `e = fourier 1`; `evalAt` evaluates a Laurent polynomial there. The
  moments are `∫ ‖P_N‖^2` and `∫ ‖P_N‖^4` over that measure and `W` is
  `∫ log (1 + ‖P_N‖^2)`, both as real integrals.
* The deterministic claim quantifies over an integer tape `tape N` and an
  odd integer multiplier `mult N` for each `N`; the parity counts of the
  tape define `A_{N,t}` through `oddCount`. The multiplier is any odd
  integer, which includes the orbit multipliers `a ≥ 3`; no relation
  between the tapes of different `N` is assumed. `W_N / log N` is the
  real quotient, and the limit is along `N : ℕ`.
-/
import Mathlib.Analysis.Fourier.AddCircle
import Mathlib.Algebra.MonoidAlgebra.Basic
import Mathlib.Analysis.SpecialFunctions.Log.Basic

open MeasureTheory AddCircle Filter Topology

namespace Collatz.L4805

/-- Laurent polynomials in `(s, u, v)` over `ℂ`, on exponent vectors
`(i, j, k)` for `s^i u^j v^k`. -/
abbrev Laur : Type := AddMonoidAlgebra ℂ (ℤ × ℤ × ℤ)

/-- The monomial `s^i u^j v^k`. -/
noncomputable def mono (i j k : ℤ) : Laur :=
  AddMonoidAlgebra.single (i, j, k) 1

/-- The map `T_{a,c}`: `x / 2` on even `x`, `(a x + c) / 2` on odd `x`. -/
def step (a c x : ℤ) : ℤ :=
  if x % 2 = 0 then x / 2 else (a * x + c) / 2

/-- The orbit `x_t = T_{a,c}^t(n)`. -/
def orbit (a c n : ℤ) (t : ℕ) : ℤ :=
  (step a c)^[t] n

/-- `o_t`: the number of odd entries of the tape `x` before `t`. -/
def oddCount (x : ℕ → ℤ) (t : ℕ) : ℕ :=
  ((Finset.range t).filter fun i => x i % 2 = 1).card

/-- `A_{N,t} = 2^(N-t) a^{o_t}`. -/
def srcExp (x : ℕ → ℤ) (a : ℤ) (N t : ℕ) : ℤ :=
  2 ^ (N - t) * a ^ oddCount x t

/-- `F_N = ∑_{t<N} s^t u^{x_t}`. -/
noncomputable def srcF (x : ℕ → ℤ) (N : ℕ) : Laur :=
  ∑ t ∈ Finset.range N, mono t (x t) 0

/-- `P_N = ∑_{t<N} s^t u^{x_t} v^{A_{N,t}}`. -/
noncomputable def liftP (x : ℕ → ℤ) (a : ℤ) (N : ℕ) : Laur :=
  ∑ t ∈ Finset.range N, mono t (x t) (srcExp x a N t)

/-- The substitution `v ↦ v^m`. -/
noncomputable def vPow (m : ℤ) (f : Laur) : Laur :=
  AddMonoidAlgebra.ofCoeff
    (Finsupp.mapDomain (fun k : ℤ × ℤ × ℤ => (k.1, k.2.1, m * k.2.2)) f.coeff)

/-- The lifted branch action `Lhat`, linear, `u^x v^A ↦
u^{T(x)} v^{a^(x mod 2) A / 2}` on even `A` (and `0` on odd `A`). -/
noncomputable def Lhat (a c : ℤ) (f : Laur) : Laur :=
  f.coeff.sum fun k co =>
    if Even k.2.2 then
      AddMonoidAlgebra.single (k.1, step a c k.2.1, a ^ (k.2.1 % 2).toNat * (k.2.2 / 2)) co
    else 0

/-- The normalized Haar measure on the torus `UnitAddCircle ^ 3`. -/
noncomputable def torusMeasure : Measure (UnitAddCircle × UnitAddCircle × UnitAddCircle) :=
  haarAddCircle.prod (haarAddCircle.prod haarAddCircle)

/-- The value of a Laurent polynomial at the torus point
`(s, u, v) = (e θ₁, e θ₂, e θ₃)`. -/
noncomputable def evalAt (f : Laur) (ω : UnitAddCircle × UnitAddCircle × UnitAddCircle) : ℂ :=
  f.coeff.sum fun k co =>
    co * (fourier k.1 ω.1 * fourier k.2.1 ω.2.1 * fourier k.2.2 ω.2.2)

/-- `W_N = ∫ log (1 + |P_N|^2)` over the torus. -/
noncomputable def W (x : ℕ → ℤ) (a : ℤ) (N : ℕ) : ℝ :=
  ∫ ω, Real.log (1 + ‖evalAt (liftP x a N) ω‖ ^ 2) ∂torusMeasure

/-- The statement of L4805. -/
def statement : Prop :=
  ∀ (a c n : ℤ), 3 ≤ a → Odd a → (c = 1 ∨ c = -1) → 0 < n →
    (∀ N : ℕ,
      vPow 0 (liftP (orbit a c n) a N) = srcF (orbit a c n) N ∧
      mono 1 0 0 * Lhat a c (liftP (orbit a c n) a N) =
        liftP (orbit a c n) a N
          + mono N (orbit a c n N) (a ^ oddCount (orbit a c n) N)
          - mono 0 n (2 ^ N) ∧
      liftP (orbit a c n) a (N + 1) =
        vPow 2 (liftP (orbit a c n) a N)
          + mono N (orbit a c n N) (2 * a ^ oddCount (orbit a c n) N) ∧
      (∀ k ∈ (liftP (orbit a c n) a N).coeff.support, Even k.2.2) ∧
      (∀ x A : ℤ, Even A →
        Lhat a c (mono 0 x A) = mono 0 (step a c x) (a ^ (x % 2).toNat * (A / 2))) ∧
      (∀ (h : ℕ) (t : ℕ), t ≤ N →
        orbit a c (n + 2 ^ N * h) t =
          orbit a c n t + h * srcExp (orbit a c n) a N t) ∧
      ∫ ω, ‖evalAt (liftP (orbit a c n) a N) ω‖ ^ 2 ∂torusMeasure = (N : ℝ) ∧
      ∫ ω, ‖evalAt (liftP (orbit a c n) a N) ω‖ ^ 4 ∂torusMeasure
        = 2 * (N : ℝ) ^ 2 - N) ∧
    Tendsto (fun N : ℕ => W (orbit a c n) a N / Real.log N) atTop (𝓝 1) ∧
    ∀ (tape : ℕ → ℕ → ℤ) (mult : ℕ → ℤ), (∀ N, Odd (mult N)) →
      Tendsto (fun N : ℕ => W (tape N) (mult N) N / Real.log N) atTop (𝓝 1)

end Collatz.L4805
