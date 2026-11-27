/-
Collatz/ModelsComputation/L18_RegularOverApproximation/Fidelity.lean --
statement-fidelity suite for claim L18 (regular over-approximation,
whole statement).

The package renders the card's whole statement: (alpha) as
`encodingsInR`, (beta) as `stepClosure` + `reachableInR`, (gamma) as
`canonicalShapes` + `parameterTable` + `haltedExactly`, (delta) as
`descentCounts` + `pureAReach` + `terminationEquiv`. The pins below:

* transcribe each part def raw (restatement pins, `Iff.rfl`);
* pin the shape renderings against the card's regular expressions on
  concrete parameters (S1(i, j) = a^i (bc)^j, S2(j, i) = (bc)^j a^i,
  S3(j, i) = c (bc)^j a^i), the canonical overlaps, and the three
  halted words;
* replay each table row and each descent count concretely: one word
  per row stepped once, and one word per phase-analysis case run for
  the exact predicted step count to the predicted pure-a word
  (S1(2, 1) -> a^2 in 3 steps; S1(1, 1) -> a^5 in 3 steps;
  S2(1, 1) -> a^2 in 1 step; S3(1, 1) -> a^6 in 2 steps;
  S3(0, 2) -> a^4 in 1 step);
* replay reachability: configurations of the run from a^3 parsed as
  shapes, and a full halt from a word of R that is not an encoding
  (S3(1, 1) halts at "a" in 32 steps: 2 descent steps to a^6, then
  L17's seg-sum 30 along the T-orbit 6, 3, 5, 8, 4, 2, 1);
* witness non-vacuity of `InR` on all three shapes.

The machine (`tagStep`, `run`, `encode`, `bcRep`, `Halted`, `PureA`,
`HaltsFrom`) is L17's, imported unchanged; its own fidelity suite
pins it against the card's Conventions sentence. The literals here
are hand-checked against the step law (delete two, append the head's
production) and L17's pinned seg-sums; a wrong word, count, or parse
dies at `decide`.

Junk values documented (none load-bearing):

* The three shapes are total over all parameters, and the rendered
  `InR` disjunction is overlap-tolerant: a pure word a^i is
  simultaneously S1(i, 0) and S2(0, i), and (bc)^j is S1(0, j) and
  S2(j, 0). The card canonicalizes these overlaps for the TABLE's
  case split (`canonicalShapes`); membership in R is extensionally
  the same language either way, and the table rows carry the side
  conditions that make the split disjoint.
* Truncated subtraction appears in the table rows (i - 2, j - 1)
  only under side conditions (2 <= i, 1 <= j) that make it exact --
  the card's parameter values.
* `descentCounts`' S1-odd case hypothesis 1 <= j + q excludes only
  S1(1, 0) = "a", which is the table's halted row, not a descent.
-/
import Collatz.ModelsComputation.L18_RegularOverApproximation.Proof

namespace Collatz.L18

open L17 (Sym Word tagStep run encode bcRep Halted PureA HaltsFrom)

/-! ## Restatement pins: the part defs say what the card says -/

/-- RESTATEMENT PIN (clause (alpha)): a^n is in R for every n --
transcribed raw. -/
private theorem pin_1 : encodingsInR ↔ ∀ n : ℕ, InR (encode n) :=
  Iff.rfl

/-- RESTATEMENT PIN (clause (beta), closure): a word of R of length
>= 2 steps to a word of R -- transcribed raw. -/
private theorem pin_2 : stepClosure ↔
    ∀ w : Word, InR w → 2 ≤ w.length →
      ∃ w' : Word, tagStep w = some w' ∧ InR w' :=
  Iff.rfl

/-- RESTATEMENT PIN (clause (beta), consequence): every configuration
reachable from any a^n lies in R -- transcribed raw. -/
private theorem pin_3 : reachableInR ↔
    ∀ (n t : ℕ) (v : Word), run (encode n) t = some v → InR v :=
  Iff.rfl

/-- RESTATEMENT PIN (clause (gamma), canonicalization): the pure
overlaps S1(i, 0) = a^i and S2(j, 0) = (bc)^j -- transcribed raw. -/
private theorem pin_4 : canonicalShapes ↔
    (∀ i : ℕ, shapeS1 i 0 = encode i) ∧
    (∀ j : ℕ, shapeS2 j 0 = bcRep j) :=
  Iff.rfl

/-- RESTATEMENT PIN (clause (gamma), the table): the five stepping
rows with the card's side conditions and the three halted rows, in
the card's order -- transcribed raw. -/
private theorem pin_5 : parameterTable ↔
    (∀ i j : ℕ, 2 ≤ i →
      tagStep (shapeS1 i j) = some (shapeS1 (i - 2) (j + 1))) ∧
    (∀ j : ℕ, 1 ≤ j → tagStep (shapeS1 1 j) = some (shapeS3 j 0)) ∧
    Halted (shapeS1 1 0) ∧
    (∀ j i : ℕ, 1 ≤ j →
      tagStep (shapeS2 j i) = some (shapeS2 (j - 1) (i + 1))) ∧
    (∀ j i : ℕ, 1 ≤ j →
      tagStep (shapeS3 j i) = some (shapeS3 (j - 1) (i + 3))) ∧
    (∀ i : ℕ, 1 ≤ i →
      tagStep (shapeS3 0 i) = some (shapeS1 (i + 2) 0)) ∧
    Halted (shapeS3 0 0) ∧ Halted ([] : Word) :=
  Iff.rfl

/-- RESTATEMENT PIN (clause (gamma), tail): the halted words of R are
exactly the empty word, "a", and "c", and "b" is not in R --
transcribed raw. -/
private theorem pin_6 : haltedExactly ↔
    (∀ w : Word,
      (InR w ∧ Halted w) ↔ (w = [] ∨ w = [Sym.a] ∨ w = [Sym.c])) ∧
    ¬ InR [Sym.b] :=
  Iff.rfl

/-- RESTATEMENT PIN (clause (delta), exact counts): the five
phase-analysis run equations with the card's counts -- transcribed
raw. -/
private theorem pin_7 : descentCounts ↔
    (∀ q j : ℕ, 1 ≤ q →
      run (shapeS1 (2 * q) j) (q + (j + q)) = some (encode (j + q))) ∧
    (∀ q j : ℕ, 1 ≤ j + q →
      run (shapeS1 (2 * q + 1) j) (q + 1 + (j + q) + 1) =
        some (encode (3 * (j + q) + 2))) ∧
    (∀ j i : ℕ, 1 ≤ j → run (shapeS2 j i) j = some (encode (i + j))) ∧
    (∀ j i : ℕ, 1 ≤ j →
      run (shapeS3 j i) (j + 1) = some (encode (i + 3 * j + 2))) ∧
    (∀ i : ℕ, 1 ≤ i → run (shapeS3 0 i) 1 = some (encode (i + 2))) :=
  Iff.rfl

/-- RESTATEMENT PIN (clause (delta), summary): from any word of R the
run halts or reaches a pure-a word -- transcribed raw. -/
private theorem pin_8 : pureAReach ↔
    ∀ w : Word, InR w →
      HaltsFrom w ∨ ∃ (t : ℕ) (v : Word), run w t = some v ∧ PureA v :=
  Iff.rfl

/-- RESTATEMENT PIN (clause (delta), conclusion): termination on R
iff termination on the encodings iff every T-orbit reaches 1 --
transcribed raw. -/
private theorem pin_9 : terminationEquiv ↔
    ((∀ w : Word, InR w → HaltsFrom w) ↔
      (∀ n : ℕ, 1 ≤ n → HaltsFrom (encode n))) ∧
    ((∀ n : ℕ, 1 ≤ n → HaltsFrom (encode n)) ↔
      (∀ n : ℕ, 1 ≤ n → ReachesOne collatzT n)) :=
  Iff.rfl

/-! ## Shape pins: the renderings are the card's regular expressions -/

/-- PIN: S1(i, j) = a^i (bc)^j on concrete parameters. -/
private theorem pin_10 : shapeS1 2 1 = [.a, .a, .b, .c] := by decide
private theorem pin_11 : shapeS1 1 2 = [.a, .b, .c, .b, .c] := by decide

/-- PIN: S2(j, i) = (bc)^j a^i on concrete parameters. -/
private theorem pin_12 : shapeS2 2 1 = [.b, .c, .b, .c, .a] := by decide

/-- PIN: S3(j, i) = c (bc)^j a^i on concrete parameters. -/
private theorem pin_13 : shapeS3 1 2 = [.c, .b, .c, .a, .a] := by decide

/-- PIN: the canonical overlaps on concrete parameters. -/
private theorem pin_14 : shapeS1 3 0 = encode 3 := by decide
private theorem pin_15 : shapeS2 0 3 = encode 3 := by decide
private theorem pin_16 : shapeS1 0 2 = bcRep 2 := by decide
private theorem pin_17 : shapeS2 2 0 = bcRep 2 := by decide

/-- PIN: the three halted words of R, as words. -/
private theorem pin_18 : shapeS1 0 0 = ([] : Word) := by decide
private theorem pin_19 : shapeS1 1 0 = [.a] := by decide
private theorem pin_20 : shapeS3 0 0 = [.c] := by decide

/-- PIN: `InR` is non-vacuous through all three disjuncts. -/
private theorem pin_21 : InR [.a, .a, .b, .c] := Or.inl ⟨2, 1, by decide⟩
private theorem pin_22 : InR [.b, .c, .a] := Or.inr (Or.inl ⟨1, 1, by decide⟩)
private theorem pin_23 : InR [.c, .b, .c] := Or.inr (Or.inr ⟨1, 0, by decide⟩)

/-! ## Table-row pins: one concrete step per row -/

/-- PIN (row S1, i >= 2): a^2 (bc)^1 steps to a^0 (bc)^2. -/
private theorem pin_24 : tagStep (shapeS1 2 1) = some (shapeS1 0 2) := by decide

/-- PIN (row S1(1, j), j >= 1, the pivot): a (bc)^1 steps to
c (bc)^1. -/
private theorem pin_25 : tagStep (shapeS1 1 1) = some (shapeS3 1 0) := by decide

/-- PIN (halted row): S1(1, 0) = "a" is halted. -/
private theorem pin_26 : tagStep (shapeS1 1 0) = none := by decide

/-- PIN (row S2, j >= 1): (bc)^2 a^1 steps to (bc)^1 a^2. -/
private theorem pin_27 : tagStep (shapeS2 2 1) = some (shapeS2 1 2) := by decide

/-- PIN (row S3, j >= 1): c (bc)^1 a^1 steps to c (bc)^0 a^4. -/
private theorem pin_28 : tagStep (shapeS3 1 1) = some (shapeS3 0 4) := by decide

/-- PIN (row S3(0, i), i >= 1, the exit): c a^2 steps to a^4. -/
private theorem pin_29 : tagStep (shapeS3 0 2) = some (shapeS1 4 0) := by decide

/-- PIN (halted rows): S3(0, 0) = "c" and the empty word are
halted. -/
private theorem pin_30 : tagStep (shapeS3 0 0) = none := by decide
private theorem pin_31 : tagStep ([] : Word) = none := by decide

/-- PIN ("b" is a one-letter word matching no shape): the only
one-letter words of R are "a" and "c". -/
private theorem pin_32 : [Sym.b] ≠ shapeS1 1 0 := by decide
private theorem pin_33 : [Sym.b] ≠ shapeS3 0 0 := by decide

/-! ## Descent pins: each phase-analysis case replayed exactly -/

/-- PIN (S1 even, q = 1, j = 1): a^2 (bc)^1 reaches a^(j+q) = a^2 in
exactly q + (j+q) = 3 steps. -/
private theorem pin_34 : run (shapeS1 2 1) 3 = some (encode 2) := by decide

/-- PIN (S1 odd, q = 0, j = 1): a (bc)^1 reaches a^(3(j+q)+2) = a^5
in exactly q + 1 + (j+q) + 1 = 3 steps. -/
private theorem pin_35 : run (shapeS1 1 1) 3 = some (encode 5) := by decide

/-- PIN (S2, j = 1, i = 1): (bc)^1 a^1 reaches a^(i+j) = a^2 in
exactly j = 1 step. -/
private theorem pin_36 : run (shapeS2 1 1) 1 = some (encode 2) := by decide

/-- PIN (S3, j = 1, i = 1): c (bc)^1 a^1 reaches a^(i+3j+2) = a^6 in
exactly j + 1 = 2 steps. -/
private theorem pin_37 : run (shapeS3 1 1) 2 = some (encode 6) := by decide

/-- PIN (S3 exit, i = 2): c a^2 reaches a^(i+2) = a^4 in exactly 1
step. -/
private theorem pin_38 : run (shapeS3 0 2) 1 = some (encode 4) := by decide

/-! ## Reachability and termination pins -/

/-- PIN (reachability, n = 3): the run's configurations parse as
shapes -- a^1 (bc)^1 at step 1, c (bc)^1 = S3(1, 0) at step 2,
c a^3 = S3(0, 3) at step 3, a^5 at step 4. -/
private theorem pin_39 : run (encode 3) 1 = some (shapeS1 1 1) := by decide
private theorem pin_40 : run (encode 3) 2 = some (shapeS3 1 0) := by decide
private theorem pin_41 : run (encode 3) 3 = some (shapeS3 0 3) := by decide
private theorem pin_42 : run (encode 3) 4 = some (shapeS1 5 0) := by decide

/-- PIN (termination through a non-encoding word of R): S3(1, 1)
descends to a^6 in 2 steps, and halts at "a" at time
2 + 30 = 32 -- 30 is L17's seg-sum along the T-orbit
6, 3, 5, 8, 4, 2, 1 (segs 6, 4, 6, 8, 4, 2). -/
private theorem pin_43 : run (shapeS3 1 1) 32 = some (encode 1) := by decide
private theorem pin_44 : run (shapeS3 1 1) 33 = none := by decide
private theorem pin_45 : HaltsFrom (shapeS3 1 1) :=
  ⟨32, encode 1, by decide, by show List.length _ < 2; decide⟩

end Collatz.L18
