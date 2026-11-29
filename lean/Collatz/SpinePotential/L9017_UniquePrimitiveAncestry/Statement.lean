/-
Collatz/SpinePotential/L9017_UniquePrimitiveAncestry/Statement.lean -- the
statement of claim L9017 (unique primitive ancestry).

Wiki claim: wiki/theory/spine_potential/paid_excursion/L9017_unique_primitive_ancestry.
Statement field: Every finite native-three parity word with all nonempty prefix coefficients
greater than one has exactly one factorization into primitive words.
In the positive primitive graph of L9003, if the forward orbit of z
never repeats a state, the ancestor sets of its distinct direct
primitive predecessors are disjoint. Including z itself, the ancestor
count obeys A(z)=1+sum_p A(p)<=z. No exponential rank price is asserted.

Rendering notes:

* Words, coefficients, primitivity, literal words, edges and paths are
  those of L9003 (`Collatz.L9003.coeff`, `Primitive`, `Edge`, `IsPath`),
  over the shortcut map `collatzT`; "native-three" is the coefficient
  `3 ^ #ones / 2 ^ |W|` of L9003.
* `Live W` says every nonempty prefix `V` of `W` has `1 < coeff V`
  ("all nonempty prefix coefficients greater than one"); the empty word is
  live. A factorization of `W` into primitive words is a list `F` of
  primitive words with `F.flatten = W`; "exactly one" is `∃!` over such
  lists.
* The second sentence is read for every positive integer `z`, with
  "the forward orbit of `z` never repeats a state" as injectivity of
  `i ↦ T^i z`. The conclusion has three parts, all under that
  hypothesis: disjointness of `ancestors p` and `ancestors q` for distinct
  direct primitive predecessors `p`, `q` (`Edge p z`, `Edge q z`); the
  recurrence `A(z) = 1 + ∑ A(p)`; and `A(z) ≤ z`.
* `ancestors z` is the set of positive integers `a` joined to `z` by a
  path of the positive primitive graph with any number of edges (zero
  allowed, so `z` is its own ancestor). `A z = (ancestors z).encard` in
  `ℕ∞`, so that finiteness is part of `A(z) ≤ z`. The sum over the direct
  primitive predecessors is the finite sum `∑ᶠ p ∈ {p | Edge p z}`.
* The closing sentence "No exponential rank price is asserted" is a
  non-assertion and has no formal counterpart.
* All three conclusions of part 2, including `A(z) ≤ z`, are stated
  under the non-repeating-orbit hypothesis on `z`, as the card's sentence
  groups them; the statement does not assert `A(z) ≤ z` for other `z`.
-/
import Mathlib
import Collatz.Core
import Collatz.SpinePotential.L9003_PrimitivePredecessorRank.Statement

namespace Collatz.L9017

open Collatz.L9003

/-- A word is live when every nonempty prefix has coefficient above one. -/
def Live (W : List Bool) : Prop :=
  ∀ V : List Bool, V <+: W → V ≠ [] → 1 < coeff V

/-- `F` is a factorization of `W` into primitive words. -/
def IsFactorization (W : List Bool) (F : List (List Bool)) : Prop :=
  (∀ V ∈ F, Primitive V) ∧ F.flatten = W

/-- The ancestors of `z` in the positive primitive graph: the positive
integers with a path (of any number of edges, including none) to `z`. -/
def ancestors (z : ℕ) : Set ℕ :=
  {a | ∃ (k : ℕ) (p : ℕ → ℕ), IsPath p k ∧ p 0 = a ∧ p k = z}

/-- The ancestor count `A(z)`. -/
noncomputable def ancCount (z : ℕ) : ℕ∞ :=
  (ancestors z).encard

/-- The statement of L9017. -/
def statement : Prop :=
  (∀ W : List Bool, Live W → ∃! F : List (List Bool), IsFactorization W F) ∧
  (∀ z : ℕ, 0 < z → Function.Injective (fun i : ℕ => collatzT^[i] z) →
    (∀ p q : ℕ, Edge p z → Edge q z → p ≠ q → Disjoint (ancestors p) (ancestors q)) ∧
    ancCount z = 1 + ∑ᶠ p ∈ {p : ℕ | Edge p z}, ancCount p ∧
    ancCount z ≤ z)

end Collatz.L9017
