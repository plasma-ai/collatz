/-
Collatz/G2Divergence/L562_SaturatedStretchSurvival/Statement.lean -- the
statement of claim L562 (saturated-stretch survival).

Wiki claim: wiki/theory/g2_divergence/L562_saturated_stretch_survival.
Statement field: Let S be the plus odd Syracuse map on positive odd integers,
    S(x) = (3x+1)/2^v,  v = v_2(3x+1).
Call a positive odd integer 00-free when its canonical binary word has no
two adjacent zero digits.  Call it positionally saturated when its canonical
word has the form
    x = 1^a (01)^m,  a >= 1, m >= 0.
Thus 1 = 1^1(01)^0 is the boundary saturated word.  If x >= 3 is 00-free,
write its word, from most to least significant digit, uniquely as
    x = 1^(a_0) 0 1^(a_1) 0 ... 0 1^(a_m),
    a_i >= 1, m >= 0.
Then:
(a) SURVIVAL DICHOTOMY.  S(x) is 00-free if and only if
    a_1 = ... = a_m = 1, equivalently if and only if x is positionally
    saturated, x = 1^a(01)^m with a = a_0.
(b) THE a >= 2 BRANCH.  If x = 1^a(01)^m and a >= 2, then
    3x+1 = 2^(2m+1) (3*2^(a-1) - 1),
    v_2(3x+1) = 2m+1, and
    S(x) = 3*2^(a-1) - 1,
    whose binary word is 10 1^(a-1).  The normalized image S(x), unlike
    the displayed valuation, is independent of m.
(c) THE a = 1 SIGN-SITE BRANCH.  If x = 1(01)^m >= 3 (so m >= 1), then
    x = (2^(2m+2)-1)/3 and 3x+1 = 2^(2m+2) exactly.  Consequently
    v_2(3x+1) = 2m+2 and S(x) = 1.  The unrestricted formula
    "v_2(3x+1) = 2m+1" is FALSE on this branch and would contradict
    S(x) = 1 by giving the even quotient 2.  Its smallest witnesses are
    x = 5,21,85,341, with valuations 4,6,8,10 rather than 3,5,7,9.
(d) NON-BOUNDARY RE-ENTRY ONLY AT a = 2.  If x >= 3 is positionally
    saturated, then S(x) is positionally saturated and S(x) > 1 if and
    only if a = 2; in that case S(x) = 5 = 1(01)^1, independently of m.
    For a = 1 the image is the boundary fixed point 1, not a re-entry above
    1.
(e) CONSECUTIVE STRETCH BOUND.  For every r >= 0 and every stretch of
    successive odd Syracuse points x_0,...,x_r with x_(i+1)=S(x_i) and
    x_i > 1 for every i, no three consecutive points are positionally
    saturated.  Equivalently, the stretch has at most two CONSECUTIVE
    positionally saturated points.  The bound is tight:
    13 -> 5 -> 1 and 53 -> 5 -> 1 each have two consecutive saturated
    points above 1.  "All points exceed 1" cannot be weakened to "only the
    initial point exceeds 1": 5,1,1,1 consists of saturated word shapes and
    can be extended indefinitely because S(1)=1.
FENCES.  "Consecutive" is load-bearing: the stretch
    7 -> 11 -> 17 -> 13 -> 5
has every point greater than 1 and three positionally saturated points
7,13,5, while the stretch from x_0=1819 through 5 has five, namely
2047,127,29,13,5; both have maximum consecutive run two.  No clause bounds
a total number of saturated returns, orbit length, or descent, and no clause
bears on Collatz divergence.
[map: plus odd Syracuse map S; canonical binary words; v_2(3x+1);
non-boundary means >1]

Rendering notes:

* `S` is the corpus `syracuse` (the odd part of `3x+1`, i.e.
  `(3x+1)/2^v`), and `v_2` is `padicValNat 2`; the clauses only apply `S`
  to odd inputs. The canonical binary word of `x`, most significant digit
  first, is `word x`, the reversed `Nat.digits 2 x`. A word shape such as
  `1^a(01)^m` is a statement about `word x`: `satWord a m` is
  `1^a (01)^m`, and `blockWord a₀ lower` is
  `1^(a_0) 0 1^(a_1) ... 0 1^(a_m)` with `lower = [a_1, ..., a_m]` (so
  `m = lower.length`).
* "00-free" is `ZeroFree x`: `[0, 0]` is not an infix of `word x`; the
  clauses add the odd hypothesis wherever the prose speaks of positive odd
  integers. "Positionally saturated" is `Saturated x`: `word x` is
  `satWord a m` for some `a ≥ 1`, `m ≥ 0`.
* The unique block decomposition of a 00-free odd `x ≥ 3` is its own part,
  `blockDecomposition`: there is exactly one pair `(a_0, lower)` with every
  entry at least `1` and `word x = blockWord a_0 lower`. Clause (a) then
  quantifies over every such decomposition. "Equivalently ... if and only
  if x is positionally saturated, x = 1^a(01)^m with a = a_0" is two
  equivalences: `ZeroFree (S x) ↔ Saturated x`, and `Saturated x` holds
  exactly when `word x = satWord a_0 m`, `m = lower.length`.
* Clause (b) states, for `x` with `word x = satWord a m`, `a ≥ 2`: the
  closed form, the valuation, the image `3*2^(a-1) - 1` (natural-number
  subtraction, the value being positive), the word `10 1^(a-1)` of the
  image (`[1, 0] ++ replicate (a-1) 1`), and the independence of `m`: every
  `x'` of the form `1^a(01)^(m')` has the same image.
* Clause (c): `x = (2^(2m+2)-1)/3` is natural-number division, pinned by
  the exact identity `3x+1 = 2^(2m+2)` stated beside it; "the unrestricted
  formula is FALSE" is the pair `v_2(3x+1) ≠ 2m+1` and
  `(3x+1)/2^(2m+1) = 2` (the even quotient). The witnesses
  `x = 5,21,85,341` are `SignSiteWitness x m v` for `(m, v) = (1, 4),
  (2, 6), (3, 8), (4, 10)`, and "smallest" is: every `x` with
  `3 ≤ x ≤ 341` of the form `1(01)^m` is one of the four.
* Clause (d) is read as the card's adjudicated parse: the conjunction
  "S(x) is positionally saturated and S(x) > 1" holds if and only if
  `a = 2` (the sentence "then S(x) is positionally saturated" cannot be
  detached, since `S(7) = 11 = 1011_2`); `S(x) = 5 = 1(01)^1` when `a = 2`
  (`word 5 = satWord 1 1`); `S(x) = 1` when `a = 1`. The hypotheses are
  `x ≥ 3` and `word x = satWord a m` with `a ≥ 1`.
* Clause (e): the stretch is `x : ℕ → ℕ` read on the indices `0..r`, with
  `x 0` odd, `x (i+1) = S (x i)` for `i < r`, and `1 < x i` for
  `i ≤ r`; "no three consecutive points are saturated" is the negation of
  `Saturated` on `x i, x (i+1), x (i+2)` for every `i` with `i + 2 ≤ r`
  (the "at most two consecutive" paraphrase is the same assertion).
  Tightness is `tightness` (`13 → 5 → 1` and `53 → 5 → 1`, saturated and
  above `1` at `13`, `53`, `5`); the "only the initial point exceeds 1"
  fence is `boundaryFence`: for every `r` there is a stretch from an odd
  `x 0 > 1` whose first `r + 1` points are all saturated (`5, 1, 1, ...`).
* FENCES: the `7`-stretch is `stretchFence7` (images, valuations
  `1, 1, 2, 3`, saturation pattern `7, 13, 5` saturated, `11, 17` not,
  `17` not 00-free, and `11 = 1^1 0 1^2`); the `1819`-stretch is
  `stretchFence1819`: the orbit `S^[i] 1819`, `i = 0..N`, reaches `5` at
  `N`, stays above `1`, has exactly the saturated points `2047, 127, 29,
  13, 5` (five points, as a set of indices and as a set of values). The
  card's remarks that no clause bounds a total count, orbit length or
  descent, or bears on Collatz divergence, are negative remarks and are
  not statements.
-/
import Mathlib
import Collatz.Core

namespace Collatz.L562

/-- The canonical binary word of `x`, from most to least significant
digit (`[]` at `x = 0`). -/
def word (x : ℕ) : List ℕ := (Nat.digits 2 x).reverse

/-- `x` is 00-free: its canonical binary word has no two adjacent zero
digits. -/
def ZeroFree (x : ℕ) : Prop := ¬ [0, 0] <:+: word x

/-- The word `1^a (01)^m`. -/
def satWord (a m : ℕ) : List ℕ :=
  List.replicate a 1 ++ (List.replicate m [0, 1]).flatten

/-- `x` is positionally saturated: its canonical word has the form
`1^a (01)^m`, `a ≥ 1`, `m ≥ 0`. -/
def Saturated (x : ℕ) : Prop :=
  ∃ a m : ℕ, 1 ≤ a ∧ word x = satWord a m

/-- The word `1^(a_0) 0 1^(a_1) 0 ... 0 1^(a_m)`, from the leading block
length `a₀` and the lower block lengths `lower = [a_1, ..., a_m]`. -/
def blockWord (a₀ : ℕ) (lower : List ℕ) : List ℕ :=
  List.replicate a₀ 1 ++ (lower.map fun k => 0 :: List.replicate k 1).flatten

/-- "If x >= 3 is 00-free, write its word ... uniquely as
x = 1^(a_0) 0 1^(a_1) 0 ... 0 1^(a_m), a_i >= 1, m >= 0": the pair
`(a_0, [a_1, ..., a_m])` exists and is unique. -/
def blockDecomposition : Prop :=
  ∀ x : ℕ, Odd x → 3 ≤ x → ZeroFree x →
    ∃! p : ℕ × List ℕ,
      1 ≤ p.1 ∧ (∀ k ∈ p.2, 1 ≤ k) ∧ word x = blockWord p.1 p.2

/-- (a) SURVIVAL DICHOTOMY: "S(x) is 00-free if and only if
a_1 = ... = a_m = 1, equivalently if and only if x is positionally
saturated, x = 1^a(01)^m with a = a_0." -/
def survivalDichotomy : Prop :=
  ∀ x : ℕ, Odd x → 3 ≤ x → ZeroFree x →
    ∀ a₀ : ℕ, 1 ≤ a₀ → ∀ lower : List ℕ, (∀ k ∈ lower, 1 ≤ k) →
      word x = blockWord a₀ lower →
      (ZeroFree (syracuse x) ↔ ∀ k ∈ lower, k = 1) ∧
      (ZeroFree (syracuse x) ↔ Saturated x) ∧
      (Saturated x ↔ word x = satWord a₀ lower.length)

/-- (b) THE a >= 2 BRANCH: "If x = 1^a(01)^m and a >= 2, then
3x+1 = 2^(2m+1) (3*2^(a-1) - 1), v_2(3x+1) = 2m+1, and
S(x) = 3*2^(a-1) - 1, whose binary word is 10 1^(a-1). The normalized image
S(x), unlike the displayed valuation, is independent of m." -/
def aGeTwoBranch : Prop :=
  ∀ x a m : ℕ, 2 ≤ a → word x = satWord a m →
    3 * x + 1 = 2 ^ (2 * m + 1) * (3 * 2 ^ (a - 1) - 1) ∧
    padicValNat 2 (3 * x + 1) = 2 * m + 1 ∧
    syracuse x = 3 * 2 ^ (a - 1) - 1 ∧
    word (syracuse x) = [1, 0] ++ List.replicate (a - 1) 1 ∧
    (∀ x' m' : ℕ, word x' = satWord a m' → syracuse x' = syracuse x)

/-- `x` has the word `1(01)^m`, and `v_2(3x+1)` is `v`, which is not the
unrestricted value `2m+1`. -/
def SignSiteWitness (x m v : ℕ) : Prop :=
  word x = satWord 1 m ∧ padicValNat 2 (3 * x + 1) = v ∧ v ≠ 2 * m + 1

/-- (c) THE a = 1 SIGN-SITE BRANCH: "If x = 1(01)^m >= 3 (so m >= 1), then
x = (2^(2m+2)-1)/3 and 3x+1 = 2^(2m+2) exactly. Consequently
v_2(3x+1) = 2m+2 and S(x) = 1. The unrestricted formula
v_2(3x+1) = 2m+1 is FALSE on this branch and would contradict S(x) = 1 by
giving the even quotient 2. Its smallest witnesses are x = 5,21,85,341,
with valuations 4,6,8,10 rather than 3,5,7,9." -/
def aEqOneBranch : Prop :=
  (∀ x m : ℕ, word x = satWord 1 m → 3 ≤ x →
    1 ≤ m ∧
    x = (2 ^ (2 * m + 2) - 1) / 3 ∧
    3 * x + 1 = 2 ^ (2 * m + 2) ∧
    padicValNat 2 (3 * x + 1) = 2 * m + 2 ∧
    syracuse x = 1 ∧
    padicValNat 2 (3 * x + 1) ≠ 2 * m + 1 ∧
    (3 * x + 1) / 2 ^ (2 * m + 1) = 2) ∧
  (SignSiteWitness 5 1 4 ∧ SignSiteWitness 21 2 6 ∧
    SignSiteWitness 85 3 8 ∧ SignSiteWitness 341 4 10) ∧
  (∀ x : ℕ, 3 ≤ x → x ≤ 341 → (∃ m : ℕ, word x = satWord 1 m) →
    x = 5 ∨ x = 21 ∨ x = 85 ∨ x = 341)

/-- (d) NON-BOUNDARY RE-ENTRY ONLY AT a = 2: "If x >= 3 is positionally
saturated, then S(x) is positionally saturated and S(x) > 1 if and only if
a = 2; in that case S(x) = 5 = 1(01)^1, independently of m. For a = 1 the
image is the boundary fixed point 1, not a re-entry above 1." -/
def reentry : Prop :=
  ∀ x a m : ℕ, 3 ≤ x → 1 ≤ a → word x = satWord a m →
    ((Saturated (syracuse x) ∧ 1 < syracuse x) ↔ a = 2) ∧
    (a = 2 → syracuse x = 5 ∧ word 5 = satWord 1 1) ∧
    (a = 1 → syracuse x = 1)

/-- (e) CONSECUTIVE STRETCH BOUND: "For every r >= 0 and every stretch of
successive odd Syracuse points x_0,...,x_r with x_(i+1)=S(x_i) and
x_i > 1 for every i, no three consecutive points are positionally
saturated." -/
def consecutiveBound : Prop :=
  ∀ r : ℕ, ∀ x : ℕ → ℕ, Odd (x 0) →
    (∀ i, i < r → x (i + 1) = syracuse (x i)) →
    (∀ i, i ≤ r → 1 < x i) →
    ∀ i, i + 2 ≤ r →
      ¬ (Saturated (x i) ∧ Saturated (x (i + 1)) ∧ Saturated (x (i + 2)))

/-- "The bound is tight: 13 -> 5 -> 1 and 53 -> 5 -> 1 each have two
consecutive saturated points above 1." -/
def tightness : Prop :=
  syracuse 13 = 5 ∧ syracuse 5 = 1 ∧ syracuse 53 = 5 ∧
  Saturated 13 ∧ Saturated 53 ∧ Saturated 5 ∧ 1 < 13 ∧ 1 < 53 ∧ 1 < 5

/-- "'All points exceed 1' cannot be weakened to 'only the initial point
exceeds 1': 5,1,1,1 consists of saturated word shapes and can be extended
indefinitely because S(1)=1." -/
def boundaryFence : Prop :=
  Saturated 5 ∧ Saturated 1 ∧ syracuse 5 = 1 ∧ syracuse 1 = 1 ∧
  ∀ r : ℕ, ∃ x : ℕ → ℕ, Odd (x 0) ∧ 1 < x 0 ∧
    (∀ i, i < r → x (i + 1) = syracuse (x i)) ∧
    ∀ i, i ≤ r → Saturated (x i)

/-- FENCES, the `7`-stretch: "7 -> 11 -> 17 -> 13 -> 5 has every point
greater than 1 and three positionally saturated points 7,13,5", the
points `11` and `17` being not saturated (`11 = 1011_2` has a lower
block of length two, `17 = 10001_2` is not 00-free), with maximum
consecutive run two. -/
def stretchFence7 : Prop :=
  syracuse 7 = 11 ∧ syracuse 11 = 17 ∧ syracuse 17 = 13 ∧ syracuse 13 = 5 ∧
  padicValNat 2 (3 * 7 + 1) = 1 ∧ padicValNat 2 (3 * 11 + 1) = 1 ∧
  padicValNat 2 (3 * 17 + 1) = 2 ∧ padicValNat 2 (3 * 13 + 1) = 3 ∧
  Saturated 7 ∧ Saturated 13 ∧ Saturated 5 ∧
  ¬ Saturated 11 ∧ ¬ Saturated 17 ∧ word 11 = blockWord 1 [2] ∧ ¬ ZeroFree 17

/-- FENCES, the `1819`-stretch: "the stretch from x_0=1819 through 5 has
five [positionally saturated points], namely 2047,127,29,13,5". The
stretch is `S^[i] 1819`, `0 ≤ i ≤ N`, ending at `5` with every point above
`1`; its saturated points are five, with exactly these values. -/
def stretchFence1819 : Prop :=
  ∃ N : ℕ, syracuse^[N] 1819 = 5 ∧ (∀ i, i ≤ N → 1 < syracuse^[i] 1819) ∧
    {i : ℕ | i ≤ N ∧ Saturated (syracuse^[i] 1819)}.ncard = 5 ∧
    (fun i => syracuse^[i] 1819) '' {i : ℕ | i ≤ N ∧ Saturated (syracuse^[i] 1819)} =
      {2047, 127, 29, 13, 5}

/-- The full claim: the unique block decomposition, clauses (a)-(e) with
the tightness and boundary witnesses, and the two displayed fences. -/
def statement : Prop :=
  blockDecomposition ∧ survivalDichotomy ∧ aGeTwoBranch ∧ aEqOneBranch ∧
  reentry ∧ consecutiveBound ∧ tightness ∧ boundaryFence ∧
  stretchFence7 ∧ stretchFence1819

end Collatz.L562
