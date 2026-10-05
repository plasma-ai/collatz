/-
Collatz/Core/ParityVec.lean -- the parity-vector / stopping-time
skeleton (shortcut map side).

The T-orbit of `n` is determined by the parities
`v_i(n) = T^i(n) mod 2`; `a(k)` is the number of odd steps among the
first `k`. Definitions only -- the Terras algebra lives in the claim
folders that need it.

Both stopping times are `sInf` definitions with documented junk values:
`sInf ∅ = 0`, so statements about them must carry the nonemptiness
hypothesis.
-/
import Collatz.Core.Maps
import Mathlib.Order.Lattice.Nat
import Mathlib.Algebra.BigOperators.Fin

namespace Collatz

/-- Parity-vector entry `v_i(n) = T^i(n) mod 2`, for the shortcut map
`collatzT`. -/
def parityVec (n i : ℕ) : ℕ :=
  collatzT^[i] n % 2

/-- `a(k)`: the number of odd steps among the first `k` shortcut-map
steps of `n`, `a(k) = v_0(n) + ⋯ + v_{k-1}(n)`. -/
def oddSteps (n k : ℕ) : ℕ :=
  ∑ i ∈ Finset.range k, parityVec n i

/-- The dip set of `n` under the shortcut map: the positive step counts
`k` with `T^k(n) < n`. Its least element (when nonempty) is the
stopping time `σ(n)`. -/
def stoppingTimeSet (n : ℕ) : Set ℕ :=
  {k | 0 < k ∧ collatzT^[k] n < n}

/-- The **stopping time** `σ(n)`: the least `k ≥ 1` with `T^k(n) < n`.
Junk value: `sInf ∅ = 0` when no positive `k` has `T^k(n) < n` (e.g.
`n = 0` and `n = 1`); statements must carry the nonemptiness hypothesis
`(stoppingTimeSet n).Nonempty`. -/
noncomputable def stoppingTime (n : ℕ) : ℕ :=
  sInf (stoppingTimeSet n)

/-- The **total stopping time** `σ∞(n)`: the least `k` with
`T^k(n) = 1`. Junk value: `sInf ∅ = 0` when the orbit never reaches 1
(note `ReachesOne collatzT n ↔ (totalStoppingTimeSet n).Nonempty`);
statements must carry the nonemptiness hypothesis. -/
noncomputable def totalStoppingTime (n : ℕ) : ℕ :=
  sInf {k | collatzT^[k] n = 1}

end Collatz
