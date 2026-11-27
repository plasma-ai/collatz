/-
Collatz/ModelsComputation/L5428_ShortFertileBoxedFloor/Statement.lean -- the
statement of claim L5428 (a constructive boxed floor with fertile inputs and
short depth).

Wiki claim: wiki/theory/models_computation/moving_scale_hubs/L5428_short_fertile_boxed_floor.
Statement field: Let theta=41/64 and c=236623599/222935164968095780060. For
every positive fertile odd integer b and X>=64b, at least c(X/b)^theta
distinct fertile odd integers n reach b with the whole path at most X and at
most 1+ceil(32 log_2 X) odd-to-odd edges. With C0=2^40, B0=9330 and
X=(A/2-1)/C0>=64b, the selected-support code gives at least
(c/B0)(X/b)^theta distinct supported lower entrances across heights A and 2A,
whose odd parts reach b below A/2 in at most 6+ceil(32 log_2 X) odd edges.

Rendering notes:

* "Fertile" is `¬ 3 ∣ n` (the L5412 usage); "positive odd" is
  `n % 2 = 1`, which forces `n ≥ 1`. `theta = 41/64` and `c` are the
  literals `(41 : ℝ) / 64` and the displayed rational; `(X/b)^theta` is
  the real power `Real.rpow`. `C0 = 2 ^ 40` and `B0 = 9330` are written out
  as literals, `c / B0` as `c / 9330`.
* The map is the charter map `collatzC` (the "ordinary 3n+1" path of the
  proof, whose peaks are the `3n+1` values): "`n` reaches `b`" is
  `∃ k, collatzC^[k] n = b`, and "the whole path is at most `X`" is
  `(collatzC^[j] n : ℝ) ≤ X` for every `j ≤ k`, `X` real.
* The odd-to-odd edges of the path from `n` to `b` are the odd steps among
  its first `k` values: each odd value on the path is followed by exactly
  one odd-to-odd edge (`3x+1` and the halvings up to the next odd value),
  and the end value `b` is odd. `oddEdges n k` counts the `j < k` with
  `collatzC^[j] n` odd.
* "At least `c (X/b)^theta` distinct fertile odd integers `n` reach `b` ...
  with at most `1 + ceil(32 log_2 X)` odd-to-odd edges" is the lower bound
  by the `Set.ncard` of the set of fertile odd `n` that have some `k` with
  `collatzC^[k] n = b`, the whole path `≤ X`, and `oddEdges n k ≤
  1 + ⌈32 log_2 X⌉₊`. The ceiling is the natural ceiling (`X ≥ 64`, so
  `log_2 X > 0`); the set is finite (its elements are at most `X`), so the
  `ncard` is its cardinality.
* "Dyadic `A`" is `IsDyadic A` of L5405 (`A = 2 ^ k`, `k ≥ 2`); `A/2` is
  exact. `X = (A/2 - 1)/2^40` is the real `((A : ℝ) / 2 - 1) / 2 ^ 40`, and
  `X ≥ 64 b` is `64 * (b : ℝ) ≤ X`. The second part is also quantified over
  the positive fertile odd `b` of the first, with no residue or
  reaching-`4A` hypothesis.
* "Supported lower entrances at height `H`" are the elements of
  `S_H^- = {e < H/2 : w_H(e) > 0}`, the finset `SA H` of L5416 (L5413's
  selected first-boundary weights `w`). "Across heights `A` and `2A`" is a
  pair of finsets `E₁ ⊆ SA A` and `E₂ ⊆ SA (2 * A)`; they are finsets of
  distinct integers, and the two heights' entrances are also required
  disjoint (`Disjoint E₁ E₂`), so `E₁.card + E₂.card` counts distinct
  entrances. The bound is `(c / 9330) (X/b)^theta ≤ E₁.card + E₂.card`.
* "Whose odd parts reach `b` below `A/2` in at most `6 + ceil(32 log_2 X)`
  odd edges" is, for every entrance `e ∈ E₁ ∪ E₂`: the odd part `oddPart e`
  (`n / 2 ^ v_2(n)` of the corpus) has some `k` with
  `collatzC^[k] (oddPart e) = b`, every value `collatzC^[j] (oddPart e)`
  (`j ≤ k`) below `A / 2` (natural division, exact), and
  `oddEdges (oddPart e) k ≤ 6 + ⌈32 log_2 X⌉₊` with `X` the real of the
  second part. Its "below `A/2`" is the whole path, not only its end.
-/
import Mathlib.Analysis.SpecialFunctions.Log.Base
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Data.Set.Card
import Collatz.ModelsComputation.L5416_UnitEntranceCap.Statement

namespace Collatz.L5428

open Collatz Collatz.L5405 Collatz.L5413 Collatz.L5416

/-- `oddEdges n k`: the number of odd-to-odd edges on the first `k` steps of
the charter orbit of `n`, i.e. the `j < k` with `collatzC^[j] n` odd. -/
def oddEdges (n k : ℕ) : ℕ :=
  ((Finset.range k).filter (fun j => collatzC^[j] n % 2 = 1)).card

/-- The full claim: the boxed floor on fertile odd integers with odd-edge
depth `1 + ⌈32 log_2 X⌉`, and the selected-support code of depth
`6 + ⌈32 log_2 X⌉` across heights `A` and `2A`. -/
def statement : Prop :=
  ∀ b : ℕ, b % 2 = 1 → ¬ 3 ∣ b →
    (∀ X : ℝ, 64 * (b : ℝ) ≤ X →
      (236623599 / 222935164968095780060 : ℝ) * (X / b) ^ ((41 : ℝ) / 64) ≤
        ({n : ℕ | n % 2 = 1 ∧ ¬ 3 ∣ n ∧ ∃ k : ℕ, collatzC^[k] n = b ∧
            (∀ j ≤ k, (collatzC^[j] n : ℝ) ≤ X) ∧
            oddEdges n k ≤ 1 + ⌈32 * Real.logb 2 X⌉₊}.ncard : ℝ)) ∧
    (∀ A : ℕ, IsDyadic A → 64 * (b : ℝ) ≤ ((A : ℝ) / 2 - 1) / 2 ^ 40 →
      ∃ E₁ E₂ : Finset ℕ, E₁ ⊆ SA A ∧ E₂ ⊆ SA (2 * A) ∧ Disjoint E₁ E₂ ∧
        (236623599 / 222935164968095780060 : ℝ) / 9330 *
            ((((A : ℝ) / 2 - 1) / 2 ^ 40) / b) ^ ((41 : ℝ) / 64) ≤
          (E₁.card : ℝ) + (E₂.card : ℝ) ∧
        ∀ e ∈ E₁ ∪ E₂, ∃ k : ℕ, collatzC^[k] (oddPart e) = b ∧
          (∀ j ≤ k, collatzC^[j] (oddPart e) < A / 2) ∧
          oddEdges (oddPart e) k ≤
            6 + ⌈32 * Real.logb 2 (((A : ℝ) / 2 - 1) / 2 ^ 40)⌉₊)

end Collatz.L5428
