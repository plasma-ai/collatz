/-
Collatz/ModelsComputation/L9492_RegularBoundedOddHeight/Statement.lean -- the
statement of claim L9492 (regular numeral sets at bounded odd height are
finite).

Wiki claim: wiki/theory/models_computation/L9492_regular_bounded_odd_height.
Statement field: For the shortcut Collatz map halted at 1, let H_K be the
positive integers reaching 1 with at most K odd steps. For every integer
radix b>=2 that is not a power of 2, and every integer K>=0, each base-b
regular subset of H_K is finite. Consequently, a nonnegative integer matrix
readout in such a radix that is weakly decreasing on unit shortcut edges and
drops by at least 1 on odd unit edges has finite unit sublevel sets.

Rendering notes:

* The shortcut map is the shared `collatzT`. "Halted at 1" means the orbit
  stops at its first visit to 1: `n ∈ heightSet K` (`H_K`) when `n > 0` and
  some `t` has `T^[t] n = 1`, `T^[i] n ≠ 1` for every `i < t`, and at most
  `K` odd steps among those `t` steps (`oddSteps n t ≤ K`, the shared odd-step
  count). Edges of the halted map have source `n > 1`.
* "Not a power of 2" is `∀ m, b ≠ 2 ^ m`; the radix and `K` are naturals with
  `b ≥ 2`.
* The canonical base-`b` numeral of `n` is `numeral b n`: Mathlib's
  `Nat.digits b n` (least significant digit first, no leading zeros), each
  digit read as an element of `Fin b` (for `b ≥ 2` every digit is kept).
  "Base-b regular" is `IsBaseRegular b S`: the language of the numerals of
  the members of `S` is regular (Mathlib's `Language.IsRegular`, a finite
  DFA over the digit alphabet `Fin b`) when read least significant digit
  first (`lsbLanguage`) or when read in the written order, most significant
  digit first (`msbLanguage`). Either reading suffices for the hypothesis;
  the two are equivalent since regularity is closed under reversal.
* A nonnegative integer matrix readout in radix `b` is `MatrixReadout b d`:
  digit matrices `mat a` (`a : Fin b`) in `Matrix (Fin d) (Fin d) ℕ`, an
  output row `out` and an initial vector `init` in `Fin d → ℕ`, of any
  dimension `d`. Its value `h(n) = o M_(last digit) ... M_(first digit) v`
  is stated for both readings of "first digit": `lsbValue`, the first digit
  being the least significant, and `msbValue`, the first digit being the
  most significant. Both readings are asserted.
* A unit is a positive integer not divisible by 3. "Weakly decreasing on
  unit shortcut edges and drops by at least 1 on odd unit edges" is
  `PaysUnitEdges h`: for every `n > 1` with `3 ∤ n`, `h (T n) ≤ h n`, and
  `h (T n) + 1 ≤ h n` when `n` is odd. "Finite unit sublevel sets" is that
  `{n | 0 < n ∧ ¬ 3 ∣ n ∧ h n ≤ B}` is finite for every `B : ℕ`.
-/
import Mathlib
import Collatz.Core

namespace Collatz.L9492

/-- `H_K`: the positive integers whose shortcut orbit, halted at its first
visit to 1, reaches 1 using at most `K` odd steps. -/
def heightSet (K : ℕ) : Set ℕ :=
  {n | 0 < n ∧ ∃ t : ℕ, collatzT^[t] n = 1 ∧ (∀ i < t, collatzT^[i] n ≠ 1) ∧
    oddSteps n t ≤ K}

/-- The canonical base-`b` numeral of `n`, least significant digit first,
each digit read as an element of `Fin b` (for `b ≥ 2` every digit of
`Nat.digits b n` is kept). -/
def numeral (b n : ℕ) : List (Fin b) :=
  (Nat.digits b n).filterMap fun d => if h : d < b then some ⟨d, h⟩ else none

/-- The canonical numerals of the members of `S`, least significant digit
first. -/
def lsbLanguage (b : ℕ) (S : Set ℕ) : Language (Fin b) :=
  {w | ∃ n ∈ S, w = numeral b n}

/-- The canonical numerals of the members of `S` in the written order, most
significant digit first. -/
def msbLanguage (b : ℕ) (S : Set ℕ) : Language (Fin b) :=
  {w | ∃ n ∈ S, w = (numeral b n).reverse}

/-- `S` is base-`b` regular: its numeral language is regular, read in
either digit order. -/
def IsBaseRegular (b : ℕ) (S : Set ℕ) : Prop :=
  (lsbLanguage b S).IsRegular ∨ (msbLanguage b S).IsRegular

/-- A nonnegative integer matrix readout in radix `b` and dimension `d`:
digit matrices, an output row and an initial vector, all with natural
entries. -/
structure MatrixReadout (b d : ℕ) where
  mat : Fin b → Matrix (Fin d) (Fin d) ℕ
  out : Fin d → ℕ
  init : Fin d → ℕ

namespace MatrixReadout

variable {b d : ℕ}

/-- `h(n) = o M_(last digit) ... M_(first digit) v` with the first digit the
least significant one. -/
def lsbValue (R : MatrixReadout b d) (n : ℕ) : ℕ :=
  dotProduct R.out (Matrix.mulVec ((numeral b n).reverse.map R.mat).prod R.init)

/-- `h(n) = o M_(last digit) ... M_(first digit) v` with the first digit the
most significant one. -/
def msbValue (R : MatrixReadout b d) (n : ℕ) : ℕ :=
  dotProduct R.out (Matrix.mulVec ((numeral b n).map R.mat).prod R.init)

end MatrixReadout

/-- Weakly decreasing on every unit shortcut edge `n → T(n)` (`n > 1`,
`3 ∤ n`), and dropping by at least 1 on the odd ones. -/
def PaysUnitEdges (h : ℕ → ℕ) : Prop :=
  ∀ n : ℕ, 1 < n → ¬ 3 ∣ n →
    h (collatzT n) ≤ h n ∧ (n % 2 = 1 → h (collatzT n) + 1 ≤ h n)

/-- Every unit sublevel set `{n unit : h(n) ≤ B}` is finite. -/
def UnitSublevelsFinite (h : ℕ → ℕ) : Prop :=
  ∀ B : ℕ, {n : ℕ | 0 < n ∧ ¬ 3 ∣ n ∧ h n ≤ B}.Finite

/-- "For every integer radix b>=2 that is not a power of 2, and every integer
K>=0, each base-b regular subset of H_K is finite." -/
def regularPart : Prop :=
  ∀ b : ℕ, 2 ≤ b → (∀ m : ℕ, b ≠ 2 ^ m) → ∀ K : ℕ, ∀ S : Set ℕ,
    S ⊆ heightSet K → IsBaseRegular b S → S.Finite

/-- "A nonnegative integer matrix readout in such a radix that is weakly
decreasing on unit shortcut edges and drops by at least 1 on odd unit edges
has finite unit sublevel sets", for both digit-order readings. -/
def readoutPart : Prop :=
  ∀ b : ℕ, 2 ≤ b → (∀ m : ℕ, b ≠ 2 ^ m) → ∀ (d : ℕ) (R : MatrixReadout b d),
    (PaysUnitEdges R.lsbValue → UnitSublevelsFinite R.lsbValue) ∧
    (PaysUnitEdges R.msbValue → UnitSublevelsFinite R.msbValue)

/-- The full claim: regular subsets of bounded odd height are finite in
every radix that is not a power of 2, and paying matrix readouts in such a
radix have finite unit sublevel sets. -/
def statement : Prop :=
  regularPart ∧ readoutPart

end Collatz.L9492
