/-
Collatz/G0Cycles/L2920_DyadicPrvCycleExclusion/Statement.lean -- the
statement of claim L2920 (dyadic P/R/V cycle exclusion).

Wiki claim: wiki/theory/g0_cycles/L2920_dyadic_prv_cycle_exclusion.
Statement field: Let H be a nonnegative integer, b=2^H, and
J_H={h in Z:b<=h<2b, h=3 mod4, 3h+1>=4b}.
There is no positive ordinary integer cycle of the accelerated
odd 3x+1 map which meets J_H, whose odd states are all below 4b,
and whose every literal first return to J_H has valuation word
P=(1,2), R=(1,3,1), or V=(1,3,1,1).
The result permits arbitrarily many of the integral folds in L2914.
Moreover, every partial quotient of the regular continued fraction
of log_2(3) that follows a convergent with denominator at most
(5/2)2^327680 is less than 2^32; the largest is 698813.

Rendering notes:

* A positive ordinary integer cycle of the accelerated odd 3x+1 map is
  a sequence `x : ℕ → ℕ` of odd states with `x (i+1) = syracuse (x i)`
  (`syracuse` is the odd-to-odd map `(3x+1)/2^{v2(3x+1)}` of
  `Collatz.Core`) that repeats with some period `K > 0` (`Cycle`). Its
  states are odd natural numbers, hence positive integers. No
  primitivity is assumed: `K` is any period, not necessarily the least.
* `H` is a natural number, `b = 2^H`, and `J_H`, the literal first
  return and its valuation word are those of L2914's statement
  (`Collatz.L2914.J`, `retWord`): the first return from a state `x_i`
  in `J_H` is the least `j > 0` with `x_(i+j)` in `J_H`, and its word
  lists the 2-adic valuations `v2(3x+1)` of the states
  `x_i, ..., x_(i+j-1)`. "Which meets J_H, whose odd states are all
  below 4b, and whose every literal first return to J_H has valuation
  word P, R or V" is L2914's `ReturnWords H x`, with
  `P = wordP = [1,2]`, `R = wordR = [1,3,1]`, `V = wordV = [1,3,1,1]`.
* "The result permits arbitrarily many of the integral folds in L2914"
  describes the hypotheses: `noCycle` assumes no bound on the number of
  folded vertices, so it is not a separate part of `statement`.
* `log_2(3)` is `Real.logb 2 3`, and its regular continued fraction is
  Mathlib's `GenContFract.of (Real.logb 2 3)`: its `n`-th convergent has
  denominator `dens n` (the continuant `q_n`, so `dens 0 = 1`), and the
  partial quotient that follows that convergent is `a_(n+1)`, the entry
  `partDens.get? n`. "Every partial quotient that follows a convergent
  with denominator at most (5/2)2^327680 is less than 2^32" is
  `digitBound`; "the largest is 698813" is `digitMax`: every such
  partial quotient is at most 698813, and one of them equals it. The
  bounds are read in ℝ.
-/
import Mathlib
import Collatz.G0Cycles.L2914_UnguardedIntegralReturnFold.Statement

namespace Collatz.L2920

open Collatz.L2914

/-- A positive ordinary integer cycle of the accelerated odd 3x+1 map:
odd states, each the Syracuse image of the previous one, repeating with
period `K > 0`. -/
structure Cycle (x : ℕ → ℕ) (K : ℕ) : Prop where
  period_pos : 0 < K
  odd : ∀ i, Odd (x i)
  step : ∀ i, x (i + 1) = syracuse (x i)
  periodic : ∀ i, x (i + K) = x i

/-- No such cycle meets `J_H`, has all its states below `4b` and has
every literal first return to `J_H` with word `P`, `R` or `V`. -/
def noCycle : Prop :=
  ∀ (H : ℕ) (x : ℕ → ℕ) (K : ℕ), Cycle x K → ¬ ReturnWords H x

/-- The cap `(5/2) 2^327680` on the convergent denominators. -/
noncomputable def capQ : ℝ :=
  5 / 2 * 2 ^ 327680

/-- Every partial quotient of `log_2(3)` that follows a convergent with
denominator at most `(5/2) 2^327680` is less than `2^32`. -/
def digitBound : Prop :=
  ∀ (n : ℕ) (a : ℝ), (GenContFract.of (Real.logb 2 3)).dens n ≤ capQ →
    (GenContFract.of (Real.logb 2 3)).partDens.get? n = some a → a < 2 ^ 32

/-- The largest of these partial quotients is `698813`: each is at most
`698813`, and one of them equals it. -/
def digitMax : Prop :=
  (∀ (n : ℕ) (a : ℝ), (GenContFract.of (Real.logb 2 3)).dens n ≤ capQ →
    (GenContFract.of (Real.logb 2 3)).partDens.get? n = some a → a ≤ 698813) ∧
  ∃ n : ℕ, (GenContFract.of (Real.logb 2 3)).dens n ≤ capQ ∧
    (GenContFract.of (Real.logb 2 3)).partDens.get? n = some 698813

/-- The full claim: the cycle exclusion and the two continued-fraction
clauses. -/
def statement : Prop :=
  noCycle ∧ digitBound ∧ digitMax

end Collatz.L2920
