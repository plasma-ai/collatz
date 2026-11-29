/-
Collatz/G2Divergence/L9133_OrdinaryRecordProduct/Statement.lean -- the
statement of claim L9133 (ordinary record heights force unbounded
homogeneous products).

Wiki claim: wiki/theory/g2_divergence/native_remainder/L9133_ordinary_record_product.
Statement field: Let z_t=T^t(n)+1 for one positive integer n, where T(x)=(3x+1)/2
for odd x and T(x)=x/2 for even x. Let O(t) count the odd T steps
before time t, and mu(t)=3^O(t)/2^t. If t>0, z_0,...,z_t are
distinct, and M=z_t is their strict maximum, put L=min_{j<t}z_j.
Then mu(t)^2 >= M(L-1)/z_0^2. Consequently z_t tends to infinity
if and only if sup_t mu(t)=infinity. In that case mu is also
unbounded along the positions immediately before the even T steps.

Rendering notes:

* `T` is the corpus shortcut map `collatzT` and `O(t)` is
  `oddSteps n t`; `z_t` is `zShift n t` (a natural number) and `mu(t)`
  is the rational `mu n t`.
* The record estimate is stated for all `t` and `L`: `0 < t`,
  `z_0, ..., z_t` pairwise distinct, `M = z_t` strictly above every
  `z_j` with `j < t`, and `L = min_{j<t} z_j` is rendered as "`L` is
  attained by some `z_j`, `j < t`, and lies below all of them". The
  bound is `M (L-1) / z_0^2 <= mu(t)^2` in `ℚ`.
* "`sup_t mu(t) = infinity`" is `¬ BddAbove (Set.range (mu n))`, and
  "`z_t` tends to infinity" is `Filter.Tendsto (zShift n) atTop atTop`.
* "In that case" is the hypothesis that `z_t` tends to infinity (by
  the equivalence just stated, the same as `mu` unbounded). "The
  positions immediately before the even `T` steps" are the times `t`
  with `T^t(n)` even; "unbounded along" them is that for every bound
  `C` some such `t` has `C < mu(t)`.
-/
import Mathlib
import Collatz.Core

namespace Collatz.L9133

/-- `z_t = T^t(n) + 1`, the shifted shortcut orbit. -/
def zShift (n t : ℕ) : ℕ :=
  collatzT^[t] n + 1

/-- `mu(t) = 3^O(t) / 2^t`, with `O(t) = oddSteps n t` the number of odd
`T` steps before time `t`. -/
def mu (n t : ℕ) : ℚ :=
  (3 : ℚ) ^ oddSteps n t / 2 ^ t

/-- The statement of L9133. -/
def statement : Prop :=
  ∀ n : ℕ, 0 < n →
    (∀ t L : ℕ, 0 < t →
      (∀ i ≤ t, ∀ j ≤ t, zShift n i = zShift n j → i = j) →
      (∀ j < t, zShift n j < zShift n t) →
      (∃ j < t, zShift n j = L) → (∀ j < t, L ≤ zShift n j) →
      (zShift n t : ℚ) * ((L : ℚ) - 1) / (zShift n 0 : ℚ) ^ 2 ≤ mu n t ^ 2) ∧
    (Filter.Tendsto (zShift n) Filter.atTop Filter.atTop ↔
      ¬ BddAbove (Set.range (mu n))) ∧
    (Filter.Tendsto (zShift n) Filter.atTop Filter.atTop →
      ∀ C : ℚ, ∃ t, Even (collatzT^[t] n) ∧ C < mu n t)

end Collatz.L9133
