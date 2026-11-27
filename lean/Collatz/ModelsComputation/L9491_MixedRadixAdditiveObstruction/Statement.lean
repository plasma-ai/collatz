/-
Collatz/ModelsComputation/L9491_MixedRadixAdditiveObstruction/Statement.lean -- the
statement of claim L9491 (mixed-radix additive costs cannot pay all unit
edges).

Wiki claim: wiki/theory/models_computation/L9491_mixed_radix_additive_obstruction.
Statement field: Let T(n)=n/2 for even n and T(n)=(3n+1)/2 for odd n>1,
halted at 1. A radix readout is a finite deterministic automaton
accumulating nonnegative real transition and terminal weights on the full
canonical LSB-first numeral. No function h in either of the following
classes satisfies h(n)-h(T(n))>=n mod 2 for every integer n>1 not
divisible by 3: one readout in any fixed radix 2^a*3^b with positive
integers a,b; or the sum of one binary and one ternary readout. In
particular no nonnegative rational readout in either class is weakly
decreasing on all such edges and strictly decreasing on all odd ones.

Rendering notes:

* `T` is `haltedT`: the shared Terras map `collatzT` away from 1, and the
  fixed point 1 (the halt). Every edge of the statement has source
  `n > 1`, where `haltedT n = collatzT n`.
* A radix readout in radix `B` is a `Readout B Q` on a finite state type
  `Q : Type` (`Fintype Q`): a start state, a deterministic transition
  `step : Q → Fin B → Q` on the digits `0, …, B-1`, real transition
  weights `weight q d` and real terminal weights `final q`. Its value
  `h(n)` is `value n`: the sum of the transition weights along the run on
  the numeral plus the terminal weight of the state the run ends in. The
  nonnegativity of both weight families (`Readout.Nonneg`) is a
  hypothesis of each part.
* The full canonical LSB-first numeral of `n` in radix `B` is Mathlib's
  `Nat.digits B n` (least significant digit first, no leading zeros),
  with each digit read as an element of `Fin B` (`numeral`); for
  `B ≥ 2`, the only radices used, every digit is below `B`, so
  `numeral` keeps every digit.
* `n mod 2` is `n % 2` cast to ℝ, so the payment inequality reads
  `h(n) - h(T(n)) ≥ 1` on odd edges and `≥ 0` on even ones (`Pays`).
* "The sum of one binary and one ternary readout" is
  `fun n => M₂.value n + M₃.value n` for a radix-2 readout `M₂` and a
  radix-3 readout `M₃` on independent finite state types.
* "Nonnegative rational readout" is a nonnegative readout whose
  transition and terminal weights are all rational (`Readout.IsRational`);
  "weakly decreasing on all such edges and strictly decreasing on all
  odd ones" is `StrictPays`: `h(T(n)) ≤ h(n)` for every `n > 1` with
  `3 ∤ n`, strictly when `n` is odd. Both classes are stated.
-/
import Mathlib
import Collatz.Core

namespace Collatz.L9491

/-- `T` halted at 1: the Terras map `collatzT` away from 1, with 1
fixed. -/
def haltedT (n : ℕ) : ℕ :=
  if n = 1 then 1 else collatzT n

/-- The full canonical LSB-first numeral of `n` in radix `B`, each digit
read as an element of `Fin B` (for `B ≥ 2` every digit of
`Nat.digits B n` is kept). -/
def numeral (B n : ℕ) : List (Fin B) :=
  (Nat.digits B n).filterMap fun d => if h : d < B then some ⟨d, h⟩ else none

/-- A finite deterministic additive readout in radix `B` over the state
type `Q`: start state, transition on digits, real transition weights and
real terminal weights. -/
structure Readout (B : ℕ) (Q : Type) where
  start : Q
  step : Q → Fin B → Q
  weight : Q → Fin B → ℝ
  final : Q → ℝ

namespace Readout

variable {B : ℕ} {Q : Type}

/-- The state reached from `q` after reading a word. -/
def run (M : Readout B Q) : Q → List (Fin B) → Q
  | q, [] => q
  | q, d :: w => run M (M.step q d) w

/-- The sum of the transition weights along the run from `q`. -/
def cost (M : Readout B Q) : Q → List (Fin B) → ℝ
  | _, [] => 0
  | q, d :: w => M.weight q d + cost M (M.step q d) w

/-- `h(n)`: the additive readout of the numeral of `n` from the start
state, with the terminal weight of the final state. -/
def value (M : Readout B Q) (n : ℕ) : ℝ :=
  M.cost M.start (numeral B n) + M.final (M.run M.start (numeral B n))

/-- Nonnegative transition and terminal weights. -/
def Nonneg (M : Readout B Q) : Prop :=
  (∀ q d, 0 ≤ M.weight q d) ∧ ∀ q, 0 ≤ M.final q

/-- Rational transition and terminal weights. -/
def IsRational (M : Readout B Q) : Prop :=
  (∀ q d, ∃ x : ℚ, M.weight q d = x) ∧ ∀ q, ∃ x : ℚ, M.final q = x

end Readout

/-- The payment requirement `h(n) - h(T(n)) ≥ n mod 2` for every integer
`n > 1` not divisible by 3. -/
def Pays (h : ℕ → ℝ) : Prop :=
  ∀ n : ℕ, 1 < n → ¬ 3 ∣ n → ((n % 2 : ℕ) : ℝ) ≤ h n - h (haltedT n)

/-- Weakly decreasing on every edge `n → T(n)` with `n > 1`, `3 ∤ n`,
and strictly decreasing on the odd ones. -/
def StrictPays (h : ℕ → ℝ) : Prop :=
  ∀ n : ℕ, 1 < n → ¬ 3 ∣ n → h (haltedT n) ≤ h n ∧ (n % 2 = 1 → h (haltedT n) < h n)

/-- No single readout in a fixed radix `2^a * 3^b` (`a, b ≥ 1`) pays all
unit edges. -/
def mixedRadixPart : Prop :=
  ∀ a b : ℕ, 0 < a → 0 < b → ∀ (Q : Type) [Fintype Q] (M : Readout (2 ^ a * 3 ^ b) Q),
    M.Nonneg → ¬ Pays M.value

/-- No sum of one binary and one ternary readout pays all unit edges. -/
def splitRadixPart : Prop :=
  ∀ (Q₂ Q₃ : Type) [Fintype Q₂] [Fintype Q₃] (M₂ : Readout 2 Q₂) (M₃ : Readout 3 Q₃),
    M₂.Nonneg → M₃.Nonneg → ¬ Pays fun n => M₂.value n + M₃.value n

/-- "In particular": no nonnegative rational readout in either class is
weakly decreasing on all unit edges and strictly decreasing on the odd
ones. -/
def rationalPart : Prop :=
  (∀ a b : ℕ, 0 < a → 0 < b → ∀ (Q : Type) [Fintype Q] (M : Readout (2 ^ a * 3 ^ b) Q),
      M.Nonneg → M.IsRational → ¬ StrictPays M.value) ∧
    ∀ (Q₂ Q₃ : Type) [Fintype Q₂] [Fintype Q₃] (M₂ : Readout 2 Q₂) (M₃ : Readout 3 Q₃),
      M₂.Nonneg → M₃.Nonneg → M₂.IsRational → M₃.IsRational →
      ¬ StrictPays fun n => M₂.value n + M₃.value n

/-- The full claim: both additive classes fail the payment requirement,
and in particular neither class contains a nonnegative rational strict
decreaser. -/
def statement : Prop :=
  mixedRadixPart ∧ splitRadixPart ∧ rationalPart

end Collatz.L9491
