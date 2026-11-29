/-
Collatz/ModelsComputation/L7000_QuarterHorizonReferenceDecay/Statement.lean
-- the statement of claim L7000 (quarter-horizon reference decay).

Wiki claim: wiki/theory/models_computation/pair_trace/L7000_quarter_horizon_reference_decay.
Statement field: Let T(x)=x/2 for even positive integers and (3x+1)/2 for odd ones.
Fix N=2^k, k>=1, I_N={N+1,...,2N}, t>=0, x_u(m)=T^u(m), and
tau_m=min{u>=1:x_u(m)<m}, with infinity allowed. Define
p_0(x,m)=1_(x>=m) and p_(l+1)(x,m)=1_(x>=m)*
(p_l(x/2,m)+p_l((3x+1)/2,m))/2 on rational x.
For every L>=1 choose, separately for each m with tau_m>t, an integer
j_m(L) in [0,floor(L/4)]. Put
M(t,L)=sum_(m in I_N,tau_m>t) 1_(tau_m>t+j_m(L))*
p_(L-j_m(L))(x_(t+j_m(L))(m),m).
There exist finite C_(N,t)>0 and rho_N in (0,1), independent of L
and all these choices, such that M(t,L)<=C_(N,t)*rho_N^L.
No assertion of a bound on C_(N,t) uniform in t is made.

Rendering notes:

* `T` is the corpus shortcut map `collatzT` on `ℕ`; `x_u(m)` is
  `collatzT^[u] m`. `tau m : ℕ∞` is `Nat.find` of the first `u ≥ 1` with
  `x_u(m) < m` when one exists and `⊤` otherwise; `tau_m > t` is
  `(t : ℕ∞) < tau m`.
* `p m l x` is the recursion `p_l(x, m)` on `x : ℚ`, real-valued (its
  values are rationals); `1_(x ≥ m)` is the `if` on `(m : ℚ) ≤ x`.
* The choice `j_m(L)` is a function `j : ℕ → ℕ → ℕ` of `m` and `L`; the
  constraint `j m L ≤ L / 4` (natural floor division) is required only
  for `m ∈ I_N` with `tau_m > t` and `L ≥ 1`, the data the card lets the
  choice depend on. Values of `j` elsewhere are unconstrained and do not
  enter `M`.
* `M t L` is the sum over the filtered finite set
  `{m ∈ I_N : tau_m > t}` of the indicator `1_(tau_m > t + j_m(L))`
  times `p_(L - j_m(L))(x_(t+j_m(L))(m), m)`.
* `N = 2^k` with `1 ≤ k`; `ρ` is chosen after `k` and before `t`, so
  the rate depends on `N` alone, and `C` after `t`; both come before `j`
  and `L`, so they are independent of `L` and of every choice;
  `C > 0` is a real number (finite), `0 < ρ < 1`.
  The bound is asserted for every `L ≥ 1`.
-/
import Mathlib
import Collatz.Core

namespace Collatz.L7000

/-- The first time `u ≥ 1` with `x_u(m) < m`, `⊤` when there is none. -/
noncomputable def tau (m : ℕ) : ℕ∞ := by
  classical
  exact if h : ∃ u : ℕ, 1 ≤ u ∧ collatzT^[u] m < m then ((Nat.find h : ℕ) : ℕ∞) else ⊤

/-- The killed fair reference `p_l(x, m)`. -/
noncomputable def p (m : ℕ) : ℕ → ℚ → ℝ
  | 0, x => if (m : ℚ) ≤ x then 1 else 0
  | l + 1, x =>
    if (m : ℚ) ≤ x then (p m l (x / 2) + p m l ((3 * x + 1) / 2)) / 2 else 0

/-- The revealed-prefix sum `M(t, L)` over `I_N` for the choice `j`. -/
noncomputable def M (N t : ℕ) (j : ℕ → ℕ → ℕ) (L : ℕ) : ℝ := by
  classical
  exact ∑ m ∈ (Finset.Icc (N + 1) (2 * N)).filter (fun m => (t : ℕ∞) < tau m),
    if ((t + j m L : ℕ) : ℕ∞) < tau m then
      p m (L - j m L) ((collatzT^[t + j m L] m : ℕ) : ℚ)
    else 0

/-- The full claim: for every `N = 2^k` there is `ρ ∈ (0, 1)`, and for
every `t` a `C > 0`, bounding `M(t, L)` by `C ρ^L` for every admissible
choice. -/
def statement : Prop :=
  ∀ k : ℕ, 1 ≤ k → ∃ ρ : ℝ, 0 < ρ ∧ ρ < 1 ∧ ∀ t : ℕ, ∃ C : ℝ, 0 < C ∧
    ∀ j : ℕ → ℕ → ℕ,
      (∀ m ∈ Finset.Icc (2 ^ k + 1) (2 * 2 ^ k), (t : ℕ∞) < tau m →
        ∀ L : ℕ, 1 ≤ L → j m L ≤ L / 4) →
      ∀ L : ℕ, 1 ≤ L → M (2 ^ k) t j L ≤ C * ρ ^ L

end Collatz.L7000
