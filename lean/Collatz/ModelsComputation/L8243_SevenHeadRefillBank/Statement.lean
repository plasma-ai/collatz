/-
Collatz/ModelsComputation/L8243_SevenHeadRefillBank/Statement.lean -- the
statement of claim L8243 (seven smaller original heads supply every refill
phase).

Wiki claim: wiki/theory/models_computation/relational_induction/L8243_seven_head_refill_bank.
Statement field: For the shortcut 3x+1 map let V=OOOOEOOOEEE, B=EO V^5, f(Y)=3^34(9Y+19)/2^57, e=(2,18,9,2,2,3,2), p=(5,1,43277,37,7,10,17), and H_i(Y)=3^e_i Y-p_i. For every r>=13, positive odd w with 2^(11r+3)w=47 mod9, and q>=5 for which OOE V^r B^q is native at n=(2^(11r+3)w-47)/3, each of the seven H_i(f^q(3^(7r)w)) is reached by an explicit ordinary positive head h<n. The seven heads are the formulas in Conventions. Fixed native length-57 words carry H_i(Y) to H_(i+1 mod7)(f(Y)) on exactly the source B guard. This covers all seven phases during the refill run, without asserting merger coverage at every departure.

Rendering notes:

* The shortcut map is `T` on `ℤ` (`T x = x / 2` at even `x`,
  `(3x+1)/2` at odd `x`, with exact integer division), so that the
  transition part can range over every integer `Y` and `H_i(Y)` may be
  negative; on positive integers it is the Core map `collatzT`. A word is
  a `List Letter` over `E` (even step) and `O` (odd step); `word s` reads
  a string of `E`/`O` characters. `native w x` says that every letter's
  parity guard holds along the orbit of `x`, and `run w x` applies the
  letters left to right (it is meaningful when `w` is native at `x`).
  "`w` reaches `y` from `x`" is `native w x` together with `run w x = y`.
* Powers are `pow u m = (List.replicate m u).flatten`; juxtaposition of
  words is `++`. `V`, `B`, `e`, `p`, `f`, `H` are as in the prose; `f` is
  the rational map, `f^q` is `f^[q]`, and `H` is defined over any commutative
  ring so that it applies to integers and to rationals.
* The index `i + 1 mod 7` is addition in `Fin 7`.
* "Fixed native length-57 words carry `H_i(Y)` to `H_(i+1)(f(Y))` on exactly
  the source `B` guard" is the first conjunct: there are words `R i` of length
  57 such that, for every integer `Y` and every `i`, `R i` is native at
  `H_i(Y)` exactly when `B` is native at `3Y-17`; and when it is, `B` carries
  `3Y-17` to `3 f(Y) - 17` and `R i` carries `H_i(Y)` to `H_(i+1)(f(Y))`.
  The prose's `T_B(3Y-17) = 3 f(Y) - 17` and `T_(R_i)(H_i(Y)) = H_j(f(Y))`
  are compared in `ℚ`, the carried values being integers.
* `n = (2^(11r+3) w - 47)/3` is the natural number with
  `3 n + 47 = 2^(11r+3) w` (the division is exact by that equation). "Positive
  odd `w`" is `0 < w ∧ Odd w`; the congruence is `2^(11r+3) w ≡ 47 [MOD 9]`.
  "`OOE V^r B^q` is native at `n`" is `native (word "OOE" ++ pow V r ++ pow B q) n`.
* The seven heads are `head r w j`, `j : Fin 7`, in the order of Conventions;
  in the fourth and fifth heads `7r+2 = 2l+g` with `g ∈ {0,1}` is
  `l = (7r+2)/2`, `g = (7r+2) % 2`, and in the sixth `7r+3 = 2l+g` is read the
  same way; the natural-number exponent subtractions are never truncated for
  `r ≥ 13`.
  "An explicit ordinary positive head `h < n`" is `0 < head r w j` and
  `head r w j < n`; "reached" is some word native at the head with the
  stated run value. "Each of the seven `H_i(f^q(3^(7r) w))` is reached by an
  explicit head" is `∀ i, ∃ j, ...`; the head index `j` is allowed to depend
  on `i` and `q`.
-/
import Mathlib.Algebra.Field.Rat
import Mathlib.Data.Nat.ModEq
import Mathlib.Algebra.Ring.Parity
import Mathlib.Algebra.Order.Ring.Cast

namespace Collatz.L8243

/-- The two letters of a parity word: `E` at an even number, `O` at an odd
number. -/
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

/-- The parity a letter requires. -/
def Letter.par : Letter → ℤ
  | Letter.E => 0
  | Letter.O => 1

/-- The shortcut map on the integers: `x / 2` at an even `x`, `(3x+1)/2`
at an odd `x`. -/
def T (x : ℤ) : ℤ :=
  if x % 2 = 0 then x / 2 else (3 * x + 1) / 2

/-- A word is native at `x` when every letter's parity guard holds along the
orbit of `x`. -/
def native : List Letter → ℤ → Prop
  | [], _ => True
  | a :: w, x => x % 2 = a.par ∧ native w (T x)

/-- Running a word from `x`: the letters act left to right. -/
def run : List Letter → ℤ → ℤ
  | [], x => x
  | _ :: w, x => run w (T x)

/-- The `m`-fold repetition `u^m` of a word. -/
def pow (u : List Letter) (m : ℕ) : List Letter :=
  (List.replicate m u).flatten

/-- `V = OOOOEOOOEEE`. -/
def V : List Letter :=
  word "OOOOEOOOEEE"

/-- `B = EO V^5`. -/
def B : List Letter :=
  word "EO" ++ pow V 5

/-- `f(Y) = 3^34 (9Y+19) / 2^57`. -/
def f (Y : ℚ) : ℚ :=
  3 ^ 34 * (9 * Y + 19) / 2 ^ 57

/-- `e = (2,18,9,2,2,3,2)`. -/
def e : Fin 7 → ℕ
  | 0 => 2
  | 1 => 18
  | 2 => 9
  | 3 => 2
  | 4 => 2
  | 5 => 3
  | 6 => 2

/-- `p = (5,1,43277,37,7,10,17)`. -/
def p : Fin 7 → ℕ
  | 0 => 5
  | 1 => 1
  | 2 => 43277
  | 3 => 37
  | 4 => 7
  | 5 => 10
  | 6 => 17

/-- `H_i(Y) = 3^(e_i) Y - p_i`, over any commutative ring. -/
def H {R : Type} [CommRing R] (i : Fin 7) (Y : R) : R :=
  3 ^ e i * Y - (p i : R)

/-- The seven original heads, in the order of Conventions. -/
def head (r w : ℕ) : Fin 7 → ℤ
  | 0 => 2 ^ (11 * r - 4) * 3 ^ 3 * w - 17
  | 1 => 2 ^ (11 * r - 5) * 3 ^ 4 * w - 17
  | 2 => 2 ^ (11 * r - 139) * 3 ^ 88 * w - 17
  | 3 => 2 ^ (3 * ((7 * r + 2) / 2)) * 3 ^ ((7 * r + 2) % 2) * w - 5
  | 4 => 2 ^ (3 * ((7 * r + 2) / 2)) * 3 ^ ((7 * r + 2) % 2) * w - 7
  | 5 => 2 ^ (3 * ((7 * r + 3) / 2)) * 3 ^ ((7 * r + 3) % 2) * w - 10
  | 6 => 2 ^ (7 * r + 18) * w - 1

/-- The claim: the seven-state bank transitions on the source `B` guard, and
the supply of every phase `H_i(f^q(3^(7r) w))` by a positive head below `n`. -/
def statement : Prop :=
  (∃ R : Fin 7 → List Letter, (∀ i, (R i).length = 57) ∧
    ∀ (i : Fin 7) (Y : ℤ),
      (native (R i) (H i Y) ↔ native B (3 * Y - 17)) ∧
      (native B (3 * Y - 17) →
        ((run B (3 * Y - 17) : ℤ) : ℚ) = 3 * f Y - 17 ∧
        ((run (R i) (H i Y) : ℤ) : ℚ) = H (i + 1) (f Y))) ∧
  ∀ r : ℕ, 13 ≤ r → ∀ w : ℕ, 0 < w → Odd w →
    2 ^ (11 * r + 3) * w ≡ 47 [MOD 9] →
    ∀ q : ℕ, 5 ≤ q → ∀ n : ℕ, 3 * n + 47 = 2 ^ (11 * r + 3) * w →
      native (word "OOE" ++ pow V r ++ pow B q) n →
      ∀ i : Fin 7, ∃ j : Fin 7, 0 < head r w j ∧ head r w j < n ∧
        ∃ W : List Letter, native W (head r w j) ∧
          ((run W (head r w j) : ℤ) : ℚ) = H i (f^[q] (3 ^ (7 * r) * w))

end Collatz.L8243
