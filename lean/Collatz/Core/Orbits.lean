/-
Collatz/Core/Orbits.lean -- orbits, the reaching-1 predicate, and the
three conjecture forms.

Orbit iteration is mathlib's `Function.iterate`: `f^[k] n` is the
`k`-th orbit point of `n` under `f`.
-/
import Collatz.Core.Maps

namespace Collatz

/-- `ReachesOne f n`: the `f`-orbit of `n` contains 1, i.e.
`f^[k] n = 1` for some `k ≥ 0` (`k = 0` allowed: the orbit includes its
start, matching claim L25's base case). -/
def ReachesOne (f : ℕ → ℕ) (n : ℕ) : Prop :=
  ∃ k : ℕ, f^[k] n = 1

/-- The **Collatz conjecture, charter form** (the campaign's target
theorem): every positive integer's `collatzC`-orbit contains 1. -/
def CollatzConjectureC : Prop :=
  ∀ n : ℕ, 1 ≤ n → ReachesOne collatzC n

/-- The Collatz conjecture, shortcut form: every positive integer's
`collatzT`-orbit contains 1. Equivalent to `CollatzConjectureC` by
claim L25. -/
def CollatzConjectureT : Prop :=
  ∀ n : ℕ, 1 ≤ n → ReachesOne collatzT n

/-- The Collatz conjecture, Syracuse form: every odd positive integer's
`syracuse`-orbit contains 1 (oddness on ℕ forces `n ≥ 1`). Equivalent
to `CollatzConjectureC` by claim L25. -/
def CollatzConjectureSyr : Prop :=
  ∀ n : ℕ, Odd n → ReachesOne syracuse n

end Collatz
