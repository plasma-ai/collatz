/-
Collatz/ModelsComputation/L5281_ConstantFiberRescheduling/Statement.lean --
the statement of claim L5281 (constant-fiber rescheduling and reserve
exhaustion).

Wiki claim: wiki/theory/models_computation/source_elimination/L5281_constant_fiber_rescheduling.
Statement field: In shifted coordinates E(a)=(a+1)/2 and O(a)=3a/2, write
W(a)=(3^o*a+B)/2^L. If W is actual at U=3^i*w, i>=1, w>0, gcd(w,6)=1, and
a length-L word V has the same B and o+delta odd letters with delta>0, then
for delta<i it gives the canonical co-orbit source R/2^delta, R=2^i*w. For
delta=i and w>1, odd-part normalization gives a payer of rank at most
(w+1)/2<R; w=1 is impossible. For delta>i, reverse V until its first illegal
odd inverse: after consuming i+o odd inverses and any subsequent even
inverses, a remaining prefix of length r and constant B_rem gives the
positive integer cut a=(w+B_rem)/2^r, prime to 3. It pays whenever
B_rem<(2^(i+r)-1)w, with even cost at most that already reversed. The
odd-count supports obey the exact two-branch constant recurrence and need
not be intervals.

Rendering notes:

* A word is a `List Bool` (`false` = the letter E, `true` = the letter O),
  applied left to right in shifted coordinates `a = n + 1`. `step` is the
  partial letter map: `E(a) = (a+1)/2` is defined exactly on odd `a` and
  `O(a) = 3a/2` exactly on even `a` (the parity of the physical value
  `n = a - 1` decides the step of the shortcut map). `run X a` is `none`
  when a letter is illegal. "`W` is actual at `U`" is `run W U = some z`
  for the value `z`, which the statement names (the meeting value
  `W(U)`).
* `o`, `L`, `B` are `oddCount W`, `W.length` and `constB W`. `constB` is the
  card's update rule verbatim: start at `0` and at position `j` (from zero)
  add `2^j` for E and multiply by `3` for O (`constAux`). The identity
  `W(a) = (3^o a + B)/2^L` is stated as the first part, for every word and
  every actual run (as `2^L * W(a) = 3^o * a + B`).
* "Length-`L` word `V` with the same `B` and `o + delta` odd letters" is
  `V.length = W.length`, `constB V = constB W` and
  `oddCount V = oddCount W + δ`, with `0 < δ`.
* The even cost of a word is its number of E letters, `evenCount`; the
  original literal word from `R` is `O^i W`, of even cost
  `D = evenCount W`. "A payer / source of rank `q` for the meeting value
  `z` with even cost at most `d`" is `Source z q d`: `q` is a canonical
  rank (`IsRank`, claim L5272: positive, even, prime to 3, so the odd head
  `q - 1` is canonical) and some word of at most `d` E letters carries `q`
  to `z` in a legal run, i.e. the head `q - 1` is a literal incoming source
  of the endpoint `z - 1` using even budget `d`. A source whose rank is
  below `R` is "smaller" and "pays". The statement does not use the
  inverse-minimum grammar of claims L5273 and L5274; it states the
  literal sources those minima range over.
* delta < i: the co-orbit source is `Q = R / 2^δ` (exact division), a rank
  below `R` that reaches `z` with even cost `D - δ`
  (the word `O^(i-δ) V`).
* delta = i: "w = 1 is impossible" and "w > 1" together are `1 < w`; the
  payer is a rank `q ≤ (w+1)/2` (and `q < R`), with even cost at most
  `D - δ`; its being canonical is part of `Source`.
* delta > i: "reverse `V` until its first illegal odd inverse" is
  rendered as the decomposition `V = V' ++ S` where `S` is the reversed
  part and `V'` the remaining prefix: `S` has exactly `i + o` letters O,
  `V'` ends in O (the next inverse is an odd one, so the even inverses that
  follow the `(i+o)`-th odd inverse are in `S`), the cut `a` runs
  forward through `S` to `z` (so every inverse step of the replay was
  legal, and the replay is deterministic, so `S` is exactly the consumed
  part), and the inverse O at `a` is illegal because `3 ∤ a`. `r` is
  `V'.length`, `B_rem` is `constB V'`, and `a = (w + B_rem)/2^r` is
  `2^r * a = w + B_rem`; `a` is a positive integer prime to 3. "It
  pays whenever `B_rem < (2^(i+r) - 1) w`" is the implication to a source
  of rank below `R` whose even cost is at most `evenCount S`, the E letters
  already reversed.
* The odd-count support `F_L(B)` is `oddSupport L B`, the set of odd
  counts of words of length `L` and constant `B`. "The exact two-branch
  constant recurrence" is `F_0(0) = {0}`, `F_0(B) = ∅` for `B ≠ 0` and
  `F_(L+1)(B) = F_L(B - 2^L) ∪ (1 + F_L(B/3))`, where the first term
  requires `2^L ≤ B` and the second `3 ∣ B` (words ending in E and in O).
  "Need not be intervals" is the existence of `L, B` for which
  `oddSupport L B` is not order-connected.
-/
import Collatz.ModelsComputation.L5272_RestrictedSiblingRoots.Statement
import Mathlib

namespace Collatz.L5281

open Collatz.L5272 (IsRank)

/-- The partial letter map in shifted coordinates: `false` is
`E(a) = (a+1)/2` on odd `a`, `true` is `O(a) = 3a/2` on even `a`. -/
def step : Bool → ℕ → Option ℕ
  | false, a => if a % 2 = 1 then some ((a + 1) / 2) else none
  | true, a => if a % 2 = 0 then some (3 * a / 2) else none

/-- The legal run of a word, first letter first; `none` when a letter is
illegal. -/
def run : List Bool → ℕ → Option ℕ
  | [], a => some a
  | x :: X, a => (step x a).bind (run X)

/-- The odd count `o` of a word. -/
def oddCount (X : List Bool) : ℕ :=
  X.count true

/-- The even cost of a word: its number of E letters. -/
def evenCount (X : List Bool) : ℕ :=
  X.count false

/-- The constant update from position `j` and constant `B`: add `2^j` for E,
multiply by `3` for O. -/
def constAux : List Bool → ℕ → ℕ → ℕ
  | [], _, B => B
  | false :: X, j, B => constAux X (j + 1) (B + 2 ^ j)
  | true :: X, j, B => constAux X (j + 1) (3 * B)

/-- The constant `B` of a word, started at `0` at position `0`. -/
def constB (X : List Bool) : ℕ :=
  constAux X 0 0

/-- `Source z q d`: the canonical rank `q` is a literal source of the
meeting value `z` with at most `d` E letters. -/
def Source (z q d : ℕ) : Prop :=
  IsRank q ∧ ∃ X : List Bool, evenCount X ≤ d ∧ run X q = some z

/-- The odd-count support `F_L(B)`: the odd counts of the words of length
`L` and constant `B`. -/
def oddSupport (L B : ℕ) : Set ℕ :=
  {o | ∃ X : List Bool, X.length = L ∧ constB X = B ∧ oddCount X = o}

def statement : Prop :=
  (∀ (X : List Bool) (a z : ℕ), run X a = some z →
    2 ^ X.length * z = 3 ^ oddCount X * a + constB X) ∧
  (oddSupport 0 0 = {0} ∧ ∀ B, B ≠ 0 → oddSupport 0 B = ∅) ∧
  (∀ L B, oddSupport (L + 1) B =
    {o | 2 ^ L ≤ B ∧ o ∈ oddSupport L (B - 2 ^ L)} ∪
      {o | 3 ∣ B ∧ o ∈ (fun o' => o' + 1) '' oddSupport L (B / 3)}) ∧
  (∃ L B, ¬ (oddSupport L B).OrdConnected) ∧
  ∀ (i w δ : ℕ) (W V : List Bool) (z : ℕ),
    1 ≤ i → 0 < w → Nat.Coprime w 6 → 0 < δ →
    V.length = W.length → constB V = constB W →
    oddCount V = oddCount W + δ → run W (3 ^ i * w) = some z →
    (δ < i → 2 ^ i * w / 2 ^ δ < 2 ^ i * w ∧
      Source z (2 ^ i * w / 2 ^ δ) (evenCount W - δ)) ∧
    (δ = i → 1 < w ∧ ∃ q, q ≤ (w + 1) / 2 ∧ q < 2 ^ i * w ∧
      Source z q (evenCount W - δ)) ∧
    (i < δ → ∃ (V' S : List Bool) (a : ℕ), V = V' ++ S ∧
      oddCount S = i + oddCount W ∧ V'.getLast? = some true ∧
      run S a = some z ∧ 2 ^ V'.length * a = w + constB V' ∧
      0 < a ∧ ¬ 3 ∣ a ∧
      (constB V' < (2 ^ (i + V'.length) - 1) * w →
        ∃ q, q < 2 ^ i * w ∧ Source z q (evenCount S)))

end Collatz.L5281
