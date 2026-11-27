/-
Collatz/ModelsComputation/L1204_LiveLabelMaskAndBlockPairs/Statement.lean
-- the statement of claim L1204 (live label mask and block pairs).

Wiki claim: wiki/theory/models_computation/guarded_mod8/L1204_live_label_mask_and_block_pairs.
Statement field: In prefix-mod-16 T7, classify a dynamic copy as forced-hit when its fixed
parity window contains 111: the window has length 5 for f_q R, whose source
is 2q modulo 32, and length 7 for an odd suffix s in {1,3,5}, whose source
is 8q+s modulo 128. Exactly 14 of the 64 copies are forced-hit and 50 are
live. All forced-hit sources belong to E4={n: T^i(n)=7 modulo 8 for some
0<=i<=4}. Retaining A, all B and all 50 live copies simulates every guarded
canonical step with both endpoints outside E4, beyond the small numeral
exceptions. Masking a nonnegative value weak on these steps by the complement
of E4 makes it weak on all sufficiently large guarded steps.
For each live window w, set U=10110110, W=10110110110, E=00w00,
X=UEW^L, Y=WEW^L, with L>=1 sufficiently large. Both affine parity maps
expand, every X/Y concatenation avoids 111 and visits the target copy at
least once per block, and the swap numerator gamma_XY-gamma_YX has 2-adic valuation 8.
[map: shortcut T; live means finite-window admissible, not an infinite orbit]

Rendering notes:

* T is `collatzT`. The system is the prefix-mod-16 labelling of T7 of
  claim L1200 (`Collatz.L1200.labelWord`, `labelRules`, `ruleA`,
  `ruleB`, `ruleD`), whose letters, steps and canonical numerals are
  reused.
* A dynamic copy is a `Copy`: one of the four rules of D
  (`DRule`: `fR`, `fftR`, `fttR`, `tftR`) at an incoming label
  `q : Fin 16`; there are `4 * 16 = 64`. Its labelled rewrite rule is
  `(labelWord q lhs, labelWord q rhs)`, the member of
  `labelRules ruleD` at starting residue `q`.
* The source of `f_q R` is `2q` modulo 32 and of the odd suffixes
  `fft`, `ftt`, `tft` (s = 1, 3, 5) is `8q + s` modulo 128;
  `Copy.source` is the residue in `[0, 2^width)` and `Copy.width` is 5
  or 7. The fixed parity window `Copy.window` is the list of parities
  of `T^i(source)` for `i < width` (`true` is the parity 1); the
  first `width` parities of `T`-iterates depend only on the residue
  modulo `2^width`, so the representative `source` determines the
  window of every `n` in the class.
* Forced-hit means the window contains the three consecutive parities
  `111` (`[true, true, true]` is an infix); live is its negation. The
  counts are `14` and `50` out of `Fintype.card Copy = 64`.
* `E4` is `{n | ∃ i ≤ 4, T^i(n) % 8 = 7}`. "All forced-hit sources
  belong to E4" is read for every natural `n` in the residue class of
  the source modulo `2^width` (not only for positive or guarded `n`).
* Canonical numerals are L1200's: the numeral of `n ≥ 1` is `L w R`
  with `w` (`numeralBits n`) the binary digits below the leading 1,
  and its labelling is `labelWord 0 (canonical n)` (the reset by `L`
  makes the starting residue irrelevant).
* "Guarded" is `0 < n ∧ n % 8 ≠ 7` (the guard of T7: no dynamic rule
  has a source 7 modulo 8). The small numeral exceptions are `n` in
  `{1, 3, 5}`, which converge and carry fewer than three digits below
  the leading 1; every other guarded `n` is covered. "Retaining A, all
  B and all 50 live copies" is the rule set `retained`:
  `labelRules ruleA ∪ labelRules ruleB ∪ liveCopies`. "Simulates a
  guarded canonical step from `n` to `T n`" is a nonempty derivation
  `Relation.TransGen (Step retained)` from the labelled canonical
  numeral of `n` to the labelled canonical numeral of `T n`, asserted
  for every guarded `n` outside the exceptions with `n ∉ E4` and
  `T n ∉ E4`.
* A nonnegative value is `V : ℕ → ℝ` with `0 ≤ V n`; it is weak on a
  step `n -> T n` when `V (T n) ≤ V n`. The hypothesis is weakness on
  exactly the simulated steps (guarded, not in `{1, 3, 5}`, both
  endpoints outside E4). The mask is `Set.indicator E4ᶜ V`, and "weak
  on all sufficiently large guarded steps" is `∃ N, ∀ n ≥ N` with `n`
  guarded.
* Parity words are `List Bool` (`true` is the odd step `x -> (3x+1)/2`,
  `false` the even step `x -> x/2`), applied left to right: `affine Z`
  is the affine map `F_Z`, so `F_(AB) = F_B ∘ F_A`. Over `ℚ`,
  `F_Z(x) = (3^a x + gamma_Z) / 2^m` with `a = count true`,
  `m = length`; `gamma Z = 2^m F_Z(0)`, and `multiplier Z = 3^a / 2^m`.
  "Expands" is `1 < multiplier`.
* `U`, `W`, `E w`, `X w L = U ++ E w ++ W^L` and `Y w L = W ++ E w ++ W^L`
  are the words of the statement, the window `w` is the window of the
  live copy, and "with `L ≥ 1` sufficiently large" is
  `∃ L₀ ≥ 1, ∀ L ≥ L₀` (the conclusions hold for every such `L`).
  "Every X/Y concatenation avoids 111" is: for every finite sequence of
  choices of `X` or `Y`, the concatenated word has no `111` infix.
  "Visits the target copy at least once per block" is that the window
  `w` is an infix of `X` and of `Y`. The swap numerator is
  `gamma (X ++ Y) - gamma (Y ++ X)` and its 2-adic valuation is
  `padicValRat 2`.
-/
import Mathlib
import Collatz.Core
import Collatz.ModelsComputation.L1200_GuardedMod8RewritingEquivalence.Statement

namespace Collatz.L1204

open Collatz.L1200 (Sym LSym Step labelWord labelRules ruleA ruleB)

/-- The four rules of D. -/
inductive DRule : Type
  | fR | fftR | fttR | tftR
  deriving DecidableEq

instance : Fintype DRule :=
  ⟨{.fR, .fftR, .fttR, .tftR}, fun x => by cases x <;> simp⟩

/-- The left side of a rule of D. -/
def DRule.lhs : DRule → List Sym
  | .fR => [.f, .R]
  | .fftR => [.f, .f, .t, .R]
  | .fttR => [.f, .t, .t, .R]
  | .tftR => [.t, .f, .t, .R]

/-- The right side of a rule of D. -/
def DRule.rhs : DRule → List Sym
  | .fR => [.R]
  | .fftR => [.d0, .t, .f, .R]
  | .fttR => [.d1, .f, .t, .R]
  | .tftR => [.d2, .f, .f, .R]

/-- A dynamic copy of the prefix-mod-16 system: a rule of D at an
incoming label. -/
structure Copy : Type where
  rule : DRule
  label : Fin 16
  deriving DecidableEq, Fintype

/-- The labelled rewrite rule of a dynamic copy. -/
def Copy.labelled (c : Copy) : List LSym × List LSym :=
  (labelWord c.label c.rule.lhs, labelWord c.label c.rule.rhs)

/-- The source residue of a dynamic copy: `2q` modulo 32 for `f_q R`,
`8q + s` modulo 128 for the odd suffix `s = 1, 3, 5`. -/
def Copy.source (c : Copy) : ℕ :=
  match c.rule with
  | .fR => 2 * c.label.val
  | .fftR => 8 * c.label.val + 1
  | .fttR => 8 * c.label.val + 3
  | .tftR => 8 * c.label.val + 5

/-- The length of the fixed parity window of a dynamic copy; its
source is a residue modulo `2 ^ width`. -/
def Copy.width (c : Copy) : ℕ :=
  match c.rule with
  | .fR => 5
  | _ => 7

/-- The fixed parity window of a dynamic copy: the parities of the
first `width` iterates of `T` from its source. -/
def Copy.window (c : Copy) : List Bool :=
  (List.range c.width).map fun i => decide (collatzT^[i] c.source % 2 = 1)

/-- A dynamic copy is forced-hit when its window contains `111`. -/
abbrev forcedHit (c : Copy) : Prop :=
  [true, true, true] <:+: c.window

/-- A dynamic copy is live when its window avoids `111`. -/
abbrev live (c : Copy) : Prop :=
  ¬ forcedHit c

/-- The 14 forced-hit and 50 live copies among the 64. -/
def classification : Prop :=
  Fintype.card Copy = 64 ∧ (Finset.univ.filter forcedHit).card = 14 ∧
    (Finset.univ.filter live).card = 50

/-- The set `E4`: some `T`-iterate of order at most 4 is 7 modulo 8. -/
def E4 : Set ℕ :=
  {n | ∃ i ≤ 4, collatzT^[i] n % 8 = 7}

/-- Every source of a forced-hit copy lies in `E4`. -/
def forcedHitInE4 : Prop :=
  ∀ c : Copy, forcedHit c → ∀ n : ℕ, n % 2 ^ c.width = c.source → n ∈ E4

/-- The labelled rules of the live copies. -/
def liveCopies : Finset (List LSym × List LSym) :=
  (Finset.univ.filter live).image Copy.labelled

/-- A, all B and all live copies, prefix-labelled modulo 16. -/
def retained : Finset (List LSym × List LSym) :=
  labelRules ruleA ∪ labelRules ruleB ∪ liveCopies

/-- The binary digits of `n` below the leading 1. -/
def numeralBits (n : ℕ) : List Sym :=
  if _h : n ≤ 1 then [] else numeralBits (n / 2) ++ [if n % 2 = 0 then Sym.f else Sym.t]
termination_by n
decreasing_by omega

/-- The canonical numeral `L w R` of `n`, labelled from the reset
residue. -/
def labelledCanonical (n : ℕ) : List LSym :=
  labelWord 0 (Sym.L :: numeralBits n ++ [Sym.R])

/-- A guarded value: positive and not 7 modulo 8. -/
def Guarded (n : ℕ) : Prop :=
  0 < n ∧ n % 8 ≠ 7

/-- The retained rules simulate every guarded canonical step with both
endpoints outside E4, beyond the small numeral exceptions 1, 3, 5. -/
def simulation : Prop :=
  ∀ n : ℕ, Guarded n → n ∉ ({1, 3, 5} : Set ℕ) → n ∉ E4 → collatzT n ∉ E4 →
    Relation.TransGen (Step retained) (labelledCanonical n) (labelledCanonical (collatzT n))

/-- Masking a nonnegative value weak on the simulated steps by the
complement of E4 makes it weak on all sufficiently large guarded steps. -/
def mask : Prop :=
  ∀ V : ℕ → ℝ, (∀ n, 0 ≤ V n) →
    (∀ n : ℕ, Guarded n → n ∉ ({1, 3, 5} : Set ℕ) → n ∉ E4 → collatzT n ∉ E4 →
      V (collatzT n) ≤ V n) →
    ∃ N : ℕ, ∀ n ≥ N, Guarded n →
      E4ᶜ.indicator V (collatzT n) ≤ E4ᶜ.indicator V n

/-- One parity step as an affine map: `x/2` or `(3x+1)/2`. -/
def parityStep (b : Bool) (x : ℚ) : ℚ :=
  if b then (3 * x + 1) / 2 else x / 2

/-- The affine map `F_Z` of a parity word, applying the letters left
to right. -/
def affine : List Bool → ℚ → ℚ
  | [], x => x
  | b :: z, x => affine z (parityStep b x)

/-- The translation `gamma_Z` in `F_Z(x) = (3^a x + gamma_Z) / 2^m`. -/
def gamma (z : List Bool) : ℚ :=
  2 ^ z.length * affine z 0

/-- The multiplier `3^a / 2^m` of `F_Z`. -/
def multiplier (z : List Bool) : ℚ :=
  3 ^ z.count true / 2 ^ z.length

/-- The word `U = 10110110`. -/
def blockU : List Bool :=
  [true, false, true, true, false, true, true, false]

/-- The word `W = 10110110110`. -/
def blockW : List Bool :=
  [true, false, true, true, false, true, true, false, true, true, false]

/-- The word `E = 00 w 00`. -/
def blockE (w : List Bool) : List Bool :=
  [false, false] ++ w ++ [false, false]

/-- The block `X = U E W^L`. -/
def blockX (w : List Bool) (L : ℕ) : List Bool :=
  blockU ++ blockE w ++ (List.replicate L blockW).flatten

/-- The block `Y = W E W^L`. -/
def blockY (w : List Bool) (L : ℕ) : List Bool :=
  blockW ++ blockE w ++ (List.replicate L blockW).flatten

/-- For every live window, the blocks `X`, `Y` for all large `L`
expand, concatenate without `111`, visit the window, and have swap
numerator of 2-adic valuation 8. -/
def blockPairs : Prop :=
  ∀ c : Copy, live c → ∃ L₀ : ℕ, 1 ≤ L₀ ∧ ∀ L ≥ L₀,
    1 < multiplier (blockX c.window L) ∧ 1 < multiplier (blockY c.window L) ∧
    (∀ bs : List Bool,
      ¬ [true, true, true] <:+:
        (bs.map fun b => if b then blockX c.window L else blockY c.window L).flatten) ∧
    c.window <:+: blockX c.window L ∧ c.window <:+: blockY c.window L ∧
    padicValRat 2 (gamma (blockX c.window L ++ blockY c.window L) -
      gamma (blockY c.window L ++ blockX c.window L)) = 8

/-- The statement of claim L1204. -/
def statement : Prop :=
  classification ∧ forcedHitInE4 ∧ simulation ∧ mask ∧ blockPairs

end Collatz.L1204
