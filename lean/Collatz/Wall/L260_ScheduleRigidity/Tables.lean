/-
Collatz/Wall/L260_ScheduleRigidity/Tables.lean -- the named words
and census tables of claim L260: the canonical G2' word (1,1,0), the
17-cycle word, the census word enumerators (all words of length p /
up to P, with completeness lemmas), and the negative/positive
realizer tables at q = 3.

Plain `namespace Collatz` vocabulary (consumed by the Statement and
Census leaves). The named `q5Table` / `q9Table` census tables exist
so the card's T4 attainment legs can be stated as named parts.
The kernel-decided census theorems over these tables live in
`Census.lean` (the build-cost driver, isolated there so targeted
rebuilds stay small).
-/
import Collatz.Wall.L260_ScheduleRigidity.Words

namespace Collatz

/-- The canonical G2' word `(1,1,0)`. -/
def w110 : List Bool := [true, true, false]

/-- The 17-cycle word (the rotation at member 17). -/
def w17 : List Bool :=
  [true, true, true, true, false, true, true, true, false, false, false]

/-- All parity words of length exactly `p`. -/
def allWords : ℕ → List (List Bool)
  | 0 => [[]]
  | p + 1 => (allWords p).flatMap (fun w => [false :: w, true :: w])

/-- Completeness of the enumerator: `allWords p` is exactly the
length-`p` words (no census word is missed). -/
theorem mem_allWords : ∀ {p : ℕ} {w : List Bool}, w ∈ allWords p ↔ w.length = p := by
  intro p
  induction p with
  | zero =>
    intro w
    constructor
    · intro h
      simp only [allWords, List.mem_singleton] at h
      simp [h]
    · intro h
      have : w = [] := List.eq_nil_of_length_eq_zero h
      simp [this, allWords]
  | succ p ih =>
    intro w
    simp only [allWords, List.mem_flatMap]
    constructor
    · rintro ⟨v, hv, hw⟩
      have hlen := ih.mp hv
      simp only [List.mem_cons] at hw
      rcases hw with rfl | (rfl | h)
      · simp [hlen]
      · simp [hlen]
      · simp at h
    · intro hlen
      cases w with
      | nil => simp at hlen
      | cons b v =>
        refine ⟨v, ih.mpr (by simpa using hlen), ?_⟩
        cases b <;> simp

/-- All parity words of lengths `1..P` (the census fence). -/
def wordsUpTo (P : ℕ) : List (List Bool) :=
  (List.range P).flatMap (fun i => allWords (i + 1))

/-- Completeness of the enumerator: `wordsUpTo P` is exactly the
nonempty words of length `≤ P` (the census fence, explicit). -/
theorem mem_wordsUpTo {P : ℕ} {w : List Bool} :
    w ∈ wordsUpTo P ↔ (1 ≤ w.length ∧ w.length ≤ P) := by
  simp only [wordsUpTo, List.mem_flatMap, List.mem_range, mem_allWords]
  constructor
  · rintro ⟨i, hiP, hlen⟩
    omega
  · rintro ⟨h1, h2⟩
    exact ⟨w.length - 1, by omega, by omega⟩

/-- The 15 negative integer realizers (the three 3n-1 cycles, negated),
each paired with its own word rotation. -/
def negTable : List (ℤ × List Bool) :=
  [(-1, [true]),
   (-5, [true, true, false]),
   (-7, [true, false, true]),
   (-10, [false, true, true]),
   (-17, [true, true, true, true, false, true, true, true, false, false, false]),
   (-25, [true, true, true, false, true, true, true, false, false, false, true]),
   (-34, [false, true, true, true, true, false, true, true, true, false, false]),
   (-37, [true, true, false, true, true, true, false, false, false, true, true]),
   (-41, [true, true, true, false, false, false, true, true, true, true, false]),
   (-55, [true, false, true, true, true, false, false, false, true, true, true]),
   (-61, [true, true, false, false, false, true, true, true, true, false, true]),
   (-68, [false, false, true, true, true, true, false, true, true, true, false]),
   (-82, [false, true, true, true, false, false, false, true, true, true, true]),
   (-91, [true, false, false, false, true, true, true, true, false, true, true]),
   (-136, [false, false, false, true, true, true, true, false, true, true, true])]

/-- The census value set (the 15 negatives). -/
def negValues : List ℤ := negTable.map Prod.fst

/-- The two positive integer realizers (the trivial cycle `{1, 2}`). -/
def posTable : List (ℤ × List Bool) :=
  [(1, [true, false]), (2, [false, true])]

/-- The q = 5 census table: the two negative integer realizers (the
5n-1 cycle `{1, 2}`, negated), each paired with its own word
rotation. -/
def q5Table : List (ℤ × List Bool) :=
  [(-1, [true, false]), (-2, [false, true])]

/-- The q = 9 census table: the three negative integer realizers (the
9n-1 cycle `{1, 4, 2}`, negated), each paired with its own word
rotation. -/
def q9Table : List (ℤ × List Bool) :=
  [(-1, [true, false, false]),
   (-2, [false, true, false]),
   (-4, [false, false, true])]

end Collatz
