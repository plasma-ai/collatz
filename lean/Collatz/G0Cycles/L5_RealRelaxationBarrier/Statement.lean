/-
Collatz/G0Cycles/L5_RealRelaxationBarrier/Statement.lean -- the statement
of claim L5 (real-relaxation barrier).

Wiki claim: wiki/theory/g0_cycles/L5_real_relaxation_barrier.
Statement field: For the shortcut map T (whose positive cycles satisfy the
product identity of L3): for every real floor B >= 1 there are infinitely
many pairs (n, k) of positive integers with 2^n > 3^k admitting
real numbers x_1, ..., x_k >= B with prod_{j=1}^{k}
(1 + 1/(3 x_j)) = 2^n / 3^k. One may take x_1 = ... = x_k, and
every sufficiently large upper continued-fraction convergent n/k
of log_2 3 works. Consequence: no exclusion argument built solely
from the cycle identity over R, the floor x_j >= B, and any family
of TRUE Archimedean lower bounds (|2^n 3^{-k} - 1| >= f(k) or
|n log 2 - k log 3| >= g(k), Baker-type or hypothetical) can rule
out cycles uniformly in k; uniform exclusion must consume
integrality/divisibility ((2^n - 3^k) | rho), orbit-realizability,
or the positional structure of rho. Position-using arguments are
NOT barred. [map: shortcut T]

Rendering notes:

* The parenthetical "whose positive cycles satisfy the product identity
  of L3" is L3's clause (i), `Collatz.L3.productIdentity`, carried as a
  conjunct; L3 states it for every finite nonzero shortcut traversal,
  positive cycles included.
* A pair `(n, k)` is `p : ℕ × ℕ` with `n = p.1`, `k = p.2`;
  "positive integers with 2^n > 3^k" is `0 < n ∧ 0 < k ∧ 3^k < 2^n`
  over ℕ. The reals `x_1, ..., x_k` are `x : Fin k → ℝ` (`x_j` is
  `x ⟨j-1, _⟩`), and the product and `2^n / 3^k` are read in ℝ.
  "Infinitely many pairs" is `Set.Infinite` of the set of such pairs.
* "One may take x_1 = ... = x_k" is stated as its own part: infinitely
  many pairs admit a constant witness `fun _ => c`.
* The convergents of `log_2 3` are Mathlib's `(Real.logb 2 3).convergent j`
  (the continued-fraction convergents, equal to
  `(GenContFract.of (Real.logb 2 3)).convs j`); the convergent `n/k` is
  the reduced fraction, `n = num` (positive at an upper convergent) and
  `k = den`. "Upper" is `log_2 3 < convergent j`. "Every sufficiently
  large upper convergent works" is: for every floor `B ≥ 1` there is an
  index `N` such that every upper convergent of index `j ≥ N` carries a
  constant witness above `B`. So that the clause is not vacuous, the
  statement also records that upper convergents occur at arbitrarily
  large indices (step 2 of the card's proof).
* The consequence is rendered as its mathematical content: for every
  floor `B ≥ 1` and every pair of bound families `f, g : ℕ → ℝ` that
  are TRUE, i.e. `f k ≤ |2^n 3^{-k} - 1|` and
  `g k ≤ |n log 2 - k log 3|` for all positive integers `n, k`, the
  constraint system (the identity over ℝ, the floor, `2^n > 3^k`, and
  both bounds) has a solution at pairs with arbitrarily large `k`, so
  no contradiction derived from that system alone can exclude cycles
  uniformly in `k`. `log` is the natural logarithm.
* "Uniform exclusion must consume integrality/divisibility, orbit-
  realizability, or the positional structure of rho" and "Position-using
  arguments are NOT barred" are interpretive commentary on which
  constraints the relaxation drops; they assert no further mathematical
  content and have no formal counterpart.
-/
import Collatz.G0Cycles.L3_CycleProductIdentity.Statement
import Mathlib.Analysis.SpecialFunctions.Log.Base
import Mathlib.NumberTheory.DiophantineApproximation.ContinuedFractions

namespace Collatz.L5

/-- Real numbers `x_1, ..., x_k ≥ B` with
`prod_{j=1}^{k} (1 + 1/(3 x_j)) = 2^n / 3^k`. -/
def IsRealWitness (B : ℝ) (n k : ℕ) (x : Fin k → ℝ) : Prop :=
  (∀ j, B ≤ x j) ∧ ∏ j, (1 + 1 / (3 * x j)) = (2 : ℝ) ^ n / 3 ^ k

/-- A pair `(n, k)` of positive integers with `2^n > 3^k` admitting real
numbers `x_1, ..., x_k ≥ B` satisfying the product identity. -/
def IsWitnessPair (B : ℝ) (n k : ℕ) : Prop :=
  0 < n ∧ 0 < k ∧ 3 ^ k < 2 ^ n ∧ ∃ x : Fin k → ℝ, IsRealWitness B n k x

/-- A witness pair whose witness may be taken equal,
`x_1 = ... = x_k`. -/
def IsEqualWitnessPair (B : ℝ) (n k : ℕ) : Prop :=
  0 < n ∧ 0 < k ∧ 3 ^ k < 2 ^ n ∧ ∃ c : ℝ, IsRealWitness B n k fun _ => c

/-- "For every real floor B >= 1 there are infinitely many pairs (n, k) of
positive integers with 2^n > 3^k admitting real numbers x_1, ..., x_k >= B
with prod_{j=1}^{k} (1 + 1/(3 x_j)) = 2^n / 3^k". -/
def realRelaxation : Prop :=
  ∀ B : ℝ, 1 ≤ B → {p : ℕ × ℕ | IsWitnessPair B p.1 p.2}.Infinite

/-- "One may take x_1 = ... = x_k". -/
def equalElements : Prop :=
  ∀ B : ℝ, 1 ≤ B → {p : ℕ × ℕ | IsEqualWitnessPair B p.1 p.2}.Infinite

/-- Upper convergents of `log_2 3` occur at arbitrarily large indices. -/
def upperConvergentsUnbounded : Prop :=
  ∀ N : ℕ, ∃ j, N ≤ j ∧ Real.logb 2 3 < ((Real.logb 2 3).convergent j : ℝ)

/-- "Every sufficiently large upper continued-fraction convergent n/k of
log_2 3 works" (with equal elements). -/
def upperConvergentsWork : Prop :=
  ∀ B : ℝ, 1 ≤ B → ∃ N : ℕ, ∀ j, N ≤ j →
    Real.logb 2 3 < ((Real.logb 2 3).convergent j : ℝ) →
      IsEqualWitnessPair B ((Real.logb 2 3).convergent j).num.toNat
        ((Real.logb 2 3).convergent j).den

/-- "No exclusion argument built solely from the cycle identity over R, the
floor x_j >= B, and any family of TRUE Archimedean lower bounds
(|2^n 3^{-k} - 1| >= f(k) or |n log 2 - k log 3| >= g(k)) can rule out
cycles uniformly in k": for true bound families the whole constraint
system is satisfiable at arbitrarily large `k`. -/
def archimedeanBarrier : Prop :=
  ∀ B : ℝ, 1 ≤ B → ∀ f g : ℕ → ℝ,
    (∀ n k : ℕ, 0 < n → 0 < k → f k ≤ |(2 : ℝ) ^ n / 3 ^ k - 1|) →
    (∀ n k : ℕ, 0 < n → 0 < k →
      g k ≤ |(n : ℝ) * Real.log 2 - (k : ℝ) * Real.log 3|) →
    ∀ K : ℕ, ∃ n k : ℕ, K ≤ k ∧ IsWitnessPair B n k ∧
      f k ≤ |(2 : ℝ) ^ n / 3 ^ k - 1| ∧
      g k ≤ |(n : ℝ) * Real.log 2 - (k : ℝ) * Real.log 3|

/-- The full claim: L3's product identity for the shortcut map, the
real-relaxation satisfiability above every floor, with equal elements,
at every sufficiently large upper convergent of `log_2 3` (which occur
at arbitrarily large indices), and the Archimedean barrier. -/
def statement : Prop :=
  Collatz.L3.productIdentity ∧ realRelaxation ∧ equalElements ∧
    upperConvergentsUnbounded ∧ upperConvergentsWork ∧ archimedeanBarrier

end Collatz.L5
