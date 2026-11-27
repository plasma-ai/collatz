/-
Collatz/ModelsComputation/L5400_BoxedPredecessorExitFloor/Statement.lean --
the statement of claim L5400 (boxed predecessor exit floor).

Wiki claim: wiki/theory/models_computation/moving_scale_hubs/L5400_boxed_predecessor_exit_floor.
Statement field: For T(n)=n/2 on even n and (3n+1)/2 on odd n,
theta=41/64 and c=236623599/222935164968095780060, every b=2 mod 3 and real
x>=64b satisfy K_b(x)>=c(x/b)^theta, where K counts distinct starts reaching
b with the entire path at most x. If b exits integer height A>=64b+1 at a_A
then Phi_A(a_A)>=c((A-1)/b)^theta. Along an unbounded orbit one can fix such
b, so a uniform bound max Phi_A=O(A^rho), rho<theta, on any unbounded set of
integer heights implies boundedness of every positive integer orbit. The same
implication holds for max R_A=O(A^rho), where R counts odd starting integers.

Rendering notes:

* `T` is the corpus shortcut map `collatzT` on `ℕ`, and `T^k` is the
  iterate `collatzT^[k]`. `theta` is the real `(41 : ℝ) / 64` and `c` the
  displayed rational literal, both written out in each part.
* `K_b(x)` is `K b x`, the `Set.ncard` of `boxedStarts b x`: the positive
  integers `n` with `n ≤ x` for which some `k` has `T^k n = b` and
  `T^j n ≤ x` for every `j ≤ k` (the path, endpoints included, lies in
  `[1, x]`). The set lies below `x`, so `ncard` is its cardinality; each
  start is one natural number, counted once.
* "`b` exits integer height `A` at `a_A`" is `FirstExit A b t` with
  `a_A = T^t b`: `t` is the first time the `T`-orbit of `b` is at least
  `A`. The second part quantifies over every `b` with `b ≡ 2 (mod 3)`,
  the setting of the first part (and of "such `b`" in the third), over every
  natural number `A ≥ 64 b + 1`, and over every first-exit time `t`.
* `Phi_A(a)` is `Phi A a` and `R_A(a)` is `R A a`: the `Set.ncard`s of the
  `n` with `1 ≤ n < A` whose `T`-orbit first reaches height `A` at the
  value `a` (`τ_A(n)` is the `t` with `FirstExit A n t`; it is unique when
  it exists, and `n` with no such `t` are not counted), for `R_A` only the
  odd `n`. The sets lie below `A`, so `ncard` is their cardinality.
* The orbits are the `T`-orbits of positive integers. "Unbounded orbit" is
  `∀ M, ∃ k, M < T^k n`; "boundedness of every positive integer orbit" is
  `∀ n, 1 ≤ n → ∃ M, ∀ k, T^k n ≤ M`.
* "Along an unbounded orbit one can fix such `b`" is the third part: from
  every positive `n` with unbounded orbit, some orbit point `b` has
  `b ≡ 2 (mod 3)` and an unbounded orbit.
* "A uniform bound `max Phi_A = O(A^rho)` on any unbounded set of integer
  heights" is a set `H` of natural numbers with `∀ N, ∃ A ∈ H, N < A`, real
  `rho < theta`, and constants `C : ℝ`, `A0 : ℕ` with
  `Phi A a ≤ C * A^rho` for every `A ∈ H` with `A0 ≤ A` and every `a`
  (the maximum over `a` is bounded exactly when every `a` is); `A^rho` is
  the real power. Allowing a threshold `A0` makes the hypothesis weaker
  and the implication stronger than a bound for all `A ∈ H`. The `R_A`
  implication is the same with `R A a` in place of `Phi A a`.
* The statement is the conjunction of its five sentences: the floor
  `K_b(x) ≥ c (x/b)^theta`, the exit floor, the choice of `b`, the
  implication for `Phi`, and the implication for `R`.
-/
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Data.Set.Card
import Collatz.Core

namespace Collatz.L5400

/-- `K_b(x)` counts the positive integers `n ≤ x` with a `T`-path to `b`
all of whose values are at most `x`. -/
def boxedStarts (b : ℕ) (x : ℝ) : Set ℕ :=
  {n : ℕ | 1 ≤ n ∧ (n : ℝ) ≤ x ∧
    ∃ k : ℕ, collatzT^[k] n = b ∧ ∀ j ≤ k, ((collatzT^[j] n : ℕ) : ℝ) ≤ x}

/-- `K_b(x)`. -/
noncomputable def K (b : ℕ) (x : ℝ) : ℕ :=
  (boxedStarts b x).ncard

/-- `t` is the first time the `T`-orbit of `n` is at least `A`. -/
def FirstExit (A n t : ℕ) : Prop :=
  A ≤ collatzT^[t] n ∧ ∀ j < t, collatzT^[j] n < A

/-- `Phi_A(a)`: the `n < A` whose first exit from height `A` is at `a`. -/
noncomputable def Phi (A a : ℕ) : ℕ :=
  {n : ℕ | 1 ≤ n ∧ n < A ∧ ∃ t : ℕ, FirstExit A n t ∧ collatzT^[t] n = a}.ncard

/-- `R_A(a)`: the odd starting integers counted by `Phi_A(a)`. -/
noncomputable def R (A a : ℕ) : ℕ :=
  {n : ℕ | 1 ≤ n ∧ n < A ∧ n % 2 = 1 ∧
    ∃ t : ℕ, FirstExit A n t ∧ collatzT^[t] n = a}.ncard

/-- The full claim: the boxed floor `K_b(x) ≥ c (x/b)^theta`, the exit
floor `Phi_A(a_A) ≥ c ((A-1)/b)^theta`, the choice of `b` along an
unbounded orbit, and the two implications to boundedness of every
positive integer orbit. -/
def statement : Prop :=
  (∀ b : ℕ, b % 3 = 2 → ∀ x : ℝ, 64 * (b : ℝ) ≤ x →
    (236623599 / 222935164968095780060 : ℝ) * (x / b) ^ ((41 : ℝ) / 64) ≤ (K b x : ℝ)) ∧
  (∀ b : ℕ, b % 3 = 2 → ∀ A : ℕ, 64 * b + 1 ≤ A → ∀ t : ℕ, FirstExit A b t →
    (236623599 / 222935164968095780060 : ℝ) * (((A : ℝ) - 1) / b) ^ ((41 : ℝ) / 64) ≤
      (Phi A (collatzT^[t] b) : ℝ)) ∧
  (∀ n : ℕ, 1 ≤ n → (∀ M : ℕ, ∃ k : ℕ, M < collatzT^[k] n) →
    ∃ b : ℕ, b % 3 = 2 ∧ (∃ k : ℕ, collatzT^[k] n = b) ∧
      ∀ M : ℕ, ∃ k : ℕ, M < collatzT^[k] b) ∧
  (∀ ρ : ℝ, ρ < (41 : ℝ) / 64 → ∀ H : Set ℕ, (∀ N : ℕ, ∃ A ∈ H, N < A) →
    (∃ (C : ℝ) (A0 : ℕ), ∀ A ∈ H, A0 ≤ A → ∀ a : ℕ, (Phi A a : ℝ) ≤ C * (A : ℝ) ^ ρ) →
    ∀ n : ℕ, 1 ≤ n → ∃ M : ℕ, ∀ k : ℕ, collatzT^[k] n ≤ M) ∧
  (∀ ρ : ℝ, ρ < (41 : ℝ) / 64 → ∀ H : Set ℕ, (∀ N : ℕ, ∃ A ∈ H, N < A) →
    (∃ (C : ℝ) (A0 : ℕ), ∀ A ∈ H, A0 ≤ A → ∀ a : ℕ, (R A a : ℝ) ≤ C * (A : ℝ) ^ ρ) →
    ∀ n : ℕ, 1 ≤ n → ∃ M : ℕ, ∀ k : ℕ, collatzT^[k] n ≤ M)

end Collatz.L5400
