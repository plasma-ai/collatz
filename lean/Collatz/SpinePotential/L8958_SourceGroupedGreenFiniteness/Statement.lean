/-
Collatz/SpinePotential/L8958_SourceGroupedGreenFiniteness/Statement.lean --
the statement of claim L8958 (source-grouped Green finiteness).

Wiki claim: wiki/theory/spine_potential/L8958_source_grouped_green_finiteness.
Statement field: For positive shortcut Collatz let s=1/4, lambda_t(n)=3^o_t(n)/2^t, F(n)=sum_(t>=0)lambda_t(n)^s, sigma(n)=inf{t>=1:T^t(n)<=n/2} with infinity allowed, h(n)=floor(log_2 n), and L(n)=sum_(h(n)<=t<sigma(n))lambda_t(n)^s for n>=2. The following are equivalent: L529; F(n)<infinity for every positive n; L(n)<infinity for every n>=2; and b(n)L(n)<infinity for every n>=2, where b is the complete incoming measure of L8953. This does not assert summability over sources or its necessity for L529.

Rendering notes:

* `T` is `collatzT`; `lambda_t(n)`, `s = 1/4` and `sigma(n)` are the
  L8953 definitions `lam t n`, `sExp` and `sigma` (with `sigma n = ⊤`
  when the set is empty); `b` is `Collatz.L8953.resolvent`, the complete
  incoming measure `sum_(j>=0) Q^j v` of L8953.
* `F n` and `L n` are `ℝ≥0∞` sums, so "finite" is `≠ ⊤`. `L n` sums
  `lambda_t(n)^s` over the `t` with `h(n) <= t` and `t < sigma(n)`
  (`(t : ℕ∞) < sigma n`, so every `t >= h(n)` when `sigma n = ⊤`);
  `h(n) = floor(log_2 n)` is `Nat.log 2 n`. `L n` is read only for
  `n >= 2`.
* "L529" is the statement of claim L529: no `n >= 1` has its `T`-orbit
  tending to infinity (`Filter.atTop`); it is restated as `noDivergence`
  with the same body as `Collatz.L529.statement`, so that this claim
  does not import the open claim.
* `b(n) L(n) < infinity` is `ENNReal.ofReal (b n) * L n ≠ ⊤`.
* "The following are equivalent" is the chain of three biconditionals
  `noDivergence ↔ allFinite`, `allFinite ↔ lateFinite`,
  `lateFinite ↔ weightedFinite`.
-/
import Mathlib
import Collatz.Core
import Collatz.SpinePotential.L8953_HalfDescentGreenIdentity.Statement

open scoped ENNReal

namespace Collatz.L8958

open Collatz.L8953

/-- `F(n) = sum_(t >= 0) lambda_t(n)^s`, an extended nonnegative sum. -/
noncomputable def F (n : ℕ) : ℝ≥0∞ :=
  ∑' t : ℕ, ENNReal.ofReal (lam t n ^ sExp)

/-- `h(n) = floor(log_2 n)`. -/
def hgt (n : ℕ) : ℕ := Nat.log 2 n

/-- `L(n) = sum_(h(n) <= t < sigma(n)) lambda_t(n)^s`, an extended
nonnegative sum. -/
noncomputable def L (n : ℕ) : ℝ≥0∞ :=
  ∑' t : ℕ, if hgt n ≤ t ∧ (t : ℕ∞) < sigma n then ENNReal.ofReal (lam t n ^ sExp) else 0

/-- L529: no positive `T`-orbit tends to infinity. -/
def noDivergence : Prop :=
  ∀ n : ℕ, 1 ≤ n → ¬ Filter.Tendsto (fun k => collatzT^[k] n) Filter.atTop Filter.atTop

/-- `F(n) < infinity` for every positive `n`. -/
def allFinite : Prop := ∀ n : ℕ, 1 ≤ n → F n ≠ ⊤

/-- `L(n) < infinity` for every `n >= 2`. -/
def lateFinite : Prop := ∀ n : ℕ, 2 ≤ n → L n ≠ ⊤

/-- `b(n) L(n) < infinity` for every `n >= 2`, with `b` the complete
incoming measure of L8953. -/
def weightedFinite : Prop :=
  ∀ n : ℕ, 2 ≤ n → ENNReal.ofReal (resolvent n) * L n ≠ ⊤

/-- Claim L8958: L529, finiteness of every `F`, of every `L`, and of
every `b L` are equivalent. -/
def statement : Prop :=
  (noDivergence ↔ allFinite) ∧ (allFinite ↔ lateFinite) ∧ (lateFinite ↔ weightedFinite)

end Collatz.L8958
