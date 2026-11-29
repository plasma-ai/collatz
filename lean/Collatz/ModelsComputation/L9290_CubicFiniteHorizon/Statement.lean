/-
Collatz/ModelsComputation/L9290_CubicFiniteHorizon/Statement.lean -- the
statement of claim L9290 (censored cubic inequality through a uniform
finite horizon).

Wiki claim: wiki/theory/models_computation/annular_gluing/L9290_cubic_finite_horizon.
Statement field: For every positive odd integer p>1, with odd 3n+1 orbit n_t, cumulative valuation A_t, and first-descent time sigma(p) in the positive integers or infinity, p^3-(2^A_t/3^t)*min(p,n_t)^3>=p*t for every integer 0<=t<=min(2965,sigma(p)). The first-descent endpoint is included when it lies in this interval.

Rendering notes:

* The "odd 3n+1 orbit" is the Syracuse orbit `n_t = syracuse^[t] p` (`Collatz.syracuse`, the odd part of `3n+1`)
  (`orbit p t`, with `n_0 = p`), and the cumulative valuation is
  `A_t = SUM_{i<t} v2(3 n_i + 1)` (`cumVal p t`, `A_0 = 0`), so that
  `n_{i+1} = (3 n_i + 1) / 2^{v2(3 n_i + 1)}`.
* The first-descent time `sigma(p)` is the least `t >= 1` with
  `n_t < p`, valued in `ℕ∞` with `⊤` for "infinity" (`firstDescent p`,
  the infimum of the set of such `t`, empty infimum `⊤`).
* "`0 <= t <= min(2965, sigma(p))`" is `(t : ℕ∞) <= min 2965 (firstDescent p)`
  for `t : ℕ`; the endpoint `t = sigma(p)` is included by the
  non-strict inequality.
* The inequality is read in `ℚ`, with `min(p, n_t)` the natural-number
  minimum cast to `ℚ`.
-/
import Collatz.Core
import Mathlib

namespace Collatz.L9290

/-- `n_t`: the `t`-th point of the Syracuse (odd 3n+1) orbit of `p`,
`n_0 = p`. -/
def orbit (p t : ℕ) : ℕ :=
  syracuse^[t] p

/-- `A_t`: the cumulative valuation `SUM_{i<t} v2(3 n_i + 1)`. -/
def cumVal (p t : ℕ) : ℕ :=
  ∑ i ∈ Finset.range t, padicValNat 2 (3 * orbit p i + 1)

/-- `sigma(p)`: the least `t >= 1` with `n_t < p`, `⊤` if there is none. -/
noncomputable def firstDescent (p : ℕ) : ℕ∞ :=
  sInf ((fun t : ℕ => (t : ℕ∞)) '' {t : ℕ | 1 ≤ t ∧ orbit p t < p})

/-- The claim: the censored cubic inequality through time
`min(2965, sigma(p))`, endpoint included. -/
def statement : Prop :=
  ∀ p : ℕ, Odd p → 1 < p → ∀ t : ℕ, (t : ℕ∞) ≤ min 2965 (firstDescent p) →
    (p : ℚ) ^ 3 - (2 : ℚ) ^ cumVal p t / 3 ^ t * ((min p (orbit p t) : ℕ) : ℚ) ^ 3
      ≥ p * t

end Collatz.L9290
