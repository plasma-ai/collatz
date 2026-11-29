/-
Collatz/ModelsComputation/L9483_PaddingRankIncrements/Statement.lean --
the statement of claim L9483 (padding forces repeated omega rank
increments).

Wiki claim: wiki/theory/models_computation/L9483_padding_rank_increments.
Statement field: Let T(n)=n/2 for even n and T(n)=(3n+1)/2 for odd n>1,
with 1 halted. Let S on positive integers be recognized by a finite
synchronous automaton on canonical binary words with numeric alignment,
using zero padding or a distinct end marker on the shorter track.
Suppose S contains every nonempty finite halted T-orbit pair and is
well founded in the direction x S y. Write rho(x)=sup_{x S z}(rho(z)+1).
For every positive y not divisible by 3, there is a positive x not
divisible by 3 such that x reaches y and rho(x)>=rho(y)+omega.
Consequently sup_x(rho(x)+1)>=omega^2. In particular, no such S can
be contained in strict lexicographic descent of a function into
{0,...,d-1} x N for finite d. A transitive all-edge relation satisfies
the orbit-pair hypothesis.
[map: T(n)=n/2 or (3n+1)/2, 1 halted]

Rendering notes:

* `T` is `collatzT`; "1 halted" is the guard `HaltedPath x i`
  (`T^k(x) ≠ 1` for `k < i`, so no edge leaves 1), used in every
  orbit pair (`OrbitPairs`) and in "x reaches y" (`Reaches`).
* A nonempty finite halted T-orbit pair is `(x, T^i(x))` with `x > 0`,
  `1 ≤ i` and a halted path of length `i`.
* Canonical binary words are least-significant-first, `word n` the
  binary digits of `n` with top bit 1 (reading direction as in the
  card's proof; the card's prose notes that reversal transfers regularity
  to most-significant-first reading). Numeric alignment puts equal
  significance in the same column (`zipPad`); the shorter track is padded
  by the symbol `Padding.symbol`: zero padding is `some false`, the
  distinct end marker is `none`. Both conventions are covered by
  quantifying over `Padding`. The alphabet `Option Bool × Option Bool`
  serves both conventions.
* "Recognized by a finite synchronous automaton" is `rel p M`: positive
  `x, y` related iff the convolution word is accepted by the Mathlib
  `NFA M` over a `Fintype` of states (a nondeterministic automaton
  includes the deterministic one). `S` is `rel p M`, a relation of
  positive integers.
* "Well founded in the direction x S y" is `WellFounded` of
  `fun z x => rel p M x z`, so rho is `WellFounded.rank` of that relation
  (`rank_eq` is rho's recursion `rho x = sup_{x S z} (rho z + 1)`).
* "x reaches y" is `Reaches x y`: a halted T-path of some length from
  `x` to `y`. "ω" is `Ordinal.omega0`, ordinal addition on the right.
  `sup_x (rho x + 1)` ranges over positive `x`.
* "Strict lexicographic descent of a function into {0..d-1} x N" is a
  `F : ℕ → Fin d × ℕ` with `F y < F x` lexicographically whenever
  `rel p M x y`; the statement says no such `F` exists, for every `d`.
* "Transitive all-edge relation": a relation `S` on `ℕ` that is
  transitive and contains every edge `n → T n` with `n > 1`; the last
  conjunct says it satisfies `OrbitPairs`.
-/
import Collatz.Core
import Mathlib.Computability.NFA
import Mathlib.SetTheory.Ordinal.Rank
import Mathlib.SetTheory.Ordinal.Arithmetic
import Mathlib.SetTheory.Ordinal.Exponential

namespace Collatz.L9483

/-- The two padding conventions on the shorter track: zero padding or a
distinct end marker. -/
inductive Padding
  | zero
  | endMarker

/-- The padding symbol: `some false` is a zero digit, `none` the end
marker. -/
def Padding.symbol : Padding → Option Bool
  | .zero => some false
  | .endMarker => none

/-- The canonical binary word of a number, least significant digit
first, top digit `true` for positive numbers. -/
def word (n : ℕ) : List Bool :=
  (Nat.digits 2 n).map fun d => decide (d = 1)

/-- Numeric alignment of two least-significant-first words: equally
significant digits share a column, and the shorter track is padded by
`pad`. -/
def zipPad (pad : Option Bool) :
    List Bool → List Bool → List (Option Bool × Option Bool)
  | [], v => v.map fun b => (pad, some b)
  | a :: u, [] => (some a, pad) :: zipPad pad u []
  | a :: u, b :: v => (some a, some b) :: zipPad pad u v

/-- The convolution word of the pair `(x, y)` under a padding
convention. -/
def conv (p : Padding) (x y : ℕ) : List (Option Bool × Option Bool) :=
  zipPad p.symbol (word x) (word y)

/-- The relation on positive integers recognized by the automaton `M`
under the padding convention `p`. -/
def rel (p : Padding) {σ : Type} (M : NFA (Option Bool × Option Bool) σ)
    (x y : ℕ) : Prop :=
  0 < x ∧ 0 < y ∧ conv p x y ∈ M.accepts

/-- The `T`-path from `x` of length `i` never leaves from `1`: `1` is
halted. -/
def HaltedPath (x i : ℕ) : Prop :=
  ∀ k < i, collatzT^[k] x ≠ 1

/-- `x` reaches `y` along a halted `T`-path. -/
def Reaches (x y : ℕ) : Prop :=
  ∃ i, HaltedPath x i ∧ collatzT^[i] x = y

/-- `S` contains every nonempty finite halted `T`-orbit pair. -/
def OrbitPairs (S : ℕ → ℕ → Prop) : Prop :=
  ∀ x i, 0 < x → 1 ≤ i → HaltedPath x i → S x (collatzT^[i] x)

/-- `S` contains every nonterminal `T` edge. -/
def AllEdge (S : ℕ → ℕ → Prop) : Prop :=
  ∀ n, 1 < n → S n (collatzT n)

/-- The statement of claim L9483. -/
def statement : Prop :=
  (∀ (p : Padding) (σ : Type) [Fintype σ]
      (M : NFA (Option Bool × Option Bool) σ),
    OrbitPairs (rel p M) →
    ∀ [WellFounded (fun z x => rel p M x z)],
      (∀ y, 0 < y → ¬ 3 ∣ y →
        ∃ x, 0 < x ∧ ¬ 3 ∣ x ∧ Reaches x y ∧
          WellFounded.rank (fun z x => rel p M x z) y + Ordinal.omega0 ≤
            WellFounded.rank (fun z x => rel p M x z) x) ∧
      Ordinal.omega0 ^ 2 ≤
        ⨆ x : {x : ℕ // 0 < x},
          (WellFounded.rank (fun z x => rel p M x z) x + 1) ∧
      ∀ d : ℕ, ¬ ∃ F : ℕ → Fin d × ℕ, ∀ x y, rel p M x y →
        Prod.Lex (· < ·) (· < ·) (F y) (F x)) ∧
  (∀ S : ℕ → ℕ → Prop, (∀ a b c, S a b → S b c → S a c) → AllEdge S →
    OrbitPairs S)

end Collatz.L9483
