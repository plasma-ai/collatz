/-
Collatz/SpinePotential/L529_NoDivergentOrbit/Statement.lean -- the
statement of claim L529 (no divergent orbit; the G-div shell). OPEN:
statement only, no claim.

Wiki claim: collatz/theory/spine_potential/L529_no_divergent_orbit.
Statement field: no positive T-orbit diverges -- there is no n >= 1
with T^k(n) -> infinity. [map: T]

`DivergentOrbit` is the divergence notion the spine shells share
(claims L315, L527, L528 consume it from here): the orbit tends to
infinity in the filter sense (`Filter.atTop`), i.e. it eventually
exceeds every bound.
-/
import Collatz.Core
import Mathlib.Order.Filter.AtTopBot.Defs

namespace Collatz.L529

/-- Divergence: the `T`-orbit of `n` tends to infinity
(`T^k(n) → ∞`). -/
def DivergentOrbit (n : ℕ) : Prop :=
  Filter.Tendsto (fun k => collatzT^[k] n) Filter.atTop Filter.atTop

/-- **L529 (no divergent orbit; G-div).** No positive `T`-orbit
diverges. -/
def statement : Prop :=
  ∀ n : ℕ, 1 ≤ n → ¬ DivergentOrbit n

end Collatz.L529
