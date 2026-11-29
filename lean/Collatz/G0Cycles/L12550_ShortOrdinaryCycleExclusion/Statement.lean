/-
Collatz/G0Cycles/L12550_ShortOrdinaryCycleExclusion/Statement.lean -- the
statement of claim L12550 (short ordinary cycle exclusion).

Wiki claim: wiki/theory/g0_cycles/L12550_short_ordinary_cycle_exclusion.
Statement field: Every primitive nontrivial positive ordinary odd cycle has at least
8192 odd phases. For 1<=K<=8191 the exact cyclic product implies
min_i x_i <= 4687852. Every odd start from 3 through 4687852 reaches
a smaller positive odd integer under the actual accelerated 3x+1 map;
strong induction therefore excludes a nontrivial cycle in that period
range. The computational conclusion is author-recorded and uses exact
integer arithmetic, with no linear-forms premise.

Rendering notes:

* An ordinary odd cycle with `K` odd phases is a `K`-periodic sequence
  `x : ℕ → ℕ` of odd (hence positive) integers with
  `x (i + 1) = syracuse (x i)`, the odd-to-odd accelerated map of
  `Collatz.Core` (`IsOrdinaryCycle`); the literal exponents are then the
  2-adic valuations `e_i = v2 (3 x_i + 1)`, so "the actual accelerated
  3x+1 map" is `syracuse`. Periodicity is `x (i + K) = x i` for all `i`.
* "Primitive" is minimal period `K` (`IsPrimitive`): no `0 < j < K` is a
  period. "Nontrivial" is that the cycle is not the fixed point 1
  (`IsNontrivial`: some phase differs from 1).
* Part 1, `shortBound`: every primitive nontrivial ordinary cycle has
  `K ≥ 8192`.
* Part 2, `minBound`: for every ordinary cycle with `1 ≤ K ≤ 8191` phases
  (primitivity and nontriviality are not needed, so this is stronger than
  the card's phrasing), `min_i x_i ≤ 4687852` is rendered as: some phase
  `x i`, `i < K`, is at most 4687852. The card's "exact cyclic product"
  is the proof of that bound, not a further assertion.
* Part 3, `smallerLanding`: every odd `n` with `3 ≤ n ≤ 4687852`
  has `j` with `syracuse^[j] n` odd and `< n`. Positivity is carried by
  oddness.
* Part 4, `reachesOne`: the strong-induction conclusion that every odd
  `n ≤ 4687852` has an orbit under `syracuse` containing 1
  (`ReachesOne syracuse n`).
* Part 5, `noShortCycle`: "therefore excludes a nontrivial cycle in that
  period range": for `1 ≤ K ≤ 8191` no primitive ordinary cycle is
  nontrivial.
* The closing remarks (computation author-recorded, exact integer
  arithmetic, no linear-forms premise) are standing remarks and add no
  mathematical assertion; the Lean proof uses no hypothesis beyond the
  statement.
-/
import Collatz.Core

namespace Collatz.L12550

/-- An ordinary odd cycle with `K` odd phases: a `K`-periodic sequence of
odd integers `x i` with `x (i + 1) = syracuse (x i)`. -/
def IsOrdinaryCycle (K : ℕ) (x : ℕ → ℕ) : Prop :=
  0 < K ∧ (∀ i, Odd (x i)) ∧ (∀ i, syracuse (x i) = x (i + 1)) ∧
    ∀ i, x (i + K) = x i

/-- Primitive: `K` is the least positive period of the cycle. -/
def IsPrimitive (K : ℕ) (x : ℕ → ℕ) : Prop :=
  ∀ j, 0 < j → j < K → ∃ i, x (i + j) ≠ x i

/-- Nontrivial: not the fixed point 1. -/
def IsNontrivial (x : ℕ → ℕ) : Prop :=
  ∃ i, x i ≠ 1

/-- Every primitive nontrivial ordinary odd cycle has at least 8192 odd
phases. -/
def shortBound : Prop :=
  ∀ (K : ℕ) (x : ℕ → ℕ), IsOrdinaryCycle K x → IsPrimitive K x → IsNontrivial x →
    8192 ≤ K

/-- For `1 ≤ K ≤ 8191` the exact cyclic product gives `min_i x_i ≤ 4687852`. -/
def minBound : Prop :=
  ∀ (K : ℕ) (x : ℕ → ℕ), 1 ≤ K → K ≤ 8191 → IsOrdinaryCycle K x →
    ∃ i, i < K ∧ x i ≤ 4687852

/-- Every odd start from 3 through 4687852 reaches a smaller positive odd
integer under the accelerated map. -/
def smallerLanding : Prop :=
  ∀ n : ℕ, Odd n → 3 ≤ n → n ≤ 4687852 →
    ∃ j : ℕ, Odd (syracuse^[j] n) ∧ syracuse^[j] n < n

/-- Strong induction: every odd start up to 4687852 reaches 1. -/
def reachesOne : Prop :=
  ∀ n : ℕ, Odd n → n ≤ 4687852 → ReachesOne syracuse n

/-- No nontrivial primitive ordinary cycle has `K` between 1 and 8191. -/
def noShortCycle : Prop :=
  ∀ (K : ℕ) (x : ℕ → ℕ), 1 ≤ K → K ≤ 8191 → IsOrdinaryCycle K x →
    IsPrimitive K x → ¬ IsNontrivial x

/-- The full claim. -/
def statement : Prop :=
  shortBound ∧ minBound ∧ smallerLanding ∧ reachesOne ∧ noShortCycle

end Collatz.L12550
