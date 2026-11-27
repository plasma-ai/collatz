/-
Collatz/G2Divergence/L4823_LagCollisionPriceAndFiniteLifts/Statement.lean -- the statement of claim L4823 (lag collisions price logarithmic mass; finite lifts vary the source).

Wiki claim: wiki/theory/g2_divergence/L4823_lag_collision_price_and_finite_lifts.
Statement field: For any integer tape x_0,...,x_(N-1), N>=1, put F_N=sum_(t<N)s^t u^(x_t),
M_N=integral log(1+|F_N|^2), a(h,delta)=#{t:0<=t<t+h<N,
x_(t+h)-x_t=delta}, and P_N=sum_(h=1)^(N-1)sum_delta binom(a(h,delta),2).
With normalized Haar measure on the two-torus, E_N=integral |F_N|^4
=2N^2-N+4P_N and M_N>=(N^2/E_N)log(1+E_N/N).
Consequently M_N<=C, C>0, forces
P_N>=[N^2/(4C)]log(1+N)-N^2/2+N/4.
For the shortcut map with odd a>=3 and c in {-1,1}, fix M>=N and
0<=r<2^M. All positive lifts n_m=r+2^M m have the same first M parities.
All but at most binom(N,3) positive integers m have P_N(n_m)=0, hence
M_N(n_m)>=(N/(2N-1))log(2N).
This varying-source conclusion does not refute a cofinal bound C(n,V)
for each fixed ordinary source.

Rendering notes:

* A tape is `x : ℕ → ℤ` of which only `x 0, ..., x (N - 1)` are read,
  which is the same as an integer tape of length `N`. `F_N` is
  `tapeF N x θ φ = ∑ t < N, (e θ)^t * (e φ)^(x t)` with
  `s = e θ`, `u = e φ`, `e θ = exp (2 π i θ)` (`zpow` for the integer
  exponent `x t`).
* The two-torus with normalized Haar measure is the unit square
  `(0, 1] × (0, 1]` parametrizing `(s, u)` by `(e θ, e φ)`, with
  Lebesgue measure (`torus`, a product of restrictions of `volume` to
  `Ioc 0 1`, of total mass one); it is the pushforward of Haar measure
  of `S¹ × S¹`. `M_N` is `logMass`, `E_N` is `energy`, with
  `|F_N|^2` and `|F_N|^4` as `‖F_N‖ ^ 2` and `‖F_N‖ ^ 4`.
* `a(h, δ)` is `lagCount N x h δ`, the card of the filter
  `t + h < N ∧ x (t + h) - x t = δ` of `range N`; `P_N` is
  `collisions N x`, with `∑ h ∈ Ico 1 N` for `h = 1..N-1` and the sum
  over `δ ∈ ℤ` a `finsum` (its support is finite).
* The first three clauses of `statement` are the exact energy identity
  with the mass bound, the price consequence (`C : ℝ`, `0 < C`), and
  the finite-lift clause; all parts are universally quantified as in
  the card, `N ≥ 1` throughout.
* The shortcut map `T_{a,c}` is `shortcut a c : ℤ → ℤ` (`x / 2` for
  even `x`, `(a x + c) / 2` for odd `x`; the division is exact for
  `Int` division) and the tape of `n` is `shortcutTape a c n t = T^[t] n`.
  Odd `a ≥ 3` is `Odd a ∧ 3 ≤ a` with `a : ℤ`; `c ∈ {-1, 1}`; `M` is
  `M`, `r : ℕ` with `r < 2 ^ M`, lift `n_m = r + 2 ^ M * m`.
* "All positive lifts `n_m` (m a natural number) have the same first
  `M` parities" is: for each `m : ℕ` with `0 < n_m`, the tapes of
  `n_m` and of `r` agree mod 2 at all `t < M`.
* "All but at most `binom(N, 3)` positive integers `m` have
  `P_N(n_m) = 0`" is: some finite set `S` of at most `N.choose 3`
  naturals is such that every positive `m ∉ S` has `P_N(n_m) = 0`
  and, "hence", also `M_N(n_m) ≥ N / (2N - 1) * log (2N)`.
* The last sentence of the statement field, that this conclusion does
  not refute a cofinal bound `C(n, V)` for a fixed ordinary source, is
  an interpretive remark on the scope of the preceding conclusions (no
  quantity `C(n, V)` or notion of cofinal bound is defined by the
  claim); it has no mathematical content to state and is not
  rendered.
-/
import Mathlib

open MeasureTheory Finset Set

namespace Collatz.L4823

/-- The character `e θ = exp (2 π i θ)` of the circle. -/
noncomputable def e (θ : ℝ) : ℂ := Complex.exp (2 * Real.pi * Complex.I * θ)

/-- Normalized Haar measure of the two-torus in the unit-square
parametrization `(θ, φ) ↦ (e θ, e φ)`. -/
noncomputable def torus : Measure (ℝ × ℝ) :=
  (volume.restrict (Ioc (0 : ℝ) 1)).prod (volume.restrict (Ioc (0 : ℝ) 1))

/-- `F_N = ∑_{t<N} s^t u^(x_t)` at `s = e θ`, `u = e φ`. -/
noncomputable def tapeF (N : ℕ) (x : ℕ → ℤ) (θ φ : ℝ) : ℂ :=
  ∑ t ∈ range N, e θ ^ t * e φ ^ (x t)

/-- `M_N = ∫ log (1 + |F_N|^2)`. -/
noncomputable def logMass (N : ℕ) (x : ℕ → ℤ) : ℝ :=
  ∫ p, Real.log (1 + ‖tapeF N x p.1 p.2‖ ^ 2) ∂torus

/-- `E_N = ∫ |F_N|^4`. -/
noncomputable def energy (N : ℕ) (x : ℕ → ℤ) : ℝ :=
  ∫ p, ‖tapeF N x p.1 p.2‖ ^ 4 ∂torus

/-- `a(h, δ) = #{t : 0 ≤ t < t + h < N, x_(t+h) - x_t = δ}`. -/
def lagCount (N : ℕ) (x : ℕ → ℤ) (h : ℕ) (δ : ℤ) : ℕ :=
  ((range N).filter fun t => t + h < N ∧ x (t + h) - x t = δ).card

/-- `P_N = ∑_{h=1}^{N-1} ∑_δ binom(a(h, δ), 2)`. -/
noncomputable def collisions (N : ℕ) (x : ℕ → ℤ) : ℕ :=
  ∑ h ∈ Ico 1 N, ∑ᶠ δ : ℤ, (lagCount N x h δ).choose 2

/-- The shortcut map `T_{a,c}`: `x / 2` for even `x`, `(a x + c) / 2`
for odd `x`. -/
def shortcut (a c : ℤ) (x : ℤ) : ℤ :=
  if x % 2 = 0 then x / 2 else (a * x + c) / 2

/-- The tape `x_t = T_{a,c}^t n` of a seed `n`. -/
def shortcutTape (a c : ℤ) (n : ℤ) (t : ℕ) : ℤ :=
  (shortcut a c)^[t] n

/-- Claim L4823: the exact energy identity and mass bound, the
collision price, and the finite-lift lemma. -/
def statement : Prop :=
  (∀ (N : ℕ) (x : ℕ → ℤ), 1 ≤ N →
    energy N x = 2 * (N : ℝ) ^ 2 - N + 4 * (collisions N x : ℝ) ∧
    logMass N x ≥ ((N : ℝ) ^ 2 / energy N x) * Real.log (1 + energy N x / N)) ∧
  (∀ (N : ℕ) (x : ℕ → ℤ) (C : ℝ), 1 ≤ N → 0 < C → logMass N x ≤ C →
    (collisions N x : ℝ) ≥
      ((N : ℝ) ^ 2 / (4 * C)) * Real.log (1 + N) - (N : ℝ) ^ 2 / 2 + (N : ℝ) / 4) ∧
  (∀ (a c : ℤ), Odd a → 3 ≤ a → (c = 1 ∨ c = -1) →
    ∀ (N M r : ℕ), 1 ≤ N → N ≤ M → r < 2 ^ M →
      (∀ m : ℕ, 0 < (r : ℤ) + 2 ^ M * m → ∀ t < M,
        shortcutTape a c ((r : ℤ) + 2 ^ M * m) t % 2 = shortcutTape a c r t % 2) ∧
      ∃ S : Finset ℕ, S.card ≤ N.choose 3 ∧
        ∀ m : ℕ, 0 < m → m ∉ S →
          collisions N (shortcutTape a c ((r : ℤ) + 2 ^ M * m)) = 0 ∧
          logMass N (shortcutTape a c ((r : ℤ) + 2 ^ M * m)) ≥
            ((N : ℝ) / (2 * N - 1)) * Real.log (2 * N))

end Collatz.L4823
