/-
Collatz/ModelsComputation/L9886_UniformLipschitzReadoutBarrier/Statement.lean -- the
statement of claim L9886 (uniform Lipschitz readout barrier).

Wiki claim: wiki/theory/models_computation/L9886_uniform_lipschitz_readout_barrier.
Statement field: Let U be the positive ternary units and T the halted
shortcut 3n+1 map. Let f(n) consist of any finite-range data q(n),
bitlen(n), and finitely many valuations v2(n-p) at fixed two-adic
centers, all defined on U. Let W be finitely many real additive readouts
of complete finite ternary DFAs on canonical words, in either reading
direction, with finite boundary weights. If Psi(f,.) is Lambda-Lipschitz
in the maximum norm with one finite Lambda independent of f, there is no
delta>0 such that Psi(f(n),W(n))-Psi(f(T(n)),W(T(n)))>=delta for every n
in U above one. No lower-bound hypothesis is needed. In particular this
excludes a scalar rank on a fixed discrete lattice, but does not assert a
nonlinear lexicographic-tuple exclusion.

Rendering notes:

* U is `ternaryUnits = {n : ℕ | 0 < n ∧ ¬ 3 ∣ n}`. T is the shortcut map
  `collatzT` (`n/2` for even `n`, `(3n+1)/2` for odd `n`); it is only
  evaluated at `n > 1`, where the halted and the unhalted shortcut maps
  agree.
* f(n) is `features q p n = (q n, bitlen n, fun i => v2(n - p i))`.
  The finite-range data is any `q : ℕ → α` (`α : Type`) whose image on U
  is finite. `bitlen n` is `(Nat.digits 2 n).length`. The centers are
  finitely many 2-adic integers `p : Fin k → ℤ_[2]`; "defined on U" is the
  hypothesis that no `n ∈ U` equals a center, and `v2` is
  `PadicInt.valuation`.
* A readout is a `TernaryReadout`: a complete DFA with states `Fin N`, a
  start state, a total transition `step` on ternary digits `Fin 3`, real
  edge weights `wt`, a real initial weight and real final weights per
  state (the finite boundary weights), and a reading direction
  `msbFirst`. The canonical word of `n` is `Nat.digits 3 n` (least
  significant digit first, no leading zeros), reversed when the readout
  reads most significant digit first. The readout value is the initial
  weight, plus the weights of the run from the start state, plus the
  final weight of the state reached.
* W is `W : Fin r → TernaryReadout`, the readout vector of `n` being
  `fun i => readout (W i) n`. `Psi` is any real function of the feature
  value and the readout vector; the Lipschitz hypothesis is
  `|Psi x u - Psi x v| ≤ Λ * ‖u - v‖` for all `x, u, v`, with one real `Λ`
  and Mathlib's sup norm on `Fin r → ℝ` (the maximum norm). No lower
  bound on `Psi` is assumed.
* "there is no delta>0 such that ... for every n in U above one" is
  `¬ ∃ δ > 0, ∀ n ∈ U, 1 < n → δ ≤ F n - F (T n)` (`barrier`).
* "In particular this excludes a scalar rank on a fixed discrete lattice"
  is `latticeRank`: if every value of `Psi` lies in `c ℤ` for one `c > 0`,
  the same scalar cannot strictly decrease along `T` at every `n ∈ U`
  above one. The closing non-assertion (lexicographic tuples) asserts
  nothing and is not rendered.
-/
import Mathlib
import Collatz.Core

namespace Collatz.L9886

/-- The positive ternary units `U = {n > 0 : 3 ∤ n}`. -/
def ternaryUnits : Set ℕ :=
  {n | 0 < n ∧ ¬ 3 ∣ n}

/-- A complete finite ternary DFA with real additive weights: states
`Fin N`, a start state, a total transition on digits `Fin 3`, edge
weights, an initial weight, final weights, and a reading direction. -/
structure TernaryReadout where
  N : ℕ
  start : Fin N
  step : Fin N → Fin 3 → Fin N
  wt : Fin N → Fin 3 → ℝ
  initWt : ℝ
  finalWt : Fin N → ℝ
  msbFirst : Bool

/-- The total edge weight of the run of `A` from state `s` on a word. -/
def runCost (A : TernaryReadout) : Fin A.N → List (Fin 3) → ℝ
  | _, [] => 0
  | s, d :: w => A.wt s d + runCost A (A.step s d) w

/-- The state reached by the run of `A` from state `s` on a word. -/
def runEnd (A : TernaryReadout) : Fin A.N → List (Fin 3) → Fin A.N
  | s, [] => s
  | s, d :: w => runEnd A (A.step s d) w

/-- A base-3 digit as an element of `Fin 3`. -/
def digitFin (d : ℕ) : Fin 3 :=
  ⟨d % 3, Nat.mod_lt _ (by norm_num)⟩

/-- The canonical ternary word of `n`, least significant digit first and
without leading zeros. -/
def canonicalWord (n : ℕ) : List (Fin 3) :=
  (Nat.digits 3 n).map digitFin

/-- The canonical word in the reading direction of `A`. -/
def readWord (A : TernaryReadout) (n : ℕ) : List (Fin 3) :=
  if A.msbFirst then (canonicalWord n).reverse else canonicalWord n

/-- The additive readout `W(n)`: initial weight, run weights from the
start state, and the final weight of the state reached. -/
def readout (A : TernaryReadout) (n : ℕ) : ℝ :=
  A.initWt + runCost A A.start (readWord A n) +
    A.finalWt (runEnd A A.start (readWord A n))

/-- `f(n) = (q(n), bitlen(n), (v2(n - p_i))_i)`. -/
noncomputable def features {α : Type} {k : ℕ} (q : ℕ → α) (p : Fin k → ℤ_[2])
    (n : ℕ) : α × ℕ × (Fin k → ℕ) :=
  (q n, (Nat.digits 2 n).length, fun i => ((n : ℤ_[2]) - p i).valuation)

/-- The main barrier: no uniformly Lipschitz scalar of the features and
readouts pays a fixed positive amount at every `T`-step from `U` above
one. -/
def barrier : Prop :=
  ∀ (α : Type) (q : ℕ → α), (q '' ternaryUnits).Finite →
  ∀ (k : ℕ) (p : Fin k → ℤ_[2]), (∀ n ∈ ternaryUnits, ∀ i, (n : ℤ_[2]) ≠ p i) →
  ∀ (r : ℕ) (W : Fin r → TernaryReadout)
    (Psi : α × ℕ × (Fin k → ℕ) → (Fin r → ℝ) → ℝ) (Λ : ℝ),
    (∀ x u v, |Psi x u - Psi x v| ≤ Λ * ‖u - v‖) →
    ¬ ∃ δ : ℝ, 0 < δ ∧ ∀ n ∈ ternaryUnits, 1 < n →
      δ ≤ Psi (features q p n) (fun i => readout (W i) n) -
        Psi (features q p (collatzT n)) (fun i => readout (W i) (collatzT n))

/-- "In particular this excludes a scalar rank on a fixed discrete
lattice": a uniformly Lipschitz scalar with all values in `c ℤ`
(`c > 0`) cannot strictly decrease at every `T`-step from `U` above
one. -/
def latticeRank : Prop :=
  ∀ (α : Type) (q : ℕ → α), (q '' ternaryUnits).Finite →
  ∀ (k : ℕ) (p : Fin k → ℤ_[2]), (∀ n ∈ ternaryUnits, ∀ i, (n : ℤ_[2]) ≠ p i) →
  ∀ (r : ℕ) (W : Fin r → TernaryReadout)
    (Psi : α × ℕ × (Fin k → ℕ) → (Fin r → ℝ) → ℝ) (Λ : ℝ),
    (∀ x u v, |Psi x u - Psi x v| ≤ Λ * ‖u - v‖) →
    ∀ c : ℝ, 0 < c → (∀ x u, ∃ z : ℤ, Psi x u = c * z) →
    ¬ ∀ n ∈ ternaryUnits, 1 < n →
      Psi (features q p (collatzT n)) (fun i => readout (W i) (collatzT n)) <
        Psi (features q p n) (fun i => readout (W i) n)

/-- The full claim: the barrier and its lattice-rank consequence. -/
def statement : Prop :=
  barrier ∧ latticeRank

end Collatz.L9886
