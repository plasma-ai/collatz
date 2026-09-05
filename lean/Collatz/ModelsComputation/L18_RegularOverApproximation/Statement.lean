/-
Collatz/ModelsComputation/L18_RegularOverApproximation/Statement.lean --
the statement of claim L18 (regular over-approximation), whole
statement.

Wiki claim: collatz/theory/models_computation/L18_regular_over_approximation.
R = a*(bc)* U (bc)*a* U c(bc)*a* contains every encoding a^n and is
closed under the tag step of De Mol's system D, so every
configuration reachable from an encoding lies in R; the induced
parameter dynamics is an explicit three-shape counter system with an
exact halted set; and termination of D on all of R is equivalent to
termination on the encodings alone -- exactly the conjecture. Nine
named parts:

* `encodingsInR` -- clause (alpha): a^n is in R for every n >= 0.
* `stepClosure` -- clause (beta), closure: a word of R of length >= 2
  steps to a word of R.
* `reachableInR` -- clause (beta), consequence: every configuration
  reachable from any a^n lies in R.
* `canonicalShapes` -- clause (gamma), canonicalization: the pure
  overlaps S1(i, 0) = a^i and S2(j, 0) = (bc)^j.
* `parameterTable` -- clause (gamma), the table: the five stepping
  rows as exact `tagStep` identities on the shapes, interleaved with
  the card's halted rows (S1(1, 0) = "a", S3(0, 0) = "c", the empty
  word) in the card's order.
* `haltedExactly` -- clause (gamma), tail: the halted words of R are
  exactly the empty word, "a", and "c"; "b" is not in R.
* `descentCounts` -- clause (delta), exact counts: from each stepping
  shape the run reaches a pure-a word in the exact step count of the
  card's phase analysis.
* `pureAReach` -- clause (delta), summary: from ANY word of R the run
  halts or reaches a pure-a word a^k (k >= 1).
* `terminationEquiv` -- clause (delta), conclusion: D terminates on
  all of R iff D terminates on all encodings iff every T-orbit
  reaches 1.

Rendering notes (Fidelity.lean pins these):

* The machine is L17's rendered machine, imported unchanged -- the
  card's "Conventions as in L17" is literal reuse of `Collatz.L17`'s
  `tagStep` / `run` / `encode` / `bcRep` / `Halted` / `PureA` /
  `HaltsFrom`; T is Core's `collatzT`.
* R is rendered by its three shapes: `InR w` says w IS one of
  S1(i, j) = a^i (bc)^j, S2(j, i) = (bc)^j a^i,
  S3(j, i) = c (bc)^j a^i -- the card's three concatenation languages,
  with the union as a disjunction and the Kleene stars as the
  existentially quantified repetition parameters. The rendered
  disjunction is overlap-tolerant on the pure words; the card's
  canonicalization of those overlaps is the `canonicalShapes` part.
* The card's table side conditions are hypotheses (2 <= i, 1 <= j,
  1 <= i); the successor parameters use truncated subtraction
  (i - 2, j - 1) under those hypotheses -- exactly the card's values.
* "In an exactly predictable number of steps from the canonical
  parameters" is `descentCounts`: one run equation per case of the
  card's phase analysis, with the card's exact counts (q + (j+q);
  q + 1 + (j+q) + 1; j; j + 1; 1). The case S1(2q+1, j) with
  j + q = 0 is the halted word "a" of the table, not a descent.
* "D terminates on all of R" is `∀ w, InR w → HaltsFrom w`;
  "terminates on all encodings" and "every T-orbit reaches 1"
  quantify over n >= 1 as in L17.
-/
import Collatz.ModelsComputation.L17_TagSystemEquivalence.Statement

namespace Collatz.L18

open L17 (Sym Word tagStep run encode bcRep Halted PureA HaltsFrom)

/-! ## The three shapes and the language R -/

/-- Shape S1(i, j) = a^i (bc)^j. -/
def shapeS1 (i j : ℕ) : Word :=
  encode i ++ bcRep j

/-- Shape S2(j, i) = (bc)^j a^i. -/
def shapeS2 (j i : ℕ) : Word :=
  bcRep j ++ encode i

/-- Shape S3(j, i) = c (bc)^j a^i. -/
def shapeS3 (j i : ℕ) : Word :=
  Sym.c :: (bcRep j ++ encode i)

/-- Membership in R = a*(bc)* U (bc)*a* U c(bc)*a*: w is one of the
three shapes. -/
def InR (w : Word) : Prop :=
  (∃ i j : ℕ, w = shapeS1 i j) ∨ (∃ j i : ℕ, w = shapeS2 j i) ∨
    (∃ j i : ℕ, w = shapeS3 j i)

/-! ## The statement parts -/

/-- **Part 1 (clause (alpha)).** a^n is in R for every n >= 0. -/
def encodingsInR : Prop :=
  ∀ n : ℕ, InR (encode n)

/-- **Part 2 (clause (beta), closure).** R is closed under the tag
step of D: a word of R of length >= 2 steps to a word of R. -/
def stepClosure : Prop :=
  ∀ w : Word, InR w → 2 ≤ w.length →
    ∃ w' : Word, tagStep w = some w' ∧ InR w'

/-- **Part 3 (clause (beta), consequence).** Every configuration
reachable from any a^n lies in R. -/
def reachableInR : Prop :=
  ∀ (n t : ℕ) (v : Word), run (encode n) t = some v → InR v

/-- **Part 4 (clause (gamma), canonicalization).** The pure words are
the shape overlaps: S1(i, 0) = a^i and S2(j, 0) = (bc)^j. -/
def canonicalShapes : Prop :=
  (∀ i : ℕ, shapeS1 i 0 = encode i) ∧ (∀ j : ℕ, shapeS2 j 0 = bcRep j)

/-- **Part 5 (clause (gamma), the table).** The tag step acts on the
canonical parameters by the card's five rows, with the card's halted
rows in place: S1(i, j) with i >= 2 goes to S1(i-2, j+1); S1(1, j)
with j >= 1 goes to S3(j, 0); S1(1, 0) = "a" is halted; S2(j, i) with
j >= 1 goes to S2(j-1, i+1); S3(j, i) with j >= 1 goes to
S3(j-1, i+3); S3(0, i) with i >= 1 goes to S1(i+2, 0); S3(0, 0) = "c"
is halted; the empty word is halted. -/
def parameterTable : Prop :=
  (∀ i j : ℕ, 2 ≤ i →
    tagStep (shapeS1 i j) = some (shapeS1 (i - 2) (j + 1))) ∧
  (∀ j : ℕ, 1 ≤ j → tagStep (shapeS1 1 j) = some (shapeS3 j 0)) ∧
  Halted (shapeS1 1 0) ∧
  (∀ j i : ℕ, 1 ≤ j →
    tagStep (shapeS2 j i) = some (shapeS2 (j - 1) (i + 1))) ∧
  (∀ j i : ℕ, 1 ≤ j →
    tagStep (shapeS3 j i) = some (shapeS3 (j - 1) (i + 3))) ∧
  (∀ i : ℕ, 1 ≤ i → tagStep (shapeS3 0 i) = some (shapeS1 (i + 2) 0)) ∧
  Halted (shapeS3 0 0) ∧ Halted ([] : Word)

/-- **Part 6 (clause (gamma), tail).** The halted words of R are
exactly the empty word, "a", and "c"; "b" is not in R. -/
def haltedExactly : Prop :=
  (∀ w : Word,
    (InR w ∧ Halted w) ↔ (w = [] ∨ w = [Sym.a] ∨ w = [Sym.c])) ∧
  ¬ InR [Sym.b]

/-- **Part 7 (clause (delta), exact counts).** From each stepping
shape the run reaches a pure-a word in the exact step count of the
card's phase analysis: S1(2q, j) with q >= 1 reaches a^(j+q) in
q + (j+q) steps; S1(2q+1, j) with j+q >= 1 reaches a^(3(j+q)+2) in
q + 1 + (j+q) + 1 steps; S2(j, i) with j >= 1 reaches a^(i+j) in j
steps; S3(j, i) with j >= 1 reaches a^(i+3j+2) in j + 1 steps;
S3(0, i) with i >= 1 reaches a^(i+2) in 1 step. -/
def descentCounts : Prop :=
  (∀ q j : ℕ, 1 ≤ q →
    run (shapeS1 (2 * q) j) (q + (j + q)) = some (encode (j + q))) ∧
  (∀ q j : ℕ, 1 ≤ j + q →
    run (shapeS1 (2 * q + 1) j) (q + 1 + (j + q) + 1) =
      some (encode (3 * (j + q) + 2))) ∧
  (∀ j i : ℕ, 1 ≤ j → run (shapeS2 j i) j = some (encode (i + j))) ∧
  (∀ j i : ℕ, 1 ≤ j →
    run (shapeS3 j i) (j + 1) = some (encode (i + 3 * j + 2))) ∧
  (∀ i : ℕ, 1 ≤ i → run (shapeS3 0 i) 1 = some (encode (i + 2)))

/-- **Part 8 (clause (delta), summary).** The run of D from ANY word
of R either halts or reaches a pure-a word a^k (k >= 1) within
finitely many steps. -/
def pureAReach : Prop :=
  ∀ w : Word, InR w →
    HaltsFrom w ∨ ∃ (t : ℕ) (v : Word), run w t = some v ∧ PureA v

/-- **Part 9 (clause (delta), conclusion).** D terminates on all of R
iff D terminates on all encodings a^n iff every T-orbit reaches 1. -/
def terminationEquiv : Prop :=
  ((∀ w : Word, InR w → HaltsFrom w) ↔
    (∀ n : ℕ, 1 ≤ n → HaltsFrom (encode n))) ∧
  ((∀ n : ℕ, 1 ≤ n → HaltsFrom (encode n)) ↔
    (∀ n : ℕ, 1 ≤ n → ReachesOne collatzT n))

/-- **L18 (regular over-approximation, whole statement).** R contains
every encoding and is step-closed (so everything reachable from an
encoding lies in R), the tag step acts on the three shapes by the
card's parameter table with its exact halted set, and the run from
any word of R halts or descends to a pure-a word in the exact
predicted step counts -- so termination on all of R is termination on
the encodings, i.e. exactly the conjecture. -/
def statement : Prop :=
  encodingsInR ∧ stepClosure ∧ reachableInR ∧ canonicalShapes ∧
    parameterTable ∧ haltedExactly ∧ descentCounts ∧ pureAReach ∧
    terminationEquiv

end Collatz.L18
