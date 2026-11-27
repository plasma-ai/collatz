/-
Collatz/ModelsComputation/L9493_ExpandingRegisterObstruction/Statement.lean -- the
statement of claim L9493 (expanding sequential, positive and diagonal readouts
cannot pay the unit edges).

Wiki claim: wiki/theory/models_computation/L9493_expanding_register_obstruction.
Statement field: None of the following full canonical LSB-first base-six
readouts h satisfies h(n)-h(T(n))>=n mod 2 for every integer n>1 not
divisible by 3: (i) a finite deterministic state readout initialized at
x=0,p=1, updating x to x+p*w(q,d) and p to lambda(q,d)*p, with fixed
nonnegative real digit and terminal weights and every fixed multiplier
lambda(q,d)>1, outputting x+p*tau(q); (ii) h(n)=o*M_last*...*M_first*v with a
strictly positive integer matrix for each digit and nonzero nonnegative
integer initial and output vectors; (iii) the same matrix form with
nonnegative integer diagonal digit matrices and nonnegative integer vectors.
T is the shortcut map halted at 1. General sparse noncommuting matrices are
not excluded.

Rendering notes:

* `T` is `L9491.haltedT`: the shared Terras map `collatzT` away from 1, and
  the fixed point 1 (the halt). The payment requirement is `L9491.Pays h`:
  `h(n) - h(T(n)) ≥ n mod 2` in ℝ for every `n > 1` with `3 ∤ n`.
* The full canonical LSB-first base-six numeral of `n` is `L9491.numeral 6 n`
  (Mathlib's `Nat.digits 6 n`, least significant digit first, no leading
  zeros, each digit read in `Fin 6`); `L9492.numeral 6 n` is the same list.
* (i) A finite deterministic state readout is a `RegisterReadout Q` on a
  finite state type `Q : Type` (`Fintype Q`): a start state, a deterministic
  transition `step q d` (the state update), real digit weights
  `weight q d` (`w(q,d)`), real multipliers `mult q d` (`lambda(q,d)`) and
  real terminal weights `final q` (`tau(q)`). The registers `(q, x, p)` start
  at `(start, 0, 1)`; each digit `d` read in LSB-first order updates them by
  `update`: `x ↦ x + p * w(q,d)` and `p ↦ lambda(q,d) * p` (both with the old
  `p` and `q`), and `q ↦ step q d`. The readout is `value n = x + p * tau(q)`
  after the whole numeral. `Admissible` collects the side conditions:
  nonnegative digit and terminal weights and every multiplier `> 1`.
* (ii), (iii) The matrix form is `L9492.MatrixReadout 6 d` in any dimension
  `d`: digit matrices `mat a` with natural entries, an output row `out`
  (`o`) and an initial vector `init` (`v`), all nonnegative integers. Its
  value `o * M_last * ... * M_first * v` reads the numeral LSB-first, so the
  first digit is the least significant one (`lsbValue`); the other reading,
  with the most significant digit first (`msbValue`), is asserted as well.
  The values are natural numbers cast to ℝ.
* (ii) "A strictly positive integer matrix for each digit" is that every
  entry of every digit matrix is positive; "nonzero" vectors are `≠ 0`.
* (iii) A diagonal digit matrix has `mat a i j = 0` for `i ≠ j`; its
  diagonal entries and both vectors are arbitrary natural numbers.
* "General sparse noncommuting matrices are not excluded" disclaims any
  assertion about other matrix readouts; it carries no content of its own.
-/
import Mathlib
import Collatz.Core
import Collatz.ModelsComputation.L9491_MixedRadixAdditiveObstruction.Statement
import Collatz.ModelsComputation.L9492_RegularBoundedOddHeight.Statement

namespace Collatz.L9493

/-- A finite deterministic register readout in base six over the state type
`Q`: start state, transition, digit weights `w(q,d)`, multipliers
`lambda(q,d)` and terminal weights `tau(q)`. -/
structure RegisterReadout (Q : Type) where
  start : Q
  step : Q → Fin 6 → Q
  weight : Q → Fin 6 → ℝ
  mult : Q → Fin 6 → ℝ
  final : Q → ℝ

namespace RegisterReadout

variable {Q : Type}

/-- One digit update of the registers `(q, x, p)`: `x ↦ x + p * w(q,d)`,
`p ↦ lambda(q,d) * p`, `q ↦ step q d`. -/
def update (R : RegisterReadout Q) (s : Q × ℝ × ℝ) (d : Fin 6) : Q × ℝ × ℝ :=
  (R.step s.1 d, s.2.1 + s.2.2 * R.weight s.1 d, R.mult s.1 d * s.2.2)

/-- `h(n)`: run the registers from `(start, 0, 1)` over the LSB-first numeral
of `n` and output `x + p * tau(q)`. -/
def value (R : RegisterReadout Q) (n : ℕ) : ℝ :=
  let s := (L9491.numeral 6 n).foldl R.update (R.start, 0, 1)
  s.2.1 + s.2.2 * R.final s.1

/-- Nonnegative digit and terminal weights, and every multiplier `> 1`. -/
def Admissible (R : RegisterReadout Q) : Prop :=
  (∀ q d, 0 ≤ R.weight q d) ∧ (∀ q, 0 ≤ R.final q) ∧ ∀ q d, 1 < R.mult q d

end RegisterReadout

/-- (i) No admissible finite register readout pays all unit edges. -/
def registerPart : Prop :=
  ∀ (Q : Type) [Fintype Q] (R : RegisterReadout Q), R.Admissible → ¬ L9491.Pays R.value

/-- (ii) No strictly positive integer matrix readout with nonzero vectors pays
all unit edges, in either digit-order reading. -/
def positivePart : Prop :=
  ∀ (d : ℕ) (R : L9492.MatrixReadout 6 d), (∀ a i j, 0 < R.mat a i j) → R.out ≠ 0 →
    R.init ≠ 0 →
    ¬ L9491.Pays (fun n => (R.lsbValue n : ℝ)) ∧ ¬ L9491.Pays (fun n => (R.msbValue n : ℝ))

/-- (iii) No nonnegative integer diagonal matrix readout pays all unit edges,
in either digit-order reading. -/
def diagonalPart : Prop :=
  ∀ (d : ℕ) (R : L9492.MatrixReadout 6 d), (∀ a i j, i ≠ j → R.mat a i j = 0) →
    ¬ L9491.Pays (fun n => (R.lsbValue n : ℝ)) ∧ ¬ L9491.Pays (fun n => (R.msbValue n : ℝ))

/-- The full claim: none of the three readout classes pays all unit edges. -/
def statement : Prop :=
  registerPart ∧ positivePart ∧ diagonalPart

end Collatz.L9493
