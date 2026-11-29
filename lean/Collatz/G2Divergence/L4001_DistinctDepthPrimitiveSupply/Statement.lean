/-
Collatz/G2Divergence/L4001_DistinctDepthPrimitiveSupply/Statement.lean --
the statement of claim L4001 (primitive supply for four distinct linear
depths).

Wiki claim: wiki/theory/g2_divergence/L4001_distinct_depth_primitive_supply.
Statement field: Let D_j=j+8. At each stage arbitrarily permute D_j,D_j+1,D_j+2,D_j+3,
encode each depth d by 1^d0, append (110)^(D_j+1), then e_j zeros,
where e_j=floor((6D_j+9)log2(3))-(7D_j+13)-2.
Every resulting formal tape is DIV* and H2 and has an irrational two-adic
seed. Its complete-prefix primitive all-odd forms at the stage starts
are nonzero and have precision minus log2 height tending to infinity,
with lower bound (log2(3)-26/17)j+8-log2(7)-400/17.

Rendering notes:

* Stages are indexed by `j : ℕ`, `D_j` is `D j`, and `e_j` is `e j`, the
  floor read in ℝ with `Real.logb 2 3` as `log2(3)`, taken in ℤ and then
  converted with `Int.toNat` (the proof shows the integer is positive, so
  the truncation never acts). Bits are `List Bool` (`true` is the odd
  bit 1).
* "Arbitrarily permute D_j,D_j+1,D_j+2,D_j+3 at each stage" is a family
  `ℓ : ℕ → List ℕ` of depth orders with `(ℓ j).Perm [D j, D j + 1, D j + 2,
  D j + 3]` for every `j`, the order free at every stage. The encoding `1^d 0`
  of a depth is `block d`, the word `(110)^r` is `plateau r`, and the
  stage word is `stageWord j (ℓ j)`: the encoded depths in order, then
  `plateau (D j + 1)`, then `e j` zeros.
* The formal tape `tape ℓ` is the infinite concatenation of the stage
  words: its letter `n` is read in `prefixWord ℓ (n + 1)`, the
  concatenation of the first `n + 1` stage words (each stage word has
  positive length, so that prefix has length at least `n + 1`). Its
  complete prefix at the start of stage `j` is `prefixWord ℓ j`.
* DIV* is `P_t = 3^(O_t) / 2^t` tending to infinity along every shortcut
  time `t`, where `O_t` is the odd count of the prefix `prefixTape s t`
  of length `t`.
* `d_t` (the number of consecutive ones from time `t`) is `onesFrom s t`,
  the least `n` with `s (t + n) = false`. A pd time `k` is `IsPd s k`:
  `3 d_t - 2 (t - k) <= 3 d_k` for every `t >= k`, read in ℤ. H2 is the
  existence of a uniform bound `C` such that for every `N` there is a pd
  time `k >= N` with `d_k <= C`.
* "Two-adic seed" is L1019's `IsSeed s nu` in `ℤ_2`. The statement asserts
  that a seed exists and that every seed `nu` has the rest: it is
  irrational (not the image of any rational in `ℚ_2`) and carries the
  forms below.
* The deposit of a prefix word `w` in the shifted coordinate `z = x + 1`
  (`2^t z_t = 3^O z_0 + E_t`) is `zdeposit w`, the ordinary deposit of
  L1019 shifted by `2^|w| - 3^O` (translating `x` to `z`). The complete-prefix
  all-odd form of `w` is the raw pair `(3^O, E)`; its primitive form
  `(formA w, formB w)` divides by the integer gcd `zgcd w`, and its height is
  `formHeight w = |A| + |B|`. The form's value at a seed `nu` is
  `formValue w nu = A (nu + 1) + B` (the seed `z_0 = nu + 1` in the
  shifted coordinate; translating `x` to `z` preserves the evaluation).
* "Precision" is the 2-adic valuation `PadicInt.valuation` of the value
  (the exact precision, since the value is asserted nonzero), cast to ℝ,
  and "precision minus log2 height" is that minus `Real.logb 2` of the
  height. "Tending to infinity" is `Filter.Tendsto … atTop atTop` in the
  stage index `j`, and the lower bound is asserted for every `j`.
* The forms are those of the complete prefixes `prefixWord ℓ j` at the
  stage starts, for every stage `j`.
-/
import Mathlib
import Collatz.G2Divergence.L1019_OriginalSeedPeriodicCertificates.Statement

namespace Collatz.L4001

open Filter

/-- `D_j = j + 8`. -/
def D (j : ℕ) : ℕ :=
  j + 8

/-- `e_j = floor((6 D_j + 9) log2(3)) - (7 D_j + 13) - 2`, as a natural number. -/
noncomputable def e (j : ℕ) : ℕ :=
  (⌊(6 * (D j : ℝ) + 9) * Real.logb 2 3⌋ - (7 * (D j : ℤ) + 13) - 2).toNat

/-- The encoding `1^d 0` of a depth `d`. -/
def block (d : ℕ) : List Bool :=
  List.replicate d true ++ [false]

/-- The word `(110)^r`. -/
def plateau (r : ℕ) : List Bool :=
  (List.replicate r [true, true, false]).flatten

/-- The stage word of stage `j` for the depth order `l`: the encoded depths
in order, then `(110)^(D_j + 1)`, then `e_j` zeros. -/
noncomputable def stageWord (j : ℕ) (l : List ℕ) : List Bool :=
  (l.map block).flatten ++ plateau (D j + 1) ++ List.replicate (e j) false

/-- The concatenation of the first `j` stage words: the complete prefix at the
start of stage `j`. -/
noncomputable def prefixWord (ℓ : ℕ → List ℕ) (j : ℕ) : List Bool :=
  ((List.range j).map fun i => stageWord i (ℓ i)).flatten

/-- The formal tape of the depth orders `ℓ`: letter `n` of the infinite
concatenation of the stage words. -/
noncomputable def tape (ℓ : ℕ → List ℕ) (n : ℕ) : Bool :=
  (prefixWord ℓ (n + 1)).getD n false

/-- The prefix of length `t` of a tape. -/
def prefixTape (s : ℕ → Bool) (t : ℕ) : List Bool :=
  (List.range t).map s

/-- `d_t`: the number of consecutive ones of the tape from time `t`. -/
noncomputable def onesFrom (s : ℕ → Bool) (t : ℕ) : ℕ :=
  sInf {n | s (t + n) = false}

/-- `k` is a pd time: `3 d_t - 2 (t - k) <= 3 d_k` for every `t >= k`. -/
def IsPd (s : ℕ → Bool) (k : ℕ) : Prop :=
  ∀ t : ℕ, k ≤ t → 3 * (onesFrom s t : ℤ) - 2 * ((t : ℤ) - k) ≤ 3 * (onesFrom s k : ℤ)

/-- The deposit of a prefix word in the shifted coordinate `z = x + 1`:
`2^t z_t = 3^O z_0 + E`. -/
def zdeposit (w : List Bool) : ℤ :=
  Collatz.L1019.deposit w + 2 ^ w.length - 3 ^ Collatz.L1019.oddCount w

/-- The gcd of the raw all-odd form `(3^O, E)` of a prefix word. -/
def zgcd (w : List Bool) : ℤ :=
  (Int.gcd (3 ^ Collatz.L1019.oddCount w) (zdeposit w) : ℤ)

/-- The primitive form's coefficient `A = 3^O / g`. -/
def formA (w : List Bool) : ℤ :=
  3 ^ Collatz.L1019.oddCount w / zgcd w

/-- The primitive form's coefficient `B = E / g`. -/
def formB (w : List Bool) : ℤ :=
  zdeposit w / zgcd w

/-- The height `|A| + |B|` of the primitive form. -/
def formHeight (w : List Bool) : ℕ :=
  (formA w).natAbs + (formB w).natAbs

/-- The value `A (nu + 1) + B` of the primitive form at the seed `nu`. -/
noncomputable def formValue (w : List Bool) (nu : PadicInt 2) : PadicInt 2 :=
  (formA w : PadicInt 2) * (nu + 1) + (formB w : PadicInt 2)

/-- The full claim, for every choice of the depth orders. -/
def statement : Prop :=
  ∀ ℓ : ℕ → List ℕ, (∀ j, (ℓ j).Perm [D j, D j + 1, D j + 2, D j + 3]) →
    -- DIV*: `P_t = 3^(O_t) / 2^t` tends to infinity
    Tendsto (fun t => (3 : ℝ) ^ Collatz.L1019.oddCount (prefixTape (tape ℓ) t) / 2 ^ t)
      atTop atTop ∧
    -- H2: cofinally many pd times of uniformly bounded depth
    (∃ C : ℕ, ∀ N : ℕ, ∃ k : ℕ, N ≤ k ∧ IsPd (tape ℓ) k ∧ onesFrom (tape ℓ) k ≤ C) ∧
    -- a two-adic seed exists
    (∃ nu : PadicInt 2, Collatz.L1019.IsSeed (tape ℓ) nu) ∧
    -- every seed is irrational and carries the primitive forms
    ∀ nu : PadicInt 2, Collatz.L1019.IsSeed (tape ℓ) nu →
      (∀ r : ℚ, (nu : ℚ_[2]) ≠ (r : ℚ_[2])) ∧
      (∀ j : ℕ, formValue (prefixWord ℓ j) nu ≠ 0 ∧
        (Real.logb 2 3 - 26 / 17) * j + 8 - Real.logb 2 7 - 400 / 17 ≤
          (PadicInt.valuation (formValue (prefixWord ℓ j) nu) : ℝ) -
            Real.logb 2 (formHeight (prefixWord ℓ j))) ∧
      Tendsto (fun j : ℕ => (PadicInt.valuation (formValue (prefixWord ℓ j) nu) : ℝ) -
        Real.logb 2 (formHeight (prefixWord ℓ j))) atTop atTop

end Collatz.L4001
