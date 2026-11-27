/-
Collatz/ModelsComputation/L9489_ParityWindowCostObstruction/Statement.lean -- the
statement of claim L9489 (finite additive parity-window costs cannot pay
all unit odd edges).

Wiki claim: wiki/theory/models_computation/L9489_parity_window_cost_obstruction.
Statement field: Use T, A and W as in the definitions below. For odd n>1
let P(n) be the first bitlen(n) parities of the unhalted shortcut
trajectory. No finite deterministic readout with real transition and
terminal weights, applied to P(n) with its initial 1 removed, defines a
cost h satisfying h(n)>=h(A(n)) for every odd unit n>1 with n,A(n)
outside W, strictly whenever n=3 modulo 4. Here unit means not
divisible by 3; T(n)=n/2 for even n and (3n+1)/2 for odd n;
A(n)=oddpart(3n+1); W is the doubling saturation of the odd values on
the halted orbit of 31 and of (c*4^t-1)/3, c in {4,10,34,52}, t>=0.

Rendering notes:

* `T` is the shared Terras map `collatzT`, unhalted; `A(n) =
  oddpart(3n+1)` is the shared `syracuse n = oddPart (3n+1)`.
* `W` is claim L9488's `resolvedW`: the doubling saturation `{2^k * o}`
  of the odd values on the orbit of 31 under `T` halted at 1
  (`L9488.orbit31`) together with the families `(c*4^t-1)/3`,
  `c ∈ {4, 10, 34, 52}`, `t ≥ 0` (`L9488.familyW`, ℕ division, exact
  for every listed `c`; every family value is odd).
* `bitlen(n)` is Mathlib's binary length `Nat.size n`. A parity is the
  Boolean `decide (T^[i] n % 2 = 1)` (`true` for 1, odd); `P(n)` is
  `parityWindow n`, the list of the parities of `T^[i] n` for
  `i < Nat.size n`. Removing its initial 1 is `List.tail`. The window
  is defined for every `n`; the statement only reads it at odd `n > 1`
  and at `A(n)`.
* A finite deterministic readout is a `Readout Q` on a finite state type
  `Q : Type` (`Fintype Q`): a start state, a transition
  `step : Q → Bool → Q` and real transition and terminal weights,
  with no sign or rationality condition. Its cost `h(n)` is `value n`:
  the sum of the transition weights along the run on
  `(parityWindow n).tail` plus the terminal weight of the state the
  run ends in.
* "n, A(n) outside W" is `n ∉ resolvedW` and `syracuse n ∉ resolvedW`;
  "strictly whenever n = 3 modulo 4" is the strict inequality under
  `n % 4 = 3`. The claim is the negation of the existence of such a
  readout, for every finite state type.
-/
import Collatz.ModelsComputation.L9488_AdditiveBinaryCostObstruction.Statement

namespace Collatz.L9489

/-- The parity (`true` for odd) of `T^[i] n` on the unhalted shortcut
trajectory. -/
def parity (n i : ℕ) : Bool :=
  decide (collatzT^[i] n % 2 = 1)

/-- `P(n)`: the first `bitlen(n)` parities of the unhalted shortcut
trajectory of `n`. -/
def parityWindow (n : ℕ) : List Bool :=
  (List.range (Nat.size n)).map (parity n)

/-- A finite deterministic additive readout over the state type `Q`:
start state, transition, real transition weights and real terminal
weights. -/
structure Readout (Q : Type) where
  start : Q
  step : Q → Bool → Q
  weight : Q → Bool → ℝ
  final : Q → ℝ

namespace Readout

variable {Q : Type}

/-- The state reached from `q` after reading a word. -/
def run (M : Readout Q) : Q → List Bool → Q
  | q, [] => q
  | q, b :: w => run M (M.step q b) w

/-- The sum of the transition weights along the run from `q`. -/
def cost (M : Readout Q) : Q → List Bool → ℝ
  | _, [] => 0
  | q, b :: w => M.weight q b + cost M (M.step q b) w

/-- `h(n)`: the additive readout of `P(n)` with its initial entry
removed, from the start state, with the terminal weight of the final
state. -/
def value (M : Readout Q) (n : ℕ) : ℝ :=
  M.cost M.start (parityWindow n).tail +
    M.final (M.run M.start (parityWindow n).tail)

end Readout

/-- No finite deterministic additive readout of the parity window with
real weights is weakly decreasing along every unit odd edge `n → A(n)`
with both endpoints outside `W`, and strictly decreasing on the edges
with `n ≡ 3 (mod 4)`. -/
def statement : Prop :=
  ∀ (Q : Type) [Fintype Q] (M : Readout Q),
    ¬ ∀ n : ℕ, Odd n → 1 < n → ¬ 3 ∣ n → n ∉ L9488.resolvedW →
      syracuse n ∉ L9488.resolvedW →
      M.value (syracuse n) ≤ M.value n ∧
        (n % 4 = 3 → M.value (syracuse n) < M.value n)

end Collatz.L9489
