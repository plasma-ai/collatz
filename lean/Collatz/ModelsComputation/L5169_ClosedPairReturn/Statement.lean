/-
Collatz/ModelsComputation/L5169_ClosedPairReturn/Statement.lean -- the
statement of claim L5169 (an exactly guarded closed pair return).

Wiki claim: wiki/theory/models_computation/sparse_transport/L5169_closed_pair_return.
Statement field: For the 3x+1 shortcut map, let k>=7, r=k-6, and start
at positive integers X=3Y+2. The words WX=EOEEE E O^r E EEOEOEO EOO and
WY=EEEOO O^(r+1) E OEEOEEE OEE, with spaces meaning concatenation, are
legal exactly when k=v2(Y+8) and 3^(k-6)*(Y+8)/2^k=1025 mod2048.
Equivalently Fk(Y)=[3^k(Y+8)+295*2^k]/2^(k+11) is an integer. Both words
have length k+11 and k odd letters; their output is Xprime=3Yprime+2,
Yprime=Fk(Y), with Yprime=5 mod9. If 3 does not divide Y+8, then
v3(2^11*(Yprime+8)-16679)=k. For k>=19, Fk(Y)>Y.

Rendering notes:

* The shortcut map is read letter by letter: `E` is the step x -> x/2
  on an even x, `O` the step x -> (3x+1)/2 on an odd x; a letter is
  illegal on the wrong parity. `run w x` is the output of the word `w`
  from `x` (`none` when some letter is illegal), and a word is "legal"
  from `x` when `run w x` is `some _`. Integers are `ℕ`; "positive
  integers X=3Y+2" is `0 < Y` with `X = 3 * Y + 2`.
* "Spaces meaning concatenation": `wordX k` and `wordY k` are the
  literal `++` of the displayed blocks, with `r = k - 6` (`k ≥ 7`, so
  the ℕ subtraction is exact) and `O^r`, `O^(r+1)` as `List.replicate`.
* "Are legal exactly when": each word is legal from its own start
  (`wordX k` from `X = 3 * Y + 2`, `wordY k` from `Y`) iff the guard
  holds, stated as two equivalences; this implies the reading "both
  words legal iff the guard".
* The guard is `guard k Y`: `v2(Y+8) = k` (`padicValNat 2`) and
  `3^(k-6) * w ≡ 1025 mod 2048` for `w = (Y+8)/2^k` (ℕ division, exact
  once `v2(Y+8) = k`).
* "Equivalently Fk(Y) is an integer" is `2^(k+11) ∣ 3^k (Y+8) + 295 2^k`,
  equivalent to the guard; `Fk k Y` is the ℕ quotient, the integer value
  whenever that divisibility holds.
* "Output Xprime = 3Yprime+2, Yprime = Fk(Y)": under the guard the two
  runs return `X'`, `Y'` with `X' = 3 * Y' + 2`, `Y' = Fk k Y`, and
  `Y' ≡ 5 mod 9`. "Length k+11 and k odd letters" are stated for all
  `k` (they do not depend on the guard) with `List.count Letter.O`.
* `v3(2^11 (Y'+8) - 16679)` is `padicValInt 3` of the integer
  `2^11 (Y'+8) - 16679` (positive under the guard, so `padicValInt` is
  its genuine 3-adic valuation); the hypothesis "3 does not divide
  Y+8" is `¬ 3 ∣ Y + 8`, and the clause is asserted under the guard
  (the only case in which `Y'` exists).
* "For k >= 19, Fk(Y) > Y" is asserted under the guard (the only case
  in which `Fk(Y)` is an integer, hence a genuine value).
-/
import Mathlib

namespace Collatz.L5169

/-- The two letters of the shortcut map: `E` (halve an even number)
and `O` (apply `(3x+1)/2` to an odd number). -/
inductive Letter
  | E
  | O
  deriving DecidableEq

/-- One letter on `x`: legal only on the matching parity. -/
def letter : Letter → ℕ → Option ℕ
  | Letter.E, x => if x % 2 = 0 then some (x / 2) else none
  | Letter.O, x => if x % 2 = 1 then some ((3 * x + 1) / 2) else none

/-- The output of a word from `x`, `none` when a letter is illegal. -/
def run : List Letter → ℕ → Option ℕ
  | [], x => some x
  | a :: w, x => (letter a x).bind (run w)

/-- A word is legal from `x` when every letter is legal in turn. -/
def legal (w : List Letter) (x : ℕ) : Prop :=
  (run w x).isSome

open Letter in
/-- `WX = EOEEE E O^r E EEOEOEO EOO` with `r = k - 6`. -/
def wordX (k : ℕ) : List Letter :=
  [E, O, E, E, E] ++ [E] ++ List.replicate (k - 6) O ++ [E] ++
    [E, E, O, E, O, E, O] ++ [E, O, O]

open Letter in
/-- `WY = EEEOO O^(r+1) E OEEOEEE OEE` with `r = k - 6`. -/
def wordY (k : ℕ) : List Letter :=
  [E, E, E, O, O] ++ List.replicate (k - 6 + 1) O ++ [E] ++
    [O, E, E, O, E, E, E] ++ [O, E, E]

/-- The guard: `k = v2(Y+8)` and `3^(k-6) (Y+8)/2^k = 1025 mod 2048`. -/
def guard (k Y : ℕ) : Prop :=
  padicValNat 2 (Y + 8) = k ∧ 3 ^ (k - 6) * ((Y + 8) / 2 ^ k) % 2048 = 1025

/-- `Fk(Y) = [3^k (Y+8) + 295 * 2^k] / 2^(k+11)`. -/
def Fk (k Y : ℕ) : ℕ :=
  (3 ^ k * (Y + 8) + 295 * 2 ^ k) / 2 ^ (k + 11)

/-- "Legal exactly when" the guard: `WX` from `X = 3Y+2` and `WY` from
`Y` are each legal iff the guard holds. -/
def legalIffGuard : Prop :=
  ∀ k : ℕ, 7 ≤ k → ∀ Y : ℕ, 0 < Y →
    (legal (wordX k) (3 * Y + 2) ↔ guard k Y) ∧ (legal (wordY k) Y ↔ guard k Y)

/-- "Equivalently Fk(Y) is an integer". -/
def guardIffIntegral : Prop :=
  ∀ k : ℕ, 7 ≤ k → ∀ Y : ℕ, 0 < Y →
    (guard k Y ↔ 2 ^ (k + 11) ∣ 3 ^ k * (Y + 8) + 295 * 2 ^ k)

/-- "Both words have length k+11 and k odd letters". -/
def lengthsAndOdds : Prop :=
  ∀ k : ℕ, 7 ≤ k →
    (wordX k).length = k + 11 ∧ (wordY k).length = k + 11 ∧
      (wordX k).count Letter.O = k ∧ (wordY k).count Letter.O = k

/-- "Their output is Xprime=3Yprime+2, Yprime=Fk(Y), with Yprime=5 mod9",
under the guard. -/
def pairOutput : Prop :=
  ∀ k : ℕ, 7 ≤ k → ∀ Y : ℕ, 0 < Y → guard k Y →
    ∃ X' Y' : ℕ, run (wordX k) (3 * Y + 2) = some X' ∧ run (wordY k) Y = some Y' ∧
      X' = 3 * Y' + 2 ∧ Y' = Fk k Y ∧ Y' % 9 = 5

/-- "If 3 does not divide Y+8, then v3(2^11*(Yprime+8)-16679)=k". -/
def ternaryValuation : Prop :=
  ∀ k : ℕ, 7 ≤ k → ∀ Y : ℕ, 0 < Y → guard k Y → ¬ 3 ∣ Y + 8 →
    padicValInt 3 (2 ^ 11 * ((Fk k Y : ℤ) + 8) - 16679) = k

/-- "For k>=19, Fk(Y)>Y". -/
def growth : Prop :=
  ∀ k : ℕ, 19 ≤ k → ∀ Y : ℕ, 0 < Y → guard k Y → Y < Fk k Y

/-- The full claim. -/
def statement : Prop :=
  legalIffGuard ∧ guardIffIntegral ∧ lengthsAndOdds ∧ pairOutput ∧
    ternaryValuation ∧ growth

end Collatz.L5169
