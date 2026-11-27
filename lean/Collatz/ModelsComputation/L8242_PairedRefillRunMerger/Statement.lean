/-
Collatz/ModelsComputation/L8242_PairedRefillRunMerger/Statement.lean -- the
statement of claim L8242 (an original-priced merger through arbitrary
compound refill runs).

Wiki claim: wiki/theory/models_computation/relational_induction/L8242_paired_refill_run_merger.
Statement field: For the shortcut 3x+1 map let V=OOOOEOOOEEE, B=EO V^5, rho=2187/2048 and let
P,Q,R_0,...,R_6 be the literal words specified in Conventions. For every
r>=37, t>=0 and positive odd integer w with 2^(11r+3)w=47 mod27 such that
OOE V^r B^(7t) P is native at n=(2^(11r+3)w-47)/3, the integer h=(8n+27)/9
satisfies 0<h<n and its native word OOEO V^r (R_0...R_6)^t Q reaches the
same point x. Every nonempty source prefix exceeds n and
x/n>(3^54/2^89)rho^r(3^36/2^57)^(7t). Such w exist for every r,t. The paired
run uses exact affine carries and a finite integer valuation counter for
each maximal B run; it supplies no global exit trace.

Rendering notes:

* A word is a `List Letter` over the letters `E`, `O`; `word s` reads a
  string of `E`/`O` characters, and the literal words `P`, `Q`, `R_0..R_6`
  are the `pair_merger` words `P`, `Q` and the ordered `first_blocks` of
  the shared witness file `words.json`, copied verbatim.
* The shortcut map is `collatzT` from Core. `step E x` applies it only at an
  even `x` and `step O x` only at an odd `x` (otherwise `none`); `run w x`
  applies the letters of `w` left to right, `none` when some letter's
  parity guard fails. "`w` is native at `x`" is `run w x = some y` for some
  `y`, and "reaches `x`" is `run w n = some x`.
* Powers are `pow u m = (List.replicate m u).flatten`, so `V^r` is
  `pow V r`, `B^(7t)` is `pow B (7 * t)`, and `(R_0...R_6)^t` is
  `pow Rall t` with `Rall` the concatenation of `R`. Juxtaposition of words
  is `++`.
* `n` is `nOf r w` and `h` is `hOf n`, both with natural-number division;
  that the divisions are exact (so that `n`, `h` are the integers of the
  prose) is the conjunct `9 ∣ 8 * n + 27` together with the hypothesis
  `2 ^ (11 * r + 3) * w ≡ 47 [MOD 27]`, which makes `3 ∣ 2 ^ (11 * r + 3) *
  w - 47` (the subtraction is not truncated, as `2 ^ (11 * r + 3) * w >= 47`).
* "Positive odd integer `w`" is `0 < w ∧ Odd w`. The hypothesis "native at
  `n`" is `native (source r t) n`, and the conclusion `0 < h < n` is
  `0 < hOf n ∧ hOf n < n`.
* "Every nonempty source prefix exceeds `n`": every nonempty prefix `p` of
  `source r t` (`p <+: source r t`, `p ≠ []`) is native at `n` and its value
  `y` satisfies `n < y`.
* `x / n > ...` is stated in `ℚ`, with `rho = 2187 / 2048`.
* "Such `w` exist for every `r`, `t`" is `suchWExist`: for every `r >= 37`
  and `t` there is a `w` meeting all the hypotheses of the merger part,
  including nativity of the source word at `n`.
-/
import Collatz.Core
import Mathlib.Data.Nat.ModEq
import Mathlib.Data.Rat.Defs

namespace Collatz.L8242

open Collatz

/-- The two letters of a parity word: `E` halves an even number, `O` applies
`(3x+1)/2` to an odd number. -/
inductive Letter
  | E
  | O
  deriving DecidableEq

/-- Reads a character as a letter; the literal words below use only `E`
and `O`. -/
def letterOfChar (c : Char) : Letter :=
  if c = 'O' then Letter.O else Letter.E

/-- The word spelled by a string of `E`/`O` characters. -/
def word (s : String) : List Letter :=
  s.toList.map letterOfChar

/-- One letter of the shortcut map: `E` at an even number, `O` at an odd
number, and `none` when the parity guard fails. -/
def step : Letter → ℕ → Option ℕ
  | Letter.E, x => if x % 2 = 0 then some (collatzT x) else none
  | Letter.O, x => if x % 2 = 1 then some (collatzT x) else none

/-- Running a word from `x`: the letters act left to right, `none` as soon
as a parity guard fails. -/
def run : List Letter → ℕ → Option ℕ
  | [], x => some x
  | a :: w, x => (step a x).bind (run w)

/-- A word is native at `x` when all its parity guards hold from `x`. -/
def native (w : List Letter) (x : ℕ) : Prop :=
  ∃ y, run w x = some y

/-- The `m`-fold repetition `u^m` of a word. -/
def pow (u : List Letter) (m : ℕ) : List Letter :=
  (List.replicate m u).flatten

/-- `V = OOOOEOOOEEE`. -/
def V : List Letter :=
  word "OOOOEOOOEEE"

/-- `B = EO V^5`. -/
def B : List Letter :=
  word "EO" ++ pow V 5

/-- `rho = 2187/2048`. -/
def rho : ℚ :=
  2187 / 2048

/-- The `pair_merger` word `P`. -/
def P : List Letter :=
  word "EOOOOOEOOOEEEOOOOEOOOEEEOOOOEOOOEEEOOOOEOOOEEEOOOOEOOOEEEEOEOOEEOOOEOOOEEEOEOOEOEOOOEE"

/-- The `pair_merger` word `Q`. -/
def Q : List Letter :=
  word "OOEEEOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOEOEOEOOOEOOEOEOOEEOOOEOEEEEEO"

/-- The ordered `first_blocks` `R_0, ..., R_6`. -/
def R : List (List Letter) :=
  [word "OOEEEOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOO",
   word "EOEOOEEOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOE",
   word "OOOEEOOOEOOOEEEOOOOEOOOEEEOOOOEOOOEEEOOOOEOOOEEEOOOOEOOOE",
   word "EEEEOOOEEOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEO",
   word "OEEEEOEEOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOO",
   word "OOEEOOEOEEOOOEOOEOOOOOOEOOEEOEOOEEOEOEEEEOEEEOEEOEOOEOEEE",
   word "EEEOEOEEOOOEOOOOOEEEEOOOOEOEEOEEEEEOOOEEEOEEOEEOOOEOOOEEE"]

/-- The concatenation `R_0 ... R_6`. -/
def Rall : List Letter :=
  R.flatten

/-- The source word `OOE V^r B^(7t) P`. -/
def source (r t : ℕ) : List Letter :=
  word "OOE" ++ pow V r ++ pow B (7 * t) ++ P

/-- The merged word `OOEO V^r (R_0...R_6)^t Q`. -/
def target (r t : ℕ) : List Letter :=
  word "OOEO" ++ pow V r ++ pow Rall t ++ Q

/-- `n = (2^(11r+3) w - 47)/3`. -/
def nOf (r w : ℕ) : ℕ :=
  (2 ^ (11 * r + 3) * w - 47) / 3

/-- `h = (8n+27)/9`. -/
def hOf (n : ℕ) : ℕ :=
  (8 * n + 27) / 9

/-- The merger part: for every `r >= 37`, `t >= 0` and positive odd `w`
with `2^(11r+3) w = 47 mod 27` such that the source word is native at `n`,
the integer `h` satisfies `0 < h < n`, its word reaches the same point `x`,
every nonempty source prefix exceeds `n`, and `x/n` obeys the displayed
lower bound. -/
def mergerPart : Prop :=
  ∀ r t w : ℕ, 37 ≤ r → 0 < w → Odd w →
    2 ^ (11 * r + 3) * w ≡ 47 [MOD 27] →
    native (source r t) (nOf r w) →
      9 ∣ 8 * nOf r w + 27 ∧ 0 < hOf (nOf r w) ∧ hOf (nOf r w) < nOf r w ∧
      ∃ x : ℕ, run (source r t) (nOf r w) = some x ∧
        run (target r t) (hOf (nOf r w)) = some x ∧
        (∀ p : List Letter, p <+: source r t → p ≠ [] →
          ∃ y : ℕ, run p (nOf r w) = some y ∧ nOf r w < y) ∧
        (3 ^ 54 / 2 ^ 89 : ℚ) * rho ^ r * (3 ^ 36 / 2 ^ 57 : ℚ) ^ (7 * t) <
          (x : ℚ) / (nOf r w : ℚ)

/-- "Such `w` exist for every `r`, `t`": positive odd `w` with
`2^(11r+3) w = 47 mod 27` and the source word native at `n`. -/
def suchWExist : Prop :=
  ∀ r t : ℕ, 37 ≤ r →
    ∃ w : ℕ, 0 < w ∧ Odd w ∧ 2 ^ (11 * r + 3) * w ≡ 47 [MOD 27] ∧
      native (source r t) (nOf r w)

/-- The full claim. -/
def statement : Prop :=
  mergerPart ∧ suchWExist

end Collatz.L8242
