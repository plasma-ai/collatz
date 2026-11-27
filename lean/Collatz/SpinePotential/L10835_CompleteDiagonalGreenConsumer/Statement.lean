/-
Collatz/SpinePotential/L10835_CompleteDiagonalGreenConsumer/Statement.lean
-- the statement of claim L10835 (complete diagonal Green consumer).

Wiki claim: wiki/theory/spine_potential/L10835_complete_diagonal_green_consumer.
Statement field: For shortcut T, let lambda_t(m)=3^o_t(m)/2^t,
v(m)=2^v3(m+1)/(m+1)^(5/4), p=7/5 and sigma=7/20.
Put ell(x)=max(1,floor(log_2 x)), R(x)=T^ell(x)(x), x_g=R^g(m),
tau_0=0 and tau_(g+1)=tau_g+ell(x_g).
If D=sum_(m>=1,g>=0) v(m)^p lambda_tau_g(m)^sigma is finite,
every positive integer orbit is eventually periodic, so L529 holds.
Under the same hypothesis there is a constant A, depending only on D
and independent of m and t, such that
T^t(m)<=A(m+1)^(8 log_2 3) for every positive integer m and t>=0.
No diagonal finiteness or full merged Green norm is asserted.

Rendering notes:

* `T` is `collatzT` (Core), iterated as `collatzT^[t]`. `o_t(m)` is
  the number of odd states among `T^i(m)`, `0 <= i < t` (`oddCount`),
  and `lambda_t(m) = 3^o_t(m) / 2^t` is `lam t m` in ℝ.
* `v3(m+1)` is read literally as the 3-adic valuation `padicValNat 3
  (m+1)` (the proof only uses `2^v3(m+1) >= 1`, so it also covers the
  2-adic reading). `v(m)` is `vv m`, with the real power
  `(m+1)^(5/4)`; `v(m)^p` and `lambda^sigma` are real powers
  (`Real.rpow`) with `p = 7/5`, `sigma = 7/20`.
* `ell x = max 1 (Nat.log 2 x)` (`Nat.log 2` is `floor(log_2 x)` for
  `x >= 1`), `R x = T^ell(x)(x)`, `x_g = R^g(m)` is `R^[g] m`, and
  `tau m g` is the recursion `tau_0 = 0`, `tau_(g+1) = tau_g + ell(x_g)`.
* The double sum over `m >= 1`, `g >= 0` is indexed by the pairs
  `(a, g)` of ℕ × ℕ with `m = a + 1` (`term`); its summands are
  nonnegative, so "D is finite" is `Summable term` and `D` is
  `∑' p, term p`.
* "Every positive integer orbit is eventually periodic" is
  `EventuallyPeriodic`: some iterate of the orbit returns to itself
  after a positive period. "L529 holds" is the statement of L529,
  restated locally: no positive `T`-orbit tends to infinity
  (`Filter.atTop`); the local restatement keeps this claim free of any
  dependence on L529's module.
* "A constant A, depending only on D" is `∃ A : ℝ → ℝ`, evaluated at
  `D = ∑' p, term p`, with `A` chosen before `m` and `t`; the bound is
  the real inequality `T^t(m) <= A * (m+1)^(8 log_2 3)` with
  `log_2 3 = Real.logb 2 3`, for every `m >= 1` and `t : ℕ`.
* Both conclusions are under the hypothesis `Summable term`. The last
  sentence ("No diagonal finiteness or full merged Green norm is
  asserted") is a non-claim and has no formal counterpart.
-/
import Collatz.Core
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Analysis.SpecialFunctions.Log.Base
import Mathlib.Topology.Algebra.InfiniteSum.Real
import Mathlib.Order.Filter.AtTopBot.Defs

namespace Collatz.L10835

/-- `o_t(m)`: the number of odd states among `T^i(m)`, `0 <= i < t`. -/
def oddCount (t m : ℕ) : ℕ :=
  ((Finset.range t).filter fun i => collatzT^[i] m % 2 = 1).card

/-- `lambda_t(m) = 3^o_t(m) / 2^t`. -/
noncomputable def lam (t m : ℕ) : ℝ :=
  (3 : ℝ) ^ oddCount t m / 2 ^ t

/-- `v(m) = 2^v3(m+1) / (m+1)^(5/4)`. -/
noncomputable def vv (m : ℕ) : ℝ :=
  (2 : ℝ) ^ padicValNat 3 (m + 1) / ((m : ℝ) + 1) ^ ((5 : ℝ) / 4)

/-- `ell(x) = max(1, floor(log_2 x))`. -/
def ell (x : ℕ) : ℕ :=
  max 1 (Nat.log 2 x)

/-- `R(x) = T^ell(x)(x)`. -/
def R (x : ℕ) : ℕ :=
  collatzT^[ell x] x

/-- `tau_0 = 0`, `tau_(g+1) = tau_g + ell(x_g)` with `x_g = R^g(m)`. -/
def tau (m : ℕ) : ℕ → ℕ
  | 0 => 0
  | g + 1 => tau m g + ell (R^[g] m)

/-- The summand `v(m)^p lambda_tau_g(m)^sigma` at `m = a + 1` and
`g`, for the pair `(a, g)`, with `p = 7/5` and `sigma = 7/20`. -/
noncomputable def term (q : ℕ × ℕ) : ℝ :=
  vv (q.1 + 1) ^ ((7 : ℝ) / 5) *
    lam (tau (q.1 + 1) q.2) (q.1 + 1) ^ ((7 : ℝ) / 20)

/-- The `T`-orbit of `n` is eventually periodic. -/
def EventuallyPeriodic (n : ℕ) : Prop :=
  ∃ a p : ℕ, 0 < p ∧ collatzT^[p] (collatzT^[a] n) = collatzT^[a] n

/-- If `D` is finite, every positive integer orbit is eventually
periodic and no positive `T`-orbit tends to infinity (L529); and a
constant `A`, a function of `D` alone, bounds every orbit value by
`A (m+1)^(8 log_2 3)`. -/
def statement : Prop :=
  (Summable term →
    (∀ n : ℕ, 1 ≤ n → EventuallyPeriodic n) ∧
    (∀ n : ℕ, 1 ≤ n →
      ¬ Filter.Tendsto (fun k => collatzT^[k] n) Filter.atTop Filter.atTop)) ∧
  ∃ A : ℝ → ℝ, Summable term → ∀ m t : ℕ, 1 ≤ m →
    ((collatzT^[t] m : ℕ) : ℝ) ≤
      A (∑' q, term q) * ((m : ℝ) + 1) ^ (8 * Real.logb 2 3)

end Collatz.L10835
