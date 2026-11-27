/-
Collatz/ModelsComputation/L5451_DeterministicCombCriterion/Statement.lean --
the statement of claim L5451 (a finite comb graph for deterministic
automatic relations).

Wiki claim: wiki/theory/models_computation/L5451_deterministic_comb_criterion.
Statement field: Let D be an epsilon-free partial DFA over paired symbols from
{0,1,pad}, recognizing a binary relation R on finite binary words
by synchronous convolution, with the shorter word padded on the right
and no (pad,pad) column. Form the finite reachable boundary graph
defined in _proof.md, with initial vertex (q0,*) and other vertices
(p,q) in Q x Q. A block uses nonempty binary alpha,beta with
|alpha| <= |beta|, simulates the four specified runs, merges the old
and new source states, and tests acceptance against the new word.
R has an infinite sequence of pairwise distinct words w_i satisfying
R(w_i,w_j) for every i<j iff this graph contains a directed cycle.
In particular, if R is irreflexive and transitive, R is well founded
iff this finite graph is acyclic. Both algebraic hypotheses are
required for this stated use as a well-foundedness test.

Rendering notes:

* The partial DFA is `PDFA Q` on a finite state type `Q : Type`
  (`[Fintype Q]` in the statement): initial state `init`, final set
  `final`, and a partial transition function `step : Q → Sym → Option Q`
  (`none` is a missing transition, which makes a run undefined). A paired
  symbol is `Sym = Option Bool × Option Bool`, a bit being `some b` and
  the padding symbol `none`. The type also contains `(none, none)`, but
  no word read in the statement ever carries that column: it is only the
  prose's "no (pad,pad) column" that is built into `conv` and `cols`.
* The run `δ(p, z)` of the proof is `PDFA.run`; the relation `R` the
  automaton recognizes is `PDFA.rel`, `rel x y` iff the run from `init` on
  the convolution `conv x y` (the shorter word padded on the right to the
  length of the longer) ends in a final state.
* `cols n x y` is the synchronous paired word of `x` and `y`, each padded
  on the right with `none` up to length `n`. The four runs of a block
  `(alpha, beta)` with `a = |alpha| <= b = |beta|` read
  `(beta, beta) = cols b beta beta`,
  `(alpha ⊥^(b-a), beta) = cols b alpha beta`,
  `(⊥^b, beta) = cols b [] beta` and `(⊥^a, alpha) = cols a [] alpha`;
  the last stops where `alpha` stops, with no extra `(⊥, ⊥)` columns.
* Vertices of the boundary graph are `Q × Option Q`: the initial vertex
  `(q0, *)` is `(init, none)` and an ordinary vertex `(p, q)` is
  `(p, some q)`. `Edge` is the prose's edge relation: out of the initial
  vertex every block whose two runs exist gives an edge to `(p', s')`;
  out of `(p, some q)` an edge needs all four runs, `s' = q'` and
  `t' ∈ F`, for at least one block. The statement's "reachable" is read as
  reachability from the initial vertex; "contains a directed cycle" is
  `HasCycle`, a vertex reachable from the initial vertex that lies on a
  cycle (`TransGen Edge v v`). Edges are defined mathematically; the finite
  product-automaton procedure that decides each edge in the proof is an
  algorithm, not an assertion of the statement field.
* "Infinite sequence of pairwise distinct words with `R(w_i, w_j)` for
  `i < j`" is `InfClique R` (an injective `w : ℕ → List Bool`).
* "R is well founded" is read as the proof reads it, the absence of an
  infinite `R`-path `x_0 R x_1 R x_2 ...`: `WellFounded (fun y x => R x y)`.
  "Irreflexive" and "transitive" are `RIrreflexive` and `RTransitive`
  (`∀ x, ¬ R x x` and `R x y → R y z → R x z`).
* "Both algebraic hypotheses are required" is rendered by the two
  separating automata the proof gives: a finite directed cycle relation
  (irreflexive, not transitive) and the singleton `{(1,1)}` (transitive,
  not irreflexive) each have an infinite `R`-path (so are not well
  founded) while their comb graph is acyclic (`guardsRequired`).
-/
import Mathlib

namespace Collatz.L5451

/-- A paired symbol: each coordinate is a bit (`some b`) or the right
padding symbol (`none`). -/
abbrev Sym : Type := Option Bool × Option Bool

/-- An epsilon-free partial DFA over paired symbols: a missing
transition (`none`) makes a run undefined. -/
structure PDFA (Q : Type) where
  init : Q
  final : Set Q
  step : Q → Sym → Option Q

/-- The partial run `δ(p, z)` from state `p` on a finite paired word. -/
def PDFA.run {Q : Type} (D : PDFA Q) : Q → List Sym → Option Q
  | p, [] => some p
  | p, a :: z => (D.step p a).bind fun p' => D.run p' z

/-- The bit word `x` padded on the right with `none` up to length `n`. -/
def pad (n : ℕ) (x : List Bool) : List (Option Bool) :=
  x.map some ++ List.replicate (n - x.length) none

/-- The synchronous paired word of `x` and `y`, each padded on the right
up to length `n`. -/
def cols (n : ℕ) (x y : List Bool) : List Sym :=
  List.zip (pad n x) (pad n y)

/-- The synchronous convolution of `x` and `y`: the shorter word padded
on the right to the length of the longer, so no `(pad, pad)` column. -/
def conv (x y : List Bool) : List Sym :=
  cols (max x.length y.length) x y

/-- The binary relation recognized by `D`: the run from the initial
state on the convolution ends in a final state. -/
def PDFA.rel {Q : Type} (D : PDFA Q) (x y : List Bool) : Prop :=
  ∃ t ∈ D.final, D.run D.init (conv x y) = some t

/-- The boundary graph's edge relation on `Q × Option Q`, the initial
vertex being `(init, none)`. An edge to `(p', s')` is a block `(α, β)`,
nonempty with `|α| ≤ |β|`, whose runs `p' = δ(p, (β,β))` and
`s' = δ(p, (α ⊥^(b-a), β))` exist; out of an ordinary vertex `(p, q)` it
also needs `q' = δ(q, (⊥^b, β))` with `s' = q'`, and
`t' = δ(q, (⊥^a, α)) ∈ F`. -/
def Edge {Q : Type} (D : PDFA Q) : Q × Option Q → Q × Option Q → Prop
  | (p, o), (p', o') =>
    ∃ s : Q, o' = some s ∧ ∃ α β : List Bool, α ≠ [] ∧ β ≠ [] ∧
      α.length ≤ β.length ∧
      D.run p (cols β.length β β) = some p' ∧
      D.run p (cols β.length α β) = some s ∧
      match o with
      | none => p = D.init
      | some q =>
        D.run q (cols β.length [] β) = some s ∧
          ∃ t ∈ D.final, D.run q (cols α.length [] α) = some t

/-- The boundary graph contains a directed cycle: a vertex reachable
from the initial vertex lies on a cycle. -/
def HasCycle {Q : Type} (D : PDFA Q) : Prop :=
  ∃ v, Relation.ReflTransGen (Edge D) (D.init, none) v ∧ Relation.TransGen (Edge D) v v

/-- An infinite sequence of pairwise distinct words with `R(w_i, w_j)`
for every `i < j`. -/
def InfClique (R : List Bool → List Bool → Prop) : Prop :=
  ∃ w : ℕ → List Bool, Function.Injective w ∧ ∀ i j, i < j → R (w i) (w j)

/-- `R` is irreflexive. -/
def RIrreflexive (R : List Bool → List Bool → Prop) : Prop :=
  ∀ x, ¬ R x x

/-- `R` is transitive. -/
def RTransitive (R : List Bool → List Bool → Prop) : Prop :=
  ∀ x y z, R x y → R y z → R x z

/-- `R` is well founded: it has no infinite path `x_0 R x_1 R x_2 ...`. -/
def PathWellFounded (R : List Bool → List Bool → Prop) : Prop :=
  WellFounded fun y x => R x y

/-- The first assertion: an infinite clique of distinct words exists iff
the boundary graph has a directed cycle. -/
def combCriterion : Prop :=
  ∀ (Q : Type) [Fintype Q] (D : PDFA Q), InfClique D.rel ↔ HasCycle D

/-- For an irreflexive transitive relation, well-foundedness is acyclicity
of the boundary graph. -/
def wellFoundedTest : Prop :=
  ∀ (Q : Type) [Fintype Q] (D : PDFA Q),
    RIrreflexive D.rel → RTransitive D.rel → (PathWellFounded D.rel ↔ ¬ HasCycle D)

/-- Both guards are required: an irreflexive non-transitive relation and
a transitive non-irreflexive one, each with an infinite path (not well
founded) but an acyclic boundary graph. -/
def guardsRequired : Prop :=
  (∃ (Q : Type) (_ : Fintype Q) (D : PDFA Q),
      RIrreflexive D.rel ∧ ¬ RTransitive D.rel ∧ ¬ PathWellFounded D.rel ∧ ¬ HasCycle D) ∧
    (∃ (Q : Type) (_ : Fintype Q) (D : PDFA Q),
      RTransitive D.rel ∧ ¬ RIrreflexive D.rel ∧ ¬ PathWellFounded D.rel ∧ ¬ HasCycle D)

/-- The full claim: the infinite-clique criterion, its well-foundedness
form for irreflexive transitive relations, and the necessity of both
guards. -/
def statement : Prop :=
  combCriterion ∧ wellFoundedTest ∧ guardsRequired

end Collatz.L5451
