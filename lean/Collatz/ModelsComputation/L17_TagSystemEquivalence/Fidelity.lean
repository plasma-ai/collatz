/-
Collatz/ModelsComputation/L17_TagSystemEquivalence/Fidelity.lean --
statement-fidelity suite for claim L17 (tag system equivalence, whole
statement).

The package renders the card's whole statement: the Conventions
sentence as the certified `stepLaw` part over the concrete machine,
clauses (i)-(iv) as `evenSegment` / `oddSegment` / `composition` /
`charterBridge`, and the Corollary as `haltIffCharter`. The pins
below:

* transcribe each part def raw (restatement pins, `Iff.rfl`);
* pin the machine data against the card: the production table, the
  halting convention on concrete short words, the a^n encoding;
* replay concrete runs against the card's inventories and counts --
  one even segment (T(2) = 1 in 2 steps), one odd segment (T(3) = 5
  in 4 steps) including the pivot word c (bc)^1 at step m+1 and an
  a-phase word, one full composition (n = 3: r = 5, total step count
  seg-sum 24, halting word a^1, `none` at 25), and the two orbit
  conventions on n = 7 (T reaches 1 in 11 iterates, C in 16);
* witness non-vacuity of `PureA` on both sides;
* document junk values.

The literals are prechecked by an independent raw simulator (exact
integer arithmetic, list words) before being stated here; a wrong
step count, word, or orbit length dies at `decide`.

Junk values documented (none load-bearing):

* `seg 0 = 0` and `seg 1 = 2`: the statement reads `seg` only at
  orbit values >= 2 (`orbitSteps` sums it along prefixes j < r, on
  which the orbit is >= 2 by minimality of r; the infinite branch
  never mentions `orbitSteps`).
* `encode 0 = []`: `PureA` excludes it (p >= 1), and the empty word
  never occurs in a run from a^n, n >= 1.
* `run w t = none` for t past the halt encodes "the run has already
  halted"; the halting time itself carries `some` (the halting word),
  matching the card's "total step count".
-/
import Collatz.ModelsComputation.L17_TagSystemEquivalence.Proof

namespace Collatz.L17

/-! ## Restatement pins: the part defs say what the card says -/

/-- RESTATEMENT PIN (conventions): halted iff length < 2, one step =
delete two + append the head's production, table P(a) = bc, P(b) = a,
P(c) = aaa -- transcribed raw. -/
private theorem pin_1 : stepLaw ↔
    (∀ v : Word, v.length < 2 → tagStep v = none) ∧
    (∀ (s t : Sym) (w : Word),
      tagStep (s :: t :: w) = some (w ++ production s)) ∧
    production .a = [.b, .c] ∧ production .b = [.a] ∧
    production .c = [.a, .a, .a] :=
  Iff.rfl

/-- RESTATEMENT PIN (clause (i)): the even inventory, arrival at
a^(T(n)) at step n = 2m, and the side conditions -- transcribed
raw. -/
private theorem pin_2 : evenSegment ↔
    ∀ m : ℕ, 1 ≤ m →
      (∀ k, k ≤ m →
        run (encode (2 * m)) k = some (encode (2 * m - 2 * k) ++ bcRep k)) ∧
      (∀ k, k ≤ m →
        run (encode (2 * m)) (m + k) = some (bcRep (m - k) ++ encode k)) ∧
      run (encode (2 * m)) (2 * m) = some (encode (collatzT (2 * m))) ∧
      (∀ j, 0 < j → j < 2 * m →
        ∃ v : Word, run (encode (2 * m)) j = some v ∧ ¬ Halted v ∧ ¬ PureA v) :=
  Iff.rfl

/-- RESTATEMENT PIN (clause (ii)): the odd inventory through the
pivot, arrival at a^(T(n)) at step n+1, and the side conditions --
transcribed raw. -/
private theorem pin_3 : oddSegment ↔
    ∀ m : ℕ, 1 ≤ m →
      (∀ k, k ≤ m →
        run (encode (2 * m + 1)) k =
          some (encode (2 * m + 1 - 2 * k) ++ bcRep k)) ∧
      run (encode (2 * m + 1)) (m + 1) = some (.c :: bcRep m) ∧
      (∀ k, k ≤ m →
        run (encode (2 * m + 1)) (m + 1 + k) =
          some (.c :: (bcRep (m - k) ++ encode (3 * k)))) ∧
      run (encode (2 * m + 1)) (2 * m + 2) =
        some (encode (collatzT (2 * m + 1))) ∧
      (∀ j, 0 < j → j < 2 * m + 2 →
        ∃ v : Word, run (encode (2 * m + 1)) j = some v ∧ ¬ Halted v ∧
          ¬ PureA v) :=
  Iff.rfl

/-- RESTATEMENT PIN (clause (iii)): halt iff the T-orbit reaches 1,
checkpoint inventory at the seg-sum boundary times for minimal r,
halting word a^1 with the run over strictly after, pure-a exactness,
and the infinite branch -- transcribed raw. -/
private theorem pin_4 : composition ↔
    ∀ n : ℕ, 1 ≤ n →
      (HaltsFrom (encode n) ↔ ReachesOne collatzT n) ∧
      (∀ r : ℕ, collatzT^[r] n = 1 → (∀ j, j < r → collatzT^[j] n ≠ 1) →
        (∀ j, j ≤ r →
          run (encode n) (orbitSteps n j) =
            some (encode (collatzT^[j] n))) ∧
        run (encode n) (orbitSteps n r) = some (encode 1) ∧
        (∀ t, orbitSteps n r < t → run (encode n) t = none) ∧
        (∀ (t : ℕ) (v : Word), run (encode n) t = some v → PureA v →
          ∃ j : ℕ, j ≤ r ∧ t = orbitSteps n j ∧
            v = encode (collatzT^[j] n))) ∧
      ((∀ j : ℕ, collatzT^[j] n ≠ 1) →
        ∀ t : ℕ, ∃ v : Word, run (encode n) t = some v) :=
  Iff.rfl

/-- RESTATEMENT PIN (clause (iv)): 1 in the T-orbit iff 1 in the
C-orbit, over Core's `ReachesOne` -- transcribed raw. -/
private theorem pin_5 : charterBridge ↔
    ∀ n : ℕ, 1 ≤ n → (ReachesOne collatzT n ↔ ReachesOne collatzC n) :=
  Iff.rfl

/-- RESTATEMENT PIN (Corollary): D halts from a^n iff the charter
orbit reaches 1 -- transcribed raw. -/
private theorem pin_6 : haltIffCharter ↔
    ∀ n : ℕ, 1 ≤ n → (HaltsFrom (encode n) ↔ ReachesOne collatzC n) :=
  Iff.rfl

/-! ## Machine-data pins: the rendered machine is the card's D -/

/-- PIN: the production table, entry by entry. -/
private theorem pin_7 : production .a = [.b, .c] := rfl
private theorem pin_8 : production .b = [.a] := rfl
private theorem pin_9 : production .c = [.a, .a, .a] := rfl

/-- PIN: the halting convention on concrete words -- the empty word
and every one-letter word are halted, two-letter words are not. -/
private theorem pin_10 : tagStep [] = none := rfl
private theorem pin_11 : tagStep [.a] = none := rfl
private theorem pin_12 : tagStep [.b] = none := rfl
private theorem pin_13 : tagStep [.c] = none := rfl
private theorem pin_14 : tagStep [.a, .a] = some [.b, .c] := rfl

/-- PIN: one step reads the head, deletes TWO symbols, appends the
head's production at the tail -- on a word whose first two symbols
differ (the pivot situation of clause (ii)). -/
private theorem pin_15 : tagStep [.a, .b, .c] = some [.c, .b, .c] := rfl

/-- PIN: the encoding is a^n. -/
private theorem pin_16 : encode 1 = [.a] := rfl
private theorem pin_17 : encode 3 = [.a, .a, .a] := rfl
private theorem pin_18 : (encode 5).length = 5 := by decide

/-- PIN: (bc)^k. -/
private theorem pin_19 : bcRep 2 = [.b, .c, .b, .c] := rfl

/-! ## Concrete-run pins: the card's inventories and counts replayed -/

/-- PIN (even segment, n = 2 = 2m, m = 1): T(2) = 1 reached in
exactly n = 2 steps. -/
private theorem pin_20 : run (encode 2) 2 = some (encode 1) := by decide
private theorem pin_21 : collatzT 2 = 1 := by decide

/-- PIN (odd segment, n = 3 = 2m+1, m = 1): the a-phase word
a^1 (bc)^1 at step 1, the pivot word c (bc)^1 at step m+1 = 2, and
arrival at a^(T(3)) = a^5 in exactly n+1 = 4 steps. -/
private theorem pin_22 : run (encode 3) 1 = some [.a, .b, .c] := by decide
private theorem pin_23 : run (encode 3) 2 = some [.c, .b, .c] := by decide
private theorem pin_24 : run (encode 3) 4 = some (encode 5) := by decide
private theorem pin_25 : collatzT 3 = 5 := by decide

/-- PIN (a-phase inventory shape, n = 4): a^2 (bc)^1 after one
step. -/
private theorem pin_26 : run (encode 4) 1 = some (encode 2 ++ bcRep 1) := by decide

/-- PIN (composition, n = 3): the T-orbit is 3, 5, 8, 4, 2, 1 --
r = 5 -- the boundary times are the seg-sums (seg: 4, 6, 8, 4, 2;
total 24), the halting word is a^1 at time 24, and the run is over
at 25. -/
private theorem pin_27 : collatzT^[5] 3 = 1 := by decide
private theorem pin_28 : orbitSteps 3 5 = 24 := by decide
private theorem pin_29 : seg 3 = 4 ∧ seg 5 = 6 ∧ seg 8 = 8 ∧ seg 4 = 4 ∧ seg 2 = 2 := by
  decide
private theorem pin_30 : run (encode 3) 24 = some (encode 1) := by decide
private theorem pin_31 : run (encode 3) 25 = none := by decide

/-- PIN (halting witness): `HaltsFrom` holds at a^3 through the
time-24 configuration. -/
private theorem pin_32 : HaltsFrom (encode 3) :=
  ⟨24, encode 1, by decide, by show (encode 1).length < 2; decide⟩

/-- PIN (the two orbit conventions diverge in step counts but agree
on reaching 1): from n = 7 the shortcut orbit reaches 1 in 11
iterates, the charter orbit in 16 -- clause (iv)'s content in
miniature. -/
private theorem pin_33 : collatzT^[11] 7 = 1 := by decide
private theorem pin_34 : collatzC^[16] 7 = 1 := by decide

/-- PIN (the maps at odd/even sample points, against Core). -/
private theorem pin_35 : collatzT 7 = 11 := by decide
private theorem pin_36 : collatzC 7 = 22 := by decide
private theorem pin_37 : collatzC 22 = 11 := by decide

/-! ## Vocabulary pins: non-vacuity on both sides -/

/-- PIN: `Halted` holds exactly below length 2. -/
private theorem pin_38 : Halted (encode 1) := by show (encode 1).length < 2; decide
private theorem pin_39 : ¬ Halted (encode 2) := by
  show ¬ (encode 2).length < 2; decide

/-- PIN: `PureA` holds on a^5 and fails on a word containing b. -/
private theorem pin_40 : PureA (encode 5) := ⟨5, by omega, rfl⟩
private theorem pin_41 : ¬ PureA [.a, .b] := not_pureA_of_mem_b (by simp)

/-! ## Junk-value pins (documented above) -/

private theorem pin_42 : seg 0 = 0 := by decide
private theorem pin_43 : seg 1 = 2 := by decide
private theorem pin_44 : encode 0 = [] := rfl

end Collatz.L17
