/-
Collatz/ModelsComputation/L9488_AdditiveBinaryCostObstruction/Statement.lean -- the
statement of claim L9488 (finite additive binary costs cannot pay all
unit odd edges).

Wiki claim: wiki/theory/models_computation/L9488_additive_binary_cost_obstruction.
Statement field: Let T(n)=n/2 for even n and T(n)=(3n+1)/2 for odd n>1,
halted at 1, and A(m)=oddpart(3m+1). Let W be the doubling saturation of
the odd values on the halted orbit of 31 together with (c*4^t-1)/3 for c
in {4,10,34,52}, t>=0. No finite deterministic additive readout with
nonnegative rational transition and terminal weights, reading the
canonical LSB-first binary word of odd m with its initial 1 removed, has
h(m)>=h(A(m)) for every odd m>1 with 3 not dividing m and both endpoints
outside W, strictly whenever m=3 modulo 4.

Rendering notes:

* `T` is `haltedT`: the shared Terras map `collatzT` away from 1, and the
  fixed point 1 (the halt). The halted orbit of 31 is `orbit31`, the set
  of all iterates `haltedT^[k] 31`; its odd values enter `resolvedCore`.
* `A(m) = oddpart(3m+1)` is the shared `syracuse m = oddPart (3m+1)`.
* The families `(c*4^t-1)/3` are `familyW`, with ℕ division (for every
  listed `c` the numerator is divisible by 3, so the division is exact).
  `W` is `resolvedW`, the doubling saturation `{2^k * o}` of the union
  `resolvedCore` of the odd orbit values and the families.
* A finite deterministic additive readout is a `Readout Q` on a finite
  state type `Q : Type` (`Fintype Q`): a start state, a transition
  `step : Q → Bool → Q`, rational transition weights `weight q b` and
  rational terminal weights `final q`. Its value `h(m)` is `value m`:
  the sum of the transition weights along the run on the word plus the
  terminal weight of the state the run ends in. The nonnegativity of
  both weight families is a hypothesis of `statement`.
* The canonical LSB-first binary word of `m` is Mathlib's `Nat.bits m`
  (least significant bit first, no trailing zeros); removing its initial
  1 (the low bit of an odd `m`) is `List.tail` (`oddWord`).
* "Both endpoints outside W" is `m ∉ resolvedW` and
  `syracuse m ∉ resolvedW`; "strictly whenever m = 3 modulo 4" is the
  strict inequality under `m % 4 = 3`. The claim is the negation of the
  existence of such a readout, for every finite state type.
-/
import Mathlib
import Collatz.Core

namespace Collatz.L9488

/-- `T` halted at 1: the Terras map `collatzT` away from 1, with 1
fixed. -/
def haltedT (n : ℕ) : ℕ :=
  if n = 1 then 1 else collatzT n

/-- The halted orbit of 31: every iterate `haltedT^[k] 31`. -/
def orbit31 : Set ℕ :=
  {n | ∃ k : ℕ, haltedT^[k] 31 = n}

/-- The four families `(c*4^t-1)/3`, `c ∈ {4, 10, 34, 52}`, `t ≥ 0`. -/
def familyW : Set ℕ :=
  {n | ∃ c ∈ ({4, 10, 34, 52} : Finset ℕ), ∃ t : ℕ, n = (c * 4 ^ t - 1) / 3}

/-- The odd values on the halted orbit of 31 together with the four
families. -/
def resolvedCore : Set ℕ :=
  {n | (n ∈ orbit31 ∧ Odd n) ∨ n ∈ familyW}

/-- `W`: the doubling saturation of `resolvedCore`. -/
def resolvedW : Set ℕ :=
  {n | ∃ k o : ℕ, o ∈ resolvedCore ∧ n = 2 ^ k * o}

/-- The canonical LSB-first binary word of `m` with its initial bit
removed. -/
def oddWord (m : ℕ) : List Bool :=
  (Nat.bits m).tail

/-- A finite deterministic additive readout over the state type `Q`:
start state, transition, rational transition weights and rational
terminal weights. -/
structure Readout (Q : Type) where
  start : Q
  step : Q → Bool → Q
  weight : Q → Bool → ℚ
  final : Q → ℚ

namespace Readout

variable {Q : Type}

/-- The state reached from `q` after reading a word. -/
def run (M : Readout Q) : Q → List Bool → Q
  | q, [] => q
  | q, b :: w => run M (M.step q b) w

/-- The sum of the transition weights along the run from `q`. -/
def cost (M : Readout Q) : Q → List Bool → ℚ
  | _, [] => 0
  | q, b :: w => M.weight q b + cost M (M.step q b) w

/-- `h(m)`: the additive readout of `oddWord m` from the start state,
with the terminal weight of the final state. -/
def value (M : Readout Q) (m : ℕ) : ℚ :=
  M.cost M.start (oddWord m) + M.final (M.run M.start (oddWord m))

end Readout

/-- No finite deterministic additive readout with nonnegative rational
weights is weakly decreasing along every unit odd edge `m → A(m)` with
both endpoints outside `W`, and strictly decreasing on the edges with
`m ≡ 3 (mod 4)`. -/
def statement : Prop :=
  ∀ (Q : Type) [Fintype Q] (M : Readout Q),
    (∀ q b, 0 ≤ M.weight q b) → (∀ q, 0 ≤ M.final q) →
    ¬ ∀ m : ℕ, Odd m → 1 < m → ¬ 3 ∣ m → m ∉ resolvedW →
      syracuse m ∉ resolvedW →
      M.value (syracuse m) ≤ M.value m ∧
        (m % 4 = 3 → M.value (syracuse m) < M.value m)

end Collatz.L9488
