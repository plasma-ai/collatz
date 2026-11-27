/-
Collatz/ModelsComputation/L5824_NegativeReserveMinima/Statement.lean --
the statement of claim L5824 (negative reserve minima).

Wiki claim: wiki/theory/models_computation/L5824_negative_reserve_minima.
Statement field: For the guarded inverse maps P(y)=4y+2, U(y)=4y/3 for y=0 mod3,
and V(y)=(2y-1)/3 for y=2 mod3, let a count U,V, b count two
for P,U and one for V, and s=2b-3a. At an integer shadow c<=-3,
v=-(c+1) gives a nonincreasing potential v(2/3)^s. For any fixed
integer initial c<=-2 other than -1 and fixed upper bound on final s,
there are finitely many inverse words after removing initial repetitions
of the -3,-4 cycle; off that cycle there are finitely many words outright.
Let F_K(Y) be the minimum endpoint of all guarded inverse words from
Y>=0 with at most K U,V letters and unrestricted P depth. If 3^K divides
Y+3, then F_K(Y)=(8/9)^floor(K/2)(Y+3)-3. If 3^K divides Y+4,
then F_0(Y)=Y and, for K>=1,
F_K(Y)=(2/3)(8/9)^floor((K-1)/2)(Y+4)-3.

Rendering notes (the proof module follows these readings):

* Letters are `P`, `U`, `V`; a word is a `List Letter`, read left to
  right (first letter applied first). `step` is the guarded inverse
  map on integers (`none` when the guard fails: `U` needs `3 ∣ y`, `V`
  needs `y ≡ 2 (mod 3)`; ℤ division is exact on guarded inputs) and
  `run w y = some y'` says `w` is legal from `y` with endpoint `y'`.
  Words and endpoints are over ℤ throughout, the shadows `c ≤ -3`
  included.
* `a`, `b`, `s` are `wordA`, `wordB`, `wordS` (`s = 2b - 3a ∈ ℤ`): the
  letters carry `(a, b)` = `(0, 2)` for `P`, `(1, 2)` for `U`, `(1, 1)`
  for `V`. The potential is `potential c s = -(c+1) * (2/3)^s` in ℚ
  (integer power).
* "Nonincreasing potential" (`potentialNonincreasing`) is read along a
  path: for `c ≤ -3` and a legal word split `w₁ ++ w₂` with
  intermediate shadow `c₁` and final `c₂`, the endpoint `c₂ ≤ -3` and
  the potential after the whole word (charge `s(w₁ ++ w₂)`) is at most
  the potential at `c₁` (charge `s w₁`). Taking `w₂ = []` gives
  `c₁ ≤ -3`, so every intermediate shadow stays in range.
* "Fixed integer initial `c ≤ -2` other than `-1`" is `c ≤ -2`
  (`-1` is already excluded); "fixed upper bound on final s" is
  `wordS w ≤ S` for `S : ℤ`. "Finitely many words" is a finite set
  `T`. Initial repetitions of the cycle -3 -U-> -4 -V-> -3 (loop word
  `UV` at `c = -3`) and -4 -V-> -3 -U-> -4 (loop word `VU` at
  `c = -4`) are removed as a prefix `(loop)^j`: every legal word with
  `wordS w ≤ S` is `loop^j ++ w'` with `w'` in the finite set `T`
  (`finiteOnCycle`). Off the cycle (`c ≠ -3, -4`) the set of legal
  words with `wordS w ≤ S` is itself finite (`finiteOffCycle`).
* `endpoints K Y` is the set of endpoints of legal words from `Y` with
  `wordA w ≤ K` (at most `K` letters `U`, `V`; any number of `P`),
  and `F_K(Y)` is its least element: the claims assert the existence
  of a least element `m`, as `IsLeast (endpoints K Y) m`, together
  with its value (the value is stated in ℚ, `⌊K/2⌋` is ℕ division).
  `Y ≥ 0` is an integer and divisibility is in ℤ.
* In the second minimum statement, `F_0(Y) = Y` is asserted under the
  hypothesis `3^K ∣ Y + 4` as written (for `K = 0` the hypothesis is
  vacuous, and `F_0` does not depend on `K`), and the formula for
  `K ≥ 1` is `(2/3) * (8/9)^((K-1)/2) * (Y+4) - 3`.
-/
import Mathlib

namespace Collatz.L5824

/-- The three inverse maps: `P(y) = 4y+2`, `U(y) = 4y/3` for `y ≡ 0`
(mod 3), `V(y) = (2y-1)/3` for `y ≡ 2` (mod 3). -/
inductive Letter
  | P
  | U
  | V
  deriving DecidableEq

/-- The guarded inverse map of a letter on an integer (`none` when
the guard fails). -/
def step : Letter → ℤ → Option ℤ
  | .P, y => some (4 * y + 2)
  | .U, y => if y % 3 = 0 then some (4 * y / 3) else none
  | .V, y => if y % 3 = 2 then some ((2 * y - 1) / 3) else none

/-- The guarded inverse word, applied left to right; `run w y = some y'`
says `w` is legal from `y` with endpoint `y'`. -/
def run : List Letter → ℤ → Option ℤ
  | [], y => some y
  | l :: w, y => (step l y).bind (run w)

/-- Contribution of a letter to `a`: `U` and `V` count one. -/
def Letter.a : Letter → ℕ
  | .P => 0
  | .U => 1
  | .V => 1

/-- Contribution of a letter to `b`: two for `P` and `U`, one for `V`. -/
def Letter.b : Letter → ℕ
  | .P => 2
  | .U => 2
  | .V => 1

/-- `a(w)`: the number of letters `U`, `V`. -/
def wordA (w : List Letter) : ℕ :=
  (w.map Letter.a).sum

/-- `b(w)`: two for each `P` and `U`, one for each `V`. -/
def wordB (w : List Letter) : ℕ :=
  (w.map Letter.b).sum

/-- The charge `s = 2b - 3a`. -/
def wordS (w : List Letter) : ℤ :=
  2 * wordB w - 3 * wordA w

/-- The potential `v (2/3)^s` of the shadow `c`, with `v = -(c+1)`
and `s` the charge. -/
def potential (c : ℤ) (s : ℤ) : ℚ :=
  (-((c : ℚ) + 1)) * (2 / 3) ^ s

/-- The endpoints of the legal words from `Y` with at most `K` letters
`U`, `V` (unrestricted `P` depth). -/
def endpoints (K : ℕ) (Y : ℤ) : Set ℤ :=
  {y' | ∃ w : List Letter, run w Y = some y' ∧ wordA w ≤ K}

/-- "At an integer shadow c<=-3, v=-(c+1) gives a nonincreasing
potential v(2/3)^s": along every legal path from `c ≤ -3`, split as
`w₁ ++ w₂` through the shadow `c₁`, the endpoint stays `≤ -3` and the
potential does not increase from `c₁` to the endpoint. -/
def potentialNonincreasing : Prop :=
  ∀ c : ℤ, c ≤ -3 → ∀ (w₁ w₂ : List Letter) (c₁ c₂ : ℤ),
    run w₁ c = some c₁ → run w₂ c₁ = some c₂ →
      c₂ ≤ -3 ∧ potential c₂ (wordS (w₁ ++ w₂)) ≤ potential c₁ (wordS w₁)

/-- "there are finitely many inverse words after removing initial
repetitions of the -3,-4 cycle", at the cycle shadows: from `-3` the
loop is `UV`, from `-4` it is `VU`. For every bound `S` on the final
charge, every legal word is a power of the loop followed by a word of
a fixed finite set. -/
def finiteOnCycle : Prop :=
  ∀ S : ℤ,
    (∃ T : Set (List Letter), T.Finite ∧
      ∀ w : List Letter, (run w (-3)).isSome → wordS w ≤ S →
        ∃ (j : ℕ) (w' : List Letter),
          w = (List.replicate j [Letter.U, Letter.V]).flatten ++ w' ∧ w' ∈ T) ∧
    (∃ T : Set (List Letter), T.Finite ∧
      ∀ w : List Letter, (run w (-4)).isSome → wordS w ≤ S →
        ∃ (j : ℕ) (w' : List Letter),
          w = (List.replicate j [Letter.V, Letter.U]).flatten ++ w' ∧ w' ∈ T)

/-- "off that cycle there are finitely many words outright": for every
initial integer `c ≤ -2` other than `-3`, `-4`, and every bound `S` on
the final charge, finitely many legal words. -/
def finiteOffCycle : Prop :=
  ∀ c : ℤ, c ≤ -2 → c ≠ -3 → c ≠ -4 → ∀ S : ℤ,
    {w : List Letter | (run w c).isSome ∧ wordS w ≤ S}.Finite

/-- "If 3^K divides Y+3, then F_K(Y)=(8/9)^floor(K/2)(Y+3)-3." -/
def minimumNegThree : Prop :=
  ∀ (K : ℕ) (Y : ℤ), 0 ≤ Y → (3 : ℤ) ^ K ∣ Y + 3 →
    ∃ m : ℤ, IsLeast (endpoints K Y) m ∧
      (m : ℚ) = (8 / 9) ^ (K / 2) * ((Y : ℚ) + 3) - 3

/-- "If 3^K divides Y+4, then F_0(Y)=Y and, for K>=1,
F_K(Y)=(2/3)(8/9)^floor((K-1)/2)(Y+4)-3." -/
def minimumNegFour : Prop :=
  ∀ (K : ℕ) (Y : ℤ), 0 ≤ Y → (3 : ℤ) ^ K ∣ Y + 4 →
    IsLeast (endpoints 0 Y) Y ∧
    (1 ≤ K → ∃ m : ℤ, IsLeast (endpoints K Y) m ∧
      (m : ℚ) = (2 / 3) * (8 / 9) ^ ((K - 1) / 2) * ((Y : ℚ) + 4) - 3)

/-- The full claim: the nonincreasing negative-shadow potential, the
finiteness of inverse words within a bounded final charge (on and off
the cycle), and the exact minima in both phases of the negative
two-cycle. -/
def statement : Prop :=
  potentialNonincreasing ∧ finiteOnCycle ∧ finiteOffCycle ∧
    minimumNegThree ∧ minimumNegFour

end Collatz.L5824
