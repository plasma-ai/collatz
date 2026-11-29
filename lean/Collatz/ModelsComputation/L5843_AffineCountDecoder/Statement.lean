/-
Collatz/ModelsComputation/L5843_AffineCountDecoder/Statement.lean -- the
statement of claim L5843 (affine count decoder).

Wiki claim: wiki/theory/models_computation/L5843_affine_count_decoder.
Statement field: For o(v)=3v/2, u(v)=(3v-1)/4 and p(v)=(v-1)/4, a formal word of
specified counts (a,b) and offset D in (3^a v-D)/2^b is unique if it exists.
The offset recursion in the proof decides existence with the decreasing integer
rank b. It gives complete zero-head spectra at nonintegral negative dyadics and
complete reduced cycle-head queries to v=2, the latter using only binary counts
d,d+1,d+2 for reduced input A/2^d. These are inner finite decisions, not bounds
on the actual forward time needed for a smaller-owner certificate.

Rendering notes:

* Forward words are `List Letter` (`o`, `u`, `p`), applied left to right
  (`evalF`). A guarded inverse word is a `List Letter` too, its letters
  read as the inverse letters `V = 2v/3`, `U = (4v+1)/3`, `P = 4v+1`
  (`evalI`), applied left to right; the reversed inverse word of a
  forward word `w` is `w.reverse`.
* The counts of a word are `ternary` (`o`, `u` count 1, `p` count 0) and
  `binary` (`o` counts 1, `u`, `p` count 2), summed by `countA`,
  `countB`; the charge is `2b - 3a`.
* "A formal word of counts (a,b) and offset D in (3^a v-D)/2^b" is
  `Form w a b D`: the counts of `w` are `(a, b)` and `w` acts as
  `v ↦ (3^a v - D)/2^b` on every rational `v`, with the offset `D` an
  integer. Uniqueness is the first conjunct.
* The offset recursion is `decode D b a`, the first-letter peeling of
  the proof (table of first letters, rejection of a negative offset, of
  an unavailable count, of a nonzero offset at `b = 0`); it is defined
  by well-founded recursion on the rank `b`, which drops by one or two at
  each recursive call. It returns the forward word. Offset `0` is
  covered by the even case (every remaining letter is `o`, so acceptance
  needs `a = b`). "Decides existence" is the second conjunct (`decode`
  accepts exactly the words with that form).
* A dyadic guard is membership of the state in `Z[1/2]` (`Dyadic`),
  required of every state of the inverse chain. A zero head of `v` is a
  guarded inverse word that reaches `0` and not earlier (the
  first-zero convention, excluding later `V` loops at zero)
  (`IsZeroHead`). "Nonintegral negative dyadic" is `-D/2^b` with `D`
  positive odd and `b ≥ 1`; its zero-head spectrum is the set, for each
  count `a`, of zero heads with ternary count `a`; the statement says
  that this set is the decoded head when `a < b` and `decode` accepts,
  and empty otherwise, and that every zero head has binary count `b`.
* A reduced cycle head of `v` to `2` is a guarded inverse word reaching `2` with no
  integer state before its penultimate state (`IsCycleHead`), the
  first-integer convention of the proof: the first integer reached is
  `2` itself or `3` followed by the final `V`; zero-charge loops through
  `2, 3` are excluded. The reduced input is `A/2^d` with `d = 0` or `A`
  odd. The cycle-head decision queries `decode (2 * 3^a - A * 2^(b-d)) b a`
  over `b ∈ {d, d+1, d+2}` and `a ≤ b`, rejecting the others; capping the
  charge `2b - 3a` by any `cap` is the last clause of that part. The
  integer inputs are the final conjunct: the empty head at `2`, `V` at
  `3` and no head at any other integer.
* The closing sentence of the statement (the finite decisions bound no
  forward time) is a scope remark with no mathematical content to state.
-/
import Mathlib

namespace Collatz.L5843

/-- The three forward letters `o, u, p`; a word is a list of letters. -/
inductive Letter
  | o
  | u
  | p

/-- Forward letters `o(v) = 3v/2`, `u(v) = (3v-1)/4`, `p(v) = (v-1)/4`. -/
def fwd : Letter → ℚ → ℚ
  | .o, v => 3 * v / 2
  | .u, v => (3 * v - 1) / 4
  | .p, v => (v - 1) / 4

/-- Inverse letters `V(v) = 2v/3`, `U(v) = (4v+1)/3`, `P(v) = 4v+1`,
named by the forward letter they invert. -/
def inv : Letter → ℚ → ℚ
  | .o, v => 2 * v / 3
  | .u, v => (4 * v + 1) / 3
  | .p, v => 4 * v + 1

/-- A forward word applied left to right. -/
def evalF : List Letter → ℚ → ℚ
  | [], v => v
  | l :: t, v => evalF t (fwd l v)

/-- An inverse word applied left to right. -/
def evalI : List Letter → ℚ → ℚ
  | [], v => v
  | l :: t, v => evalI t (inv l v)

/-- The ternary count of a letter: `o, u` have `3`-count `1`, `p` has `0`. -/
def ternary : Letter → ℕ
  | .o => 1
  | .u => 1
  | .p => 0

/-- The binary count of a letter: `o` has `2`-count `1`, `u, p` have `2`. -/
def binary : Letter → ℕ
  | .o => 1
  | .u => 2
  | .p => 2

/-- The ternary count `a` of a word. -/
def countA (w : List Letter) : ℕ :=
  (w.map ternary).sum

/-- The binary count `b` of a word. -/
def countB (w : List Letter) : ℕ :=
  (w.map binary).sum

/-- The charge `2b - 3a` of a word. -/
def charge (w : List Letter) : ℤ :=
  2 * (countB w : ℤ) - 3 * (countA w : ℤ)

/-- The word `w` has counts `(a, b)` and offset `D`: it acts as
`v ↦ (3^a v - D) / 2^b` on every rational `v`. -/
def Form (w : List Letter) (a b : ℕ) (D : ℤ) : Prop :=
  countA w = a ∧ countB w = b ∧
    ∀ v : ℚ, evalF w v = (3 ^ a * v - D) / 2 ^ b

/-- The offset recursion: peel the first letter of the unique word of
counts `(a, b)` and offset `D`, by recursion on the rank `b`, which drops
by one (`o`) or two (`u`, `p`) at each step. Returns the forward word. -/
def decode (D : ℤ) (b a : ℕ) : Option (List Letter) :=
  match b with
  | 0 => if D = 0 ∧ a = 0 then some [] else none
  | b + 1 =>
    if D < 0 then none
    else if D % 2 = 0 then
      match a with
      | 0 => none
      | a' + 1 => (decode (D / 2) b a').map (Letter.o :: ·)
    else
      match b with
      | 0 => none
      | b' + 1 =>
        if (D - 3 ^ a) % 4 = 0 then
          (decode ((D - 3 ^ a) / 4) b' a).map (Letter.p :: ·)
        else
          match a with
          | 0 => none
          | a' + 1 =>
            if (D - 3 ^ a') % 4 = 0 then
              (decode ((D - 3 ^ a') / 4) b' a').map (Letter.u :: ·)
            else none
termination_by b

/-- A dyadic rational: an element of `Z[1/2]`. -/
def Dyadic (q : ℚ) : Prop :=
  ∃ (n : ℤ) (k : ℕ), q = n / 2 ^ k

/-- An integer, as a rational. -/
def IsInt (q : ℚ) : Prop :=
  ∃ n : ℤ, q = n

/-- Every state of the inverse chain from `v` along `H` is dyadic. -/
def IsGuarded (H : List Letter) (v : ℚ) : Prop :=
  ∀ i, i ≤ H.length → Dyadic (evalI (H.take i) v)

/-- `H` is a guarded inverse word from `v` first reaching `0` at its end. -/
def IsZeroHead (v : ℚ) (H : List Letter) : Prop :=
  IsGuarded H v ∧ evalI H v = 0 ∧ ∀ i, i < H.length → evalI (H.take i) v ≠ 0

/-- `H` is a guarded inverse word from `v` to `2`, with no integer state
before the penultimate one (the first-integer convention). -/
def IsCycleHead (v : ℚ) (H : List Letter) : Prop :=
  IsGuarded H v ∧ evalI H v = 2 ∧
    ∀ i, i + 1 < H.length → ¬ IsInt (evalI (H.take i) v)

/-- Claim L5843: unique affine-count decoding, complete zero-head
spectra, complete reduced cycle-head queries and the integer inputs. -/
def statement : Prop :=
  -- unique decoding and the offset recursion decides existence
  (∀ (a b : ℕ) (D : ℤ) (w w' : List Letter),
      Form w a b D → Form w' a b D → w = w') ∧
    (∀ (a b : ℕ) (D : ℤ) (w : List Letter),
      decode D b a = some w ↔ Form w a b D) ∧
    (∀ (a b : ℕ) (D : ℤ),
      (∃ w, Form w a b D) ↔ (decode D b a).isSome) ∧
  -- complete zero-head spectra at nonintegral negative dyadics
  (∀ (D : ℤ) (b : ℕ), Odd D → 0 < D → 1 ≤ b →
      (∀ H, IsZeroHead (-(D : ℚ) / 2 ^ b) H → countB H = b) ∧
      ∀ (a : ℕ) (H : List Letter),
        (IsZeroHead (-(D : ℚ) / 2 ^ b) H ∧ countA H = a) ↔
          (a < b ∧ ∃ w, decode D b a = some w ∧ H = w.reverse)) ∧
  -- complete reduced cycle-head queries to v = 2
  (∀ (A : ℤ) (d : ℕ), (d = 0 ∨ Odd A) →
      (∀ H, IsCycleHead ((A : ℚ) / 2 ^ d) H ↔
        ∃ b, d ≤ b ∧ b ≤ d + 2 ∧ ∃ a, a ≤ b ∧
          ∃ w, decode (2 * 3 ^ a - A * 2 ^ (b - d)) b a = some w ∧
            H = w.reverse) ∧
      ∀ cap : ℤ,
        (∃ H, IsCycleHead ((A : ℚ) / 2 ^ d) H ∧ charge H ≤ cap) ↔
          ∃ b, d ≤ b ∧ b ≤ d + 2 ∧ ∃ a, a ≤ b ∧
            2 * (b : ℤ) - 3 * (a : ℤ) ≤ cap ∧
            (decode (2 * 3 ^ a - A * 2 ^ (b - d)) b a).isSome) ∧
  -- integer inputs: the empty head at 2, V at 3, nothing else
  (∀ (n : ℤ) (H : List Letter),
      IsCycleHead (n : ℚ) H ↔
        (n = 2 ∧ H = []) ∨ (n = 3 ∧ H = [Letter.o]))

end Collatz.L5843
