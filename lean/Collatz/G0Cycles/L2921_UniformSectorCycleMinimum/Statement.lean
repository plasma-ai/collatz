/-
Collatz/G0Cycles/L2921_UniformSectorCycleMinimum/Statement.lean -- the
statement of claim L2921 (uniform sector cycle minimum).

Wiki claim: wiki/theory/g0_cycles/L2921_uniform_sector_cycle_minimum.
Statement field: For integers n>=1 and 0<c<n/2, if
Lambda=c log(4/3)-n log(9/8)>0, then
Lambda>2^(-18433) n^(-14/3), with natural logarithms.
Consequently every nontrivial positive ordinary integer cycle
of the accelerated odd 3x+1 map, with K odd steps and minimum m,
satisfies m<(2^18433/3) K^(17/3).
No coprimality condition on the exponent totals is required.

Rendering notes:

* `n` and `c` are integers (`ℤ`); `n >= 1` is `1 ≤ n` and `0 < c < n/2`
  is `0 < c` together with `(c : ℝ) < (n : ℝ) / 2`, the half read in ℝ,
  so `n/2` is not rounded.
* `log` is the natural logarithm `Real.log`, and `Lambda` is L2919's
  `linForm n c = c log(4/3) - n log(9/8)`, a real number.
* `2^(-18433)` is the real power `(2 : ℝ) ^ (-(18433 : ℝ))`, and
  `n^(-14/3)` is `(n : ℝ) ^ (-(14/3 : ℝ))` (`Real.rpow`; here `n > 0`).
* A positive ordinary integer cycle of the accelerated odd 3x+1 map is
  L2920's `Cycle x K`: odd natural states `x i` (hence positive
  integers) with `x (i+1) = syracuse (x i)`, repeating with period
  `K > 0`. "With K odd steps" reads `K` as a period of the cycle, the
  number of odd steps around it; no primitivity is assumed, so the bound
  is stated for every period, the least one included. "Nontrivial" is
  that some state differs from 1, i.e. the cycle is not the odd fixed
  point 1.
* "Minimum m" is a natural `m` that is a state of the cycle and at most
  every state. `2^18433/3` and `K^(17/3)` are read in ℝ, the latter as
  the real power `(K : ℝ) ^ (17/3 : ℝ)`.
* "No coprimality condition on the exponent totals is required"
  describes the hypotheses: neither part assumes any coprimality, so it
  is not a separate part of `statement`.
-/
import Collatz.G0Cycles.L2919_ExplicitOneSidedLogBound.Statement
import Collatz.G0Cycles.L2920_DyadicPrvCycleExclusion.Statement

namespace Collatz.L2921

/-- The sector bound: for integers `n ≥ 1` and `0 < c < n/2` with
`Lambda > 0`, `Lambda > 2^(-18433) n^(-14/3)`. -/
def sectorBound : Prop :=
  ∀ n c : ℤ, 1 ≤ n → 0 < c → (c : ℝ) < (n : ℝ) / 2 → 0 < Collatz.L2919.linForm n c →
    (2 : ℝ) ^ (-(18433 : ℝ)) * (n : ℝ) ^ (-(14 / 3 : ℝ)) < Collatz.L2919.linForm n c

/-- The cycle minimum: every nontrivial positive ordinary integer cycle
with `K` odd steps and minimum `m` has `m < (2^18433/3) K^(17/3)`. -/
def cycleMinimum : Prop :=
  ∀ (x : ℕ → ℕ) (K : ℕ), Collatz.L2920.Cycle x K → (∃ i, x i ≠ 1) →
    ∀ m : ℕ, (∃ i, x i = m) → (∀ i, m ≤ x i) →
      (m : ℝ) < (2 : ℝ) ^ (18433 : ℕ) / 3 * (K : ℝ) ^ (17 / 3 : ℝ)

/-- The full claim: the sector bound and the cycle minimum bound. -/
def statement : Prop :=
  sectorBound ∧ cycleMinimum

end Collatz.L2921
