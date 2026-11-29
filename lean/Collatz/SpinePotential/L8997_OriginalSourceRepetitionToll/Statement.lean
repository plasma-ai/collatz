/-
Collatz/SpinePotential/L8997_OriginalSourceRepetitionToll/Statement.lean -- the
statement of claim L8997 (prefix-inclusive repetition toll at an original
source and the Thue-Morse high-growth code).

Wiki claim: wiki/theory/spine_potential/paid_excursion/L8997_original_source_repetition_toll.
Statement field: Write T_W(x)=(P_W*x+B_W)/Q_W for a finite native-three parity word,
with Q_W=2^|W|. If one positive integer m literally admits U V^r,
r>=2, and D=P_V-Q_V>0, then the positive integer
R=D*(P_U*m+B_U)+Q_U*B_V is divisible by 2^(|U|+r|V|), and
2^(|U|+r|V|)<=R<P_(UV)*m+B_(UV).
For the infinite code obtained by replacing the Thue-Morse symbols 0,1
by 1101,1110, its unique 2-adic source is irrational. A positive integer
agreeing through H>=12 letters satisfies
H<24*log(m+23/11)/log(4096/729).

Rendering notes:

* Words are `List Bool` (`true` = odd letter 1, `false` = even letter 0);
  an infinite code is `ℕ → Bool`. `wordP W = 3 ^ (number of true letters)`,
  `wordQ W = 2 ^ |W|`, and `wordB` is the additive term of the affine
  composite of the native-three steps `x ↦ (3x+1)/2` (letter 1) and
  `x ↦ x/2` (letter 0), applied in reading order, by the front
  recursion `B(e :: W) = e * P(W) + 2 * B(W)` (the composite of the first
  step with `T_W`), so that `T_W(x) = (P_W x + B_W)/Q_W`.
* "m literally admits W" is that the shortcut orbit of `m` (`collatzT`)
  has parity `parityVec m j` equal to the letter `W[j]` for every `j < |W|`
  (`agrees`, `admits`). `U V^r` is `U ++ (List.replicate r V).flatten`.
* Part 1 is stated for all words `U`, `V` and all `r ≥ 2`, `m > 0`, with
  `D = P_V - Q_V > 0` rendered as `wordQ V < wordP V`; `R` is an integer
  named by its defining equation, and "positive integer, divisible by
  `2^(|U|+r|V|)`, between `2^(|U|+r|V|)` and `P_(UV) m + B_(UV)`" are the
  four conjuncts `0 < R`, divisibility, `2^L ≤ R`, `R < …`.
* The Thue-Morse word `thueMorse` is given by the identities
  `t(0) = 0`, `t(2j) = t(j)`, `t(2j+1) = 1 - t(j)`. The code `tmCode`
  replaces the symbol 0 by the block `1101` and 1 by `1110`, so
  `tmCode j` is the letter `j % 4` of the block of `t(j / 4)`.
* A "2-adic source" of a code `w` is `z ∈ ℤ_[2]` that starts a 2-adic
  shortcut orbit `x 0 = z`, `x (j+1) = T(x j)`, with parity `w j`; the
  division by 2 is rendered division-free as `2 * x (j+1) = 3 * x j + 1`
  (letter 1) or `= x j` (letter 0), which forces the parity of `x j`
  (`HasCode`). "Its unique 2-adic source is irrational" states both the
  unique existence (`∃!`) and that the source is not a rational with odd
  denominator, `Irrational2` (the rationals inside ℤ_[2] are exactly the
  `p / q` with `q` odd).
* "A positive integer agreeing through H letters" is `agrees m tmCode H`
  (the shortcut orbit of `m` has the first `H` letters of the code), with
  `m > 0`, `H ≥ 12`; the bound is in ℝ with the natural logarithm.
-/
import Collatz.Core
import Mathlib.NumberTheory.Padics.PadicIntegers
import Mathlib.Analysis.SpecialFunctions.Log.Basic

namespace Collatz.L8997

/-- `P_W = 3 ^ (number of odd letters)` of a native-three parity word. -/
def wordP (W : List Bool) : ℕ := 3 ^ W.count true

/-- `Q_W = 2 ^ |W|`. -/
def wordQ (W : List Bool) : ℕ := 2 ^ W.length

/-- The additive term `B_W` of `T_W(x) = (P_W x + B_W) / Q_W`, by the front
recursion `B(e :: W) = e * P(W) + 2 * B(W)`. -/
def wordB : List Bool → ℕ
  | [] => 0
  | e :: W => (if e then wordP W else 0) + 2 * wordB W

/-- The shortcut orbit of `m` has parity `w j` at each step `j < H`. -/
def agrees (m : ℕ) (w : ℕ → Bool) (H : ℕ) : Prop :=
  ∀ j < H, parityVec m j = if w j then 1 else 0

/-- The positive integer `m` literally admits the finite word `W`. -/
def admits (m : ℕ) (W : List Bool) : Prop :=
  agrees m (fun j => W.getD j false) W.length

/-- The Thue-Morse sequence: `t 0 = 0`, `t (2j) = t j`, `t (2j+1) = 1 - t j`. -/
def thueMorse : ℕ → Bool
  | 0 => false
  | n + 1 => if (n + 1) % 2 = 0 then thueMorse ((n + 1) / 2) else !thueMorse ((n + 1) / 2)
decreasing_by all_goals omega

/-- The block replacing a Thue-Morse symbol: `0 ↦ 1101`, `1 ↦ 1110`. -/
def tmBlock (b : Bool) : List Bool :=
  if b then [true, true, true, false] else [true, true, false, true]

/-- The infinite parity code obtained from Thue-Morse by the substitution
`0 ↦ 1101`, `1 ↦ 1110`. -/
def tmCode (j : ℕ) : Bool := (tmBlock (thueMorse (j / 4))).getD (j % 4) false

/-- `z ∈ ℤ_[2]` is a 2-adic source of the parity code `w`: an orbit of the
native-three shortcut map on ℤ_[2] from `z` with parities `w`. -/
def HasCode (w : ℕ → Bool) (z : ℤ_[2]) : Prop :=
  ∃ x : ℕ → ℤ_[2], x 0 = z ∧ ∀ j, 2 * x (j + 1) = if w j then 3 * x j + 1 else x j

/-- `z ∈ ℤ_[2]` is not a rational number (a quotient `p / q`, `q` odd). -/
def Irrational2 (z : ℤ_[2]) : Prop := ¬ ∃ p q : ℤ, Odd q ∧ z * q = p

def statement : Prop :=
  (∀ (U V : List Bool) (r m : ℕ), 2 ≤ r → 0 < m →
      admits m (U ++ (List.replicate r V).flatten) → wordQ V < wordP V →
      ∃ R : ℤ, R = ((wordP V : ℤ) - wordQ V) * (wordP U * m + wordB U) + wordQ U * wordB V ∧
        0 < R ∧ (2 : ℤ) ^ (U.length + r * V.length) ∣ R ∧
        (2 : ℤ) ^ (U.length + r * V.length) ≤ R ∧
        R < wordP (U ++ V) * m + wordB (U ++ V)) ∧
  ((∃! z : ℤ_[2], HasCode tmCode z) ∧ ∀ z : ℤ_[2], HasCode tmCode z → Irrational2 z) ∧
  (∀ m H : ℕ, 0 < m → 12 ≤ H → agrees m tmCode H →
      (H : ℝ) < 24 * Real.log (m + 23 / 11) / Real.log (4096 / 729))

end Collatz.L8997
