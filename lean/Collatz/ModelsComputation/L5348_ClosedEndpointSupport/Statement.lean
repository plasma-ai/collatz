/-
Collatz/ModelsComputation/L5348_ClosedEndpointSupport/Statement.lean
-- the statement of claim L5348 (closed endpoint support).

Wiki claim: wiki/theory/models_computation/weak_proper_interpretations/L5348_closed_endpoint_support.
Statement field: Let A be a deterministic finite automaton reading the canonical
binary tail b(n), let H>=1 be an integer, and let delta,eta,epsilon>0
with eta<=1. There exist a positive integer t and a nonempty set S
of states such that, for each s in S, arbitrarily large odd positive
integers x,y are joined by t odd shortcut Collatz steps, one even
step, and K odd steps, all above 1; A(b(x))=s and A(b(y)) belongs to S;
both tails are (H,delta)-fair on every interval of at least eta times
their own length; and L(y)>=(q0-epsilon)L(x), where
q0=2 log_2(3)/(1+log_2(3)). Fair means that each block of length
1<=h<=H has relative frequency error at most delta from 2^(-h),
counting the fitting windows in the interval. The same t and S
apply to arbitrarily large witnesses, and no equality of endpoint
states is asserted.

Rendering notes:

* A deterministic finite automaton is `DFA σ`: a start state and a
  transition map `step : σ → Bool → σ` on a state type `σ : Type` with
  `[Fintype σ]` (`true` is the binary digit 1). `A(w)` is `A.run w`,
  the state reached from the start state after reading `w` from left
  to right. No accepting states enter the claim, which speaks of
  states only.
* The canonical binary tail `b(n)` is `binTail n`: the binary digits of
  `n` below its leading 1, most significant first, so it has
  `Nat.log 2 n` letters (`b(1)` is empty).
* `L(n)` is `binLength n = Nat.log 2 n + 1`, the number of binary
  digits of `n`.
* "Joined by t odd shortcut Collatz steps, one even step, and K odd
  steps, all above 1" is `Joined x t K y`: with `collatzT` the
  shortcut map (`(3n+1)/2` on odd `n`, `n/2` on even `n`), the iterates
  `T^i(x)` are odd for `i < t`, `T^t(x)` is even, `T^(t+1+j)(x)` is odd
  for `j < K`, `T^(t+1+K)(x) = y`, and every iterate `T^i(x)` with
  `i ≤ t+1+K` (both endpoints included) exceeds 1. `K` is chosen with
  each witness pair; `t` and `S` are fixed before the witnesses.
* Fairness is `IsFair H δ η w`. An interval of a word `w` is a range
  `[i, j)` of positions with `i ≤ j ≤ |w|`; it is admitted when its
  length `j - i` is at least `η |w|` ("at least eta times their own
  length", the length of the tail itself). A block is a word `β` with
  `1 ≤ |β| ≤ H`; `blockCount w i j β` counts the positions `k` in
  `[i, j)` whose window of length `|β|` fits in the interval
  (`k + |β| ≤ j`) and reads `β`, and `windowCount i j |β|` is the
  number `j - i - |β| + 1` of fitting windows (0 when none fit). "Relative
  frequency error at most delta from 2^(-h)" is read as relative error:
  `|count / windows - 2^(-h)| ≤ δ 2^(-h)`. This is the stronger of the
  two readings, since `2^(-h) ≤ 1` makes it imply the absolute reading
  `|count / windows - 2^(-h)| ≤ δ`.
* "Arbitrarily large odd positive integers x, y" is: for every `N`
  there are odd `x, y` with `N ≤ x` and `N ≤ y`.
* `q0 = 2 log_2(3)/(1+log_2(3))` is `q0`, with `log_2(3)` the real
  `Real.logb 2 3`; the length inequality is read in ℝ.
* "The same t and S apply to arbitrarily large witnesses" is the
  quantifier order `∃ t S, ∀ s ∈ S, ∀ N, ∃ x y K`; "no equality of
  endpoint states is asserted" disclaims a stronger conclusion and adds
  no condition.
-/
import Mathlib
import Collatz.Core

namespace Collatz.L5348

/-- A deterministic finite automaton over the binary alphabet: a start
state and a transition map (`true` is the digit 1). -/
structure DFA (σ : Type) where
  start : σ
  step : σ → Bool → σ

/-- `A(w)`: the state reached from the start state after reading `w`
from left to right. -/
def DFA.run {σ : Type} (A : DFA σ) (w : List Bool) : σ :=
  w.foldl A.step A.start

/-- The canonical binary tail `b(n)`: the binary digits of `n` below
its leading 1, most significant first. -/
def binTail (n : ℕ) : List Bool :=
  List.ofFn fun i : Fin (Nat.log 2 n) => n.testBit (Nat.log 2 n - 1 - i)

/-- `L(n)`: the number of binary digits of `n`. -/
def binLength (n : ℕ) : ℕ :=
  Nat.log 2 n + 1

/-- The number of positions `k ∈ [i, j)` whose window of length `|β|`
fits in `[i, j)` and reads the block `β`. -/
def blockCount (w : List Bool) (i j : ℕ) (β : List Bool) : ℕ :=
  ((Finset.Ico i j).filter fun k => k + β.length ≤ j ∧ (w.drop k).take β.length = β).card

/-- The number `j - i - h + 1` of windows of length `h` fitting in
`[i, j)` (0 when none fit). -/
def windowCount (i j h : ℕ) : ℕ :=
  j + 1 - i - h

/-- `(H, δ)`-fairness on every interval of at least `η` times the
word's length: every block of length `1 ≤ h ≤ H` has relative
frequency within relative error `δ` of `2^(-h)`. -/
def IsFair (H : ℕ) (δ η : ℝ) (w : List Bool) : Prop :=
  ∀ i j : ℕ, i ≤ j → j ≤ w.length → η * w.length ≤ ((j - i : ℕ) : ℝ) →
    ∀ β : List Bool, 1 ≤ β.length → β.length ≤ H →
      |(blockCount w i j β : ℝ) / windowCount i j β.length - ((2 : ℝ) ^ β.length)⁻¹| ≤
        δ * ((2 : ℝ) ^ β.length)⁻¹

/-- `x` and `y` are joined by `t` odd shortcut steps, one even step and
`K` odd steps, every iterate along the way exceeding 1. -/
def Joined (x t K y : ℕ) : Prop :=
  (∀ i < t, Odd (collatzT^[i] x)) ∧ Even (collatzT^[t] x) ∧
    (∀ j < K, Odd (collatzT^[t + 1 + j] x)) ∧ collatzT^[t + 1 + K] x = y ∧
    ∀ i ≤ t + 1 + K, 1 < collatzT^[i] x

/-- `q0 = 2 log_2(3) / (1 + log_2(3))`. -/
noncomputable def q0 : ℝ :=
  2 * Real.logb 2 3 / (1 + Real.logb 2 3)

/-- The full claim: closed nonempty endpoint support for every finite
binary automaton on arbitrarily large fair expanding segments. -/
def statement : Prop :=
  ∀ (σ : Type) [Fintype σ] (A : DFA σ) (H : ℕ), 1 ≤ H →
    ∀ δ η ε : ℝ, 0 < δ → 0 < η → η ≤ 1 → 0 < ε →
      ∃ t : ℕ, 0 < t ∧ ∃ S : Set σ, S.Nonempty ∧
        ∀ s ∈ S, ∀ N : ℕ, ∃ x y K : ℕ, N ≤ x ∧ N ≤ y ∧ Odd x ∧ Odd y ∧
          Joined x t K y ∧ A.run (binTail x) = s ∧ A.run (binTail y) ∈ S ∧
          IsFair H δ η (binTail x) ∧ IsFair H δ η (binTail y) ∧
          (q0 - ε) * binLength x ≤ binLength y

end Collatz.L5348
