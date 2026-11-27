/-
Collatz/ModelsComputation/L8283_TranslationDriftObstruction/Statement.lean -- the
statement of claim L8283 (translation drift obstruction).

Wiki claim: wiki/theory/models_computation/weak_proper_interpretations/L8283_translation_drift_obstruction.
Statement field: For the actual recursion z(1)=s, z(2m)=Fz(m)+c,
z(2m+1)=z(m)+v in a finite-dimensional real Euclidean space,
let K=span{F^j v:j>=0}. If F restricted to K is invertible, then
W(n)=floor(log_2 n)+||z(n)||^2 is not weak on every shortcut Collatz
edge n>=2. More generally, a bounded orbit of the actual initial
state under the odd affine map excludes this readout format.
The long-tail leading inequalities and even weakness alone are
insufficient, as witnessed by F(a,b,c)=(a+c,-b+c,0), v=(0,0,1),
s=0 and zero even translation: they hold but W(3)<W(5).

Rendering notes:

* The finite-dimensional real Euclidean space is quantified as a
  universe-monomorphic `E : Type` with `NormedAddCommGroup`,
  `InnerProductSpace ℝ` and `FiniteDimensional ℝ`; `F` is a linear
  map, `v c s : E`. The actual recursion is `IsActual F c G s z`: the
  state `z : ℕ → E` has `z 1 = s` and, for every `m ≥ 1`,
  `z (2m) = F (z m) + c` and `z (2m+1) = G (z m)`; the translation
  model is `G = fun x => x + v`. The value `z 0` is unconstrained and
  never read.
* `W(n)` is `readout z n = ⌊log₂ n⌋ + ‖z n‖²` with `Nat.log 2`; the
  shortcut Collatz map is the corpus's `collatzT` (`n/2`, `(3n+1)/2`),
  and "weak on every shortcut Collatz edge `n ≥ 2`" is
  `WeakOnShortcutEdges z`: `W(T n) ≤ W(n)` for all `n ≥ 2`. "Is not
  weak on every edge" is the negation of that.
* `K` is `driftSpace F v`, the submodule spanned by the orbit
  `F^j v`; "`F` restricted to `K` is invertible" is
  `Set.BijOn F K K` (`K` is `F`-invariant).
* "A bounded orbit of the actual initial state under the odd affine
  map" is a bounded range of `k ↦ G^[k] s` for an odd map
  `G : E →ᵃ[ℝ] E` (an affine map), in the same recursion with arbitrary
  linear even part `F` and even translation `c`; no hypothesis relates
  `G` to a translation.
* "The long-tail leading inequalities" are rendered as the four
  families the card's proof derives from the long ones tails:
  (TC) `⟨v, z(3m+2) - z(m)⟩ ≤ ‖v‖²` for `m ≥ 1`; `a_j ≤ a_(j+1)`;
  `a_(popcount 3h) ≤ a_(popcount h)`; `b_(popcount 3h) ≤ b_(popcount h)`
  for every `h ≥ 0`, where `a_j = ‖F^j v‖²` and `b_j = ⟨v, F^j v⟩`
  and `popcount` is the digit sum of the binary expansion. "Even
  weakness" is `W(n/2) ≤ W(n)` for even `n ≥ 2`
  (`EvenWeakOnShortcutEdges`).
* The singular example is `E = EuclideanSpace ℝ (Fin 3)` with
  `F` the matrix `[[1,0,1],[0,-1,1],[0,0,0]]` (so `F(a,b,c) =
  (a+c, -b+c, 0)`), `v = (0,0,1)`, `s = 0`, zero even translation
  `c = 0`, odd map `x ↦ x + v`; the claim is quantified over the
  state `z` of that recursion, and its conclusion is the
  conjunction of the leading inequalities, even weakness and
  `W(3) < W(5)` (`readout z 3 < readout z 5`).
-/
import Mathlib
import Collatz.Core

namespace Collatz.L8283

open RealInnerProductSpace

/-- The number of ones in the binary expansion of `n`. -/
def popcount (n : ℕ) : ℕ :=
  (Nat.digits 2 n).sum

/-- The actual recursion `z(1) = s`, `z(2m) = F z(m) + c`,
`z(2m+1) = G z(m)` for `m ≥ 1`. -/
def IsActual {E : Type} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    (F : E →ₗ[ℝ] E) (c : E) (G : E → E) (s : E) (z : ℕ → E) : Prop :=
  z 1 = s ∧ ∀ m : ℕ, 1 ≤ m → z (2 * m) = F (z m) + c ∧ z (2 * m + 1) = G (z m)

/-- The readout `W(n) = ⌊log₂ n⌋ + ‖z(n)‖²`. -/
noncomputable def readout {E : Type} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    (z : ℕ → E) (n : ℕ) : ℝ :=
  (Nat.log 2 n : ℝ) + ‖z n‖ ^ 2

/-- `W` is weak on every shortcut Collatz edge `n ≥ 2`:
`W(T n) ≤ W(n)`. -/
def WeakOnShortcutEdges {E : Type} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    (z : ℕ → E) : Prop :=
  ∀ n : ℕ, 2 ≤ n → readout z (collatzT n) ≤ readout z n

/-- Even weakness: `W(n/2) ≤ W(n)` for even `n ≥ 2`. -/
def EvenWeakOnShortcutEdges {E : Type} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    (z : ℕ → E) : Prop :=
  ∀ n : ℕ, 2 ≤ n → n % 2 = 0 → readout z (collatzT n) ≤ readout z n

/-- The drift cyclic space `K = span {F^j v : j ≥ 0}`. -/
def driftSpace {E : Type} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    (F : E →ₗ[ℝ] E) (v : E) : Submodule ℝ E :=
  Submodule.span ℝ (Set.range fun j : ℕ => (F ^ j) v)

/-- The long-tail leading inequalities: (TC), `a_j ≤ a_(j+1)`,
`a_(popcount 3h) ≤ a_(popcount h)` and
`b_(popcount 3h) ≤ b_(popcount h)`, with `a_j = ‖F^j v‖²` and
`b_j = ⟨v, F^j v⟩`. -/
def LongTailLeading {E : Type} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    (F : E →ₗ[ℝ] E) (v : E) (z : ℕ → E) : Prop :=
  (∀ m : ℕ, 1 ≤ m → ⟪v, z (3 * m + 2) - z m⟫ ≤ ‖v‖ ^ 2) ∧
  (∀ j : ℕ, ‖(F ^ j) v‖ ^ 2 ≤ ‖(F ^ (j + 1)) v‖ ^ 2) ∧
  (∀ h : ℕ, ‖(F ^ popcount (3 * h)) v‖ ^ 2 ≤ ‖(F ^ popcount h) v‖ ^ 2) ∧
  (∀ h : ℕ, ⟪v, (F ^ popcount (3 * h)) v⟫ ≤ ⟪v, (F ^ popcount h) v⟫)

/-- The singular boundary map `F(a,b,c) = (a+c, -b+c, 0)`. -/
noncomputable def exF : EuclideanSpace ℝ (Fin 3) →ₗ[ℝ] EuclideanSpace ℝ (Fin 3) :=
  Matrix.toEuclideanLin !![1, 0, 1; 0, -1, 1; 0, 0, 0]

/-- The drift vector `v = (0,0,1)`. -/
noncomputable def exV : EuclideanSpace ℝ (Fin 3) :=
  EuclideanSpace.single 2 1

/-- If `F` restricted to the drift space is invertible, `W` is not weak
on every shortcut Collatz edge `n ≥ 2`. -/
def invertibleDrift : Prop :=
  ∀ (E : Type) [NormedAddCommGroup E] [InnerProductSpace ℝ E] [FiniteDimensional ℝ E]
    (F : E →ₗ[ℝ] E) (v c s : E) (z : ℕ → E),
    IsActual F c (fun x => x + v) s z →
    Set.BijOn F (driftSpace F v : Set E) (driftSpace F v : Set E) →
    ¬ WeakOnShortcutEdges z

/-- A bounded orbit of the actual initial state under the odd affine map
excludes the readout format. -/
def boundedOddOrbit : Prop :=
  ∀ (E : Type) [NormedAddCommGroup E] [InnerProductSpace ℝ E] [FiniteDimensional ℝ E]
    (F : E →ₗ[ℝ] E) (c s : E) (G : E →ᵃ[ℝ] E) (z : ℕ → E),
    IsActual F c G s z →
    Bornology.IsBounded (Set.range fun k : ℕ => (⇑G)^[k] s) →
    ¬ WeakOnShortcutEdges z

/-- The long-tail leading inequalities and even weakness hold for the
singular example with `s = 0` and zero even translation, yet
`W(3) < W(5)`. -/
def singularExample : Prop :=
  ∀ z : ℕ → EuclideanSpace ℝ (Fin 3),
    IsActual exF 0 (fun x => x + exV) 0 z →
    LongTailLeading exF exV z ∧ EvenWeakOnShortcutEdges z ∧ readout z 3 < readout z 5

/-- The full claim: the invertible-drift obstruction, the bounded odd
orbit obstruction, and the singular boundary example. -/
def statement : Prop :=
  invertibleDrift ∧ boundedOddOrbit ∧ singularExample

end Collatz.L8283
