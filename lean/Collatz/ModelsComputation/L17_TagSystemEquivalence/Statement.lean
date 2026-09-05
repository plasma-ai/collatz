/-
Collatz/ModelsComputation/L17_TagSystemEquivalence/Statement.lean --
the statement of claim L17 (tag system equivalence), whole statement.

Wiki claim: collatz/theory/models_computation/L17_tag_system_equivalence.
De Mol's 2-tag system D (P(a) = bc, P(b) = a, P(c) = aaa) run from a^n
computes the shortcut map T segment-by-segment -- exact word
inventories, n steps per even segment, n+1 per odd, halt word "a" --
and halts iff the T-orbit (equivalently the charter C-orbit) of n
reaches 1. Six named parts:

* `stepLaw` -- the card's Conventions sentence, certified against the
  rendered machine: a word of length < 2 is halted (`tagStep` returns
  `none`), one step on `s :: t :: w` deletes the first two symbols and
  appends `production s` at the tail, and the production table is
  exactly P(a) = bc, P(b) = a, P(c) = aaa.
* `evenSegment` -- clause (i): for even n = 2m >= 2 the run reaches
  a^(T(n)) = a^m at step n, the word after k steps is
  a^(n-2k) (bc)^k (0 <= k <= m) and (bc)^(m-k) a^k at step m+k
  (0 <= k <= m), and no halt and no pure-a word occurs strictly
  inside the segment.
* `oddSegment` -- clause (ii): for odd n = 2m+1 >= 3 the run reaches
  a^(T(n)) = a^(3m+2) at step n+1, through a^(n-2k) (bc)^k
  (0 <= k <= m), then c (bc)^m at step m+1, then c (bc)^(m-k) a^(3k)
  at step m+1+k (0 <= k <= m), same side conditions.
* `composition` -- clause (iii): for n >= 1 with orbit
  n_j = T^[j](n), the run from a^n halts iff some n_j = 1; for
  minimal such r the pure-a words visited are exactly the
  checkpoints a^(n_j) at the boundary times S_j = sum of seg(n_i)
  (i < j), the halting word is a^1 (= "a") at time S_r with the run
  `none` strictly after (total step count = S_r), and when no
  n_j = 1 the run is defined at every time (infinite).
* `charterBridge` -- clause (iv): 1 is in the T-orbit of n iff 1 is
  in the C-orbit of n (Core's `ReachesOne` on `collatzT`/`collatzC`).
* `haltIffCharter` -- the Corollary: D halts from a^n iff the charter
  orbit of n reaches 1.

Rendering notes (Fidelity.lean pins these):

* The machine is rendered concretely: `Sym` is the three-letter
  alphabet, `production` the pinned table, `tagStep` the
  delete-two-append-production step returning `none` exactly on
  halted words (length < 2), `run w t` the t-step iterate in
  `Option Word` (`none` = the run has already halted strictly
  earlier). `encode n = List.replicate n .a` is the card's a^n;
  `bcRep k` is (bc)^k.
* T and C are Core's `collatzT` and `collatzC` -- the card's shortcut
  and charter maps; `seg` is the card's segment-length function
  (seg(v) = v for even v, v+1 for odd), read by the statement only at
  orbit values >= 2 (junk values documented in Fidelity.lean).
* "Reaches a^(T(n)) in exactly n steps" is rendered as arrival at
  step n plus the side conditions (no halt and no pure-a word
  strictly inside), which together force first arrival; "the pure-a
  words visited are exactly a^(n_0), ..., a^(n_r) in order" is the
  checkpoint list (every S_j carries a^(n_j)) plus the exactness part
  (every pure-a configuration sits at some S_j); "total step count
  sum of seg(n_j)" is arrival at S_r with `none` strictly after.
* `PureA v` quantifies over exponents p >= 1 (the card's pure-a words
  a^p all have p >= 1; the empty word never occurs in a run from a^n,
  n >= 1).
-/
import Collatz.Core
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.List.Basic

namespace Collatz.L17

/-! ## The machine: alphabet, production table, tag step, run -/

/-- The three-letter alphabet Sigma = {a, b, c} of the card's 2-tag
system D. -/
inductive Sym : Type
  | a
  | b
  | c
deriving DecidableEq

/-- Words of D. -/
abbrev Word : Type := List Sym

/-- The card's production table: P(a) = bc, P(b) = a, P(c) = aaa. -/
def production : Sym → Word
  | .a => [.b, .c]
  | .b => [.a]
  | .c => [.a, .a, .a]

/-- One step of D under the card's convention: a word of length < 2
is halted (no step, `none`); otherwise delete the first two symbols
and append the head symbol's production at the tail. -/
def tagStep : Word → Option Word
  | s :: _ :: w => some (w ++ production s)
  | _ => none

/-- The run of D: `run w t` is the configuration after `t` steps from
`w`, `none` once the run has halted strictly earlier. -/
def run (w : Word) : ℕ → Option Word
  | 0 => some w
  | t + 1 => (run w t).bind tagStep

/-- The card's encoding: the integer `n >= 1` is the word a^n. -/
def encode (n : ℕ) : Word :=
  List.replicate n .a

/-- The block (bc)^k of the card's inventories. -/
def bcRep : ℕ → Word
  | 0 => []
  | k + 1 => .b :: .c :: bcRep k

/-- A halted configuration: length < 2 (the card's halting
convention). -/
def Halted (v : Word) : Prop :=
  v.length < 2

/-- A pure-a word a^p, p >= 1 -- the checkpoint shape of clause
(iii). -/
def PureA (v : Word) : Prop :=
  ∃ p : ℕ, 1 ≤ p ∧ v = encode p

/-- The run of D from `w` halts: some configuration of the run is
halted. -/
def HaltsFrom (w : Word) : Prop :=
  ∃ (t : ℕ) (v : Word), run w t = some v ∧ Halted v

/-! ## Segment lengths and boundary times -/

/-- The card's `seg`: seg(v) = v for even v, v + 1 for odd v -- the
exact step count of the segment from a^v (read by the statement only
at orbit values >= 2). -/
def seg (v : ℕ) : ℕ :=
  if v % 2 = 0 then v else v + 1

/-- The segment-boundary time S_j = sum of seg(n_i) over i < j along
the `collatzT`-orbit of `n` -- clause (iii)'s checkpoint times. -/
def orbitSteps (n j : ℕ) : ℕ :=
  ∑ i ∈ Finset.range j, seg (collatzT^[i] n)

/-! ## The statement parts -/

/-- **Part 1 (conventions).** The rendered machine obeys the card's
Conventions sentence: halted means length < 2 (`tagStep` = `none`
there), one step on `s :: t :: w` is delete-two-append-`production s`,
and the production table is P(a) = bc, P(b) = a, P(c) = aaa. -/
def stepLaw : Prop :=
  (∀ v : Word, v.length < 2 → tagStep v = none) ∧
  (∀ (s t : Sym) (w : Word), tagStep (s :: t :: w) = some (w ++ production s)) ∧
  production .a = [.b, .c] ∧ production .b = [.a] ∧ production .c = [.a, .a, .a]

/-- **Part 2 (clause (i), even segments).** For even n = 2m >= 2: the
word after k steps is a^(n-2k) (bc)^k for 0 <= k <= m and
(bc)^(m-k) a^k at step m+k for 0 <= k <= m; the run reaches
a^(T(n)) = a^m at step n = 2m; no halt and no pure-a word strictly
inside the segment. -/
def evenSegment : Prop :=
  ∀ m : ℕ, 1 ≤ m →
    (∀ k, k ≤ m →
      run (encode (2 * m)) k = some (encode (2 * m - 2 * k) ++ bcRep k)) ∧
    (∀ k, k ≤ m →
      run (encode (2 * m)) (m + k) = some (bcRep (m - k) ++ encode k)) ∧
    run (encode (2 * m)) (2 * m) = some (encode (collatzT (2 * m))) ∧
    (∀ j, 0 < j → j < 2 * m →
      ∃ v : Word, run (encode (2 * m)) j = some v ∧ ¬ Halted v ∧ ¬ PureA v)

/-- **Part 3 (clause (ii), odd segments).** For odd n = 2m+1 >= 3:
the word after k steps is a^(n-2k) (bc)^k for 0 <= k <= m, then
c (bc)^m at step m+1, then c (bc)^(m-k) a^(3k) at step m+1+k for
0 <= k <= m; the run reaches a^(T(n)) = a^(3m+2) at step n+1 = 2m+2;
no halt and no pure-a word strictly inside the segment. -/
def oddSegment : Prop :=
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
      ∃ v : Word, run (encode (2 * m + 1)) j = some v ∧ ¬ Halted v ∧ ¬ PureA v)

/-- **Part 4 (clause (iii), composition).** For every n >= 1 with
orbit n_j = T^[j](n) and boundary times S_j = `orbitSteps n j`: the
run of D from a^n halts iff some n_j = 1; for r with n_r = 1 minimal,
the checkpoints a^(n_j) sit at the times S_j (j <= r), the halting
word is a^1 at time S_r with the run `none` strictly after (total
step count S_r = sum of seg(n_j), j < r), and every pure-a
configuration of the run is one of these checkpoints; when no
n_j = 1 the run is defined at every time. -/
def composition : Prop :=
  ∀ n : ℕ, 1 ≤ n →
    (HaltsFrom (encode n) ↔ ReachesOne collatzT n) ∧
    (∀ r : ℕ, collatzT^[r] n = 1 → (∀ j, j < r → collatzT^[j] n ≠ 1) →
      (∀ j, j ≤ r →
        run (encode n) (orbitSteps n j) = some (encode (collatzT^[j] n))) ∧
      run (encode n) (orbitSteps n r) = some (encode 1) ∧
      (∀ t, orbitSteps n r < t → run (encode n) t = none) ∧
      (∀ (t : ℕ) (v : Word), run (encode n) t = some v → PureA v →
        ∃ j : ℕ, j ≤ r ∧ t = orbitSteps n j ∧
          v = encode (collatzT^[j] n))) ∧
    ((∀ j : ℕ, collatzT^[j] n ≠ 1) →
      ∀ t : ℕ, ∃ v : Word, run (encode n) t = some v)

/-- **Part 5 (clause (iv), charter bridge).** For every n >= 1: 1 is
in the `collatzT`-orbit of n iff 1 is in the `collatzC`-orbit of n. -/
def charterBridge : Prop :=
  ∀ n : ℕ, 1 ≤ n → (ReachesOne collatzT n ↔ ReachesOne collatzC n)

/-- **Part 6 (Corollary).** D halts from a^n iff the charter orbit of
n reaches 1. -/
def haltIffCharter : Prop :=
  ∀ n : ℕ, 1 ≤ n → (HaltsFrom (encode n) ↔ ReachesOne collatzC n)

/-- **L17 (tag system equivalence, whole statement).** De Mol's 2-tag
system D computes the shortcut map T segment-by-segment with the
card's exact word inventories, step counts, and side conditions, and
halts from a^n iff the T-orbit -- equivalently the charter C-orbit --
of n reaches 1. -/
def statement : Prop :=
  stepLaw ∧ evenSegment ∧ oddSegment ∧ composition ∧ charterBridge ∧
    haltIffCharter

end Collatz.L17
