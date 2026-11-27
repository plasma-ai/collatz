/-
Collatz/ModelsComputation/L1200_GuardedMod8RewritingEquivalence/Statement.lean
-- the statement of claim L1200 (guarded mod-8 rewriting equivalence).

Wiki claim: wiki/theory/models_computation/guarded_mod8/L1200_guarded_mod8_rewriting_equivalence.
Statement field: Let T(n)=n/2 for even positive n and T(n)=(3n+1)/2 for odd positive n.
Let T7 have A={f0->0f,f1->0t,f2->1f,t0->1t,t1->2f,t2->2t},
B={L0->Lt,L1->Lff,L2->Lft}, and
D={fR->R,fftR->0tfR,fttR->1ftR,tftR->2ffR}.
Then T7 terminates on all finite strings if and only if every positive
T-trajectory that never reaches 1 contains an integer congruent to 7 modulo 8.
The same equivalence holds for prefix labelling modulo 16, with L resetting
the semantic residue to 1 and R to 0; this labelled system has 163 rules
and 97 symbols. Each remainder obtained by deleting all B or all D rules
terminates on all strings, before or after labelling.
[map: shortcut T; numerals: finite strings with left marker L=1]

Rendering notes:

* T is `collatzT`; a positive T-trajectory is the orbit `collatzT^[k] n`
  of `n > 0`, "never reaches 1" is `∀ k, collatzT^[k] n ≠ 1`, and
  "contains an integer congruent to 7 modulo 8" is
  `∃ k, collatzT^[k] n % 8 = 7` (`conjecture`).
* The letters of T7 are the inductive `Sym`: binary digits `f t`,
  ternary digits `d0 d1 d2` (the prose's `0 1 2`) and the markers
  `L R`. A rule is a pair (lhs, rhs) of words; `Step S u v` rewrites
  one occurrence of a left side inside a context (`u = p ++ l ++ s`),
  and `Terminates S` says that no infinite derivation
  `w 0 -> w 1 -> ...` exists, i.e. termination on all finite words
  over the alphabet, with no restriction to numerals or consistent
  labels.
* T7 is `t7 = ruleA ∪ ruleB ∪ ruleD`; the two remainders are
  `ruleA ∪ ruleD` (all B deleted) and `ruleA ∪ ruleB` (all D deleted).
* Prefix labelling modulo 16: a labelled letter is `LSym`, the same
  letters with a residue in `Fin 16` on every letter except `L`
  (which carries no label). `labelWord q w` labels `w` by the prefix
  residue before each letter, starting at residue `q`, with the
  semantic state `q -> 2q, 2q+1, 3q, 3q+1, 3q+2` on `f, t, 0, 1, 2`,
  reset to `1` by `L` and to `0` by `R`; the `R` letter is labelled
  by its incoming residue. The labelled system `labelRules S` has
  the rule `(labelWord q l, labelWord q r)` for every rule
  `(l, r) ∈ S` and every starting residue `q : Fin 16` (a rule that
  begins with `L` yields one labelled rule, since `L` resets the
  state). The labelled remainders are `labelRules` of the remainders.
* "163 rules and 97 symbols" is `(labelRules t7).card = 163` and
  `(symbols (labelRules t7)).card = 97`, with `symbols` the set of
  letters occurring in a left or right side of a rule.
* The labelled termination quantifies over all words over `LSym`,
  including inconsistently labelled ones.
-/
import Mathlib
import Collatz.Core

namespace Collatz.L1200

/-- The letters of T7: binary digits `f t`, ternary digits
`d0 d1 d2`, the left marker `L` and the right marker `R`. -/
inductive Sym : Type
  | f | t | d0 | d1 | d2 | L | R
  deriving DecidableEq

/-- The letters of the prefix-mod-16 labelled system: every letter
except `L` carries its incoming semantic residue. -/
inductive LSym : Type
  | f (q : Fin 16) | t (q : Fin 16)
  | d0 (q : Fin 16) | d1 (q : Fin 16) | d2 (q : Fin 16)
  | L
  | R (q : Fin 16)
  deriving DecidableEq

/-- One rewrite step: some rule `(l, r) ∈ S` replaces an occurrence of
`l` inside the context `p _ s`. -/
def Step {α : Type} (S : Finset (List α × List α)) (u v : List α) : Prop :=
  ∃ (l r p s : List α), (l, r) ∈ S ∧ u = p ++ l ++ s ∧ v = p ++ r ++ s

/-- `S` terminates on all finite words: there is no infinite
derivation. -/
def Terminates {α : Type} (S : Finset (List α × List α)) : Prop :=
  ¬ ∃ w : ℕ → List α, ∀ n, Step S (w n) (w (n + 1))

/-- The rules A of T7. -/
def ruleA : Finset (List Sym × List Sym) :=
  {([.f, .d0], [.d0, .f]), ([.f, .d1], [.d0, .t]), ([.f, .d2], [.d1, .f]),
   ([.t, .d0], [.d1, .t]), ([.t, .d1], [.d2, .f]), ([.t, .d2], [.d2, .t])}

/-- The rules B of T7. -/
def ruleB : Finset (List Sym × List Sym) :=
  {([.L, .d0], [.L, .t]), ([.L, .d1], [.L, .f, .f]), ([.L, .d2], [.L, .f, .t])}

/-- The rules D of T7. -/
def ruleD : Finset (List Sym × List Sym) :=
  {([.f, .R], [.R]), ([.f, .f, .t, .R], [.d0, .t, .f, .R]),
   ([.f, .t, .t, .R], [.d1, .f, .t, .R]), ([.t, .f, .t, .R], [.d2, .f, .f, .R])}

/-- The system T7. -/
def t7 : Finset (List Sym × List Sym) :=
  ruleA ∪ ruleB ∪ ruleD

/-- The semantic residue modulo 16 after reading a letter: the
numeral maps `2x, 2x+1, 3x, 3x+1, 3x+2` on the digits, reset to `1` by
`L` and to `0` by `R`. -/
def next (q : Fin 16) : Sym → Fin 16
  | .f => 2 * q
  | .t => 2 * q + 1
  | .d0 => 3 * q
  | .d1 => 3 * q + 1
  | .d2 => 3 * q + 2
  | .L => 1
  | .R => 0

/-- A letter labelled by its incoming residue (`L` is unlabelled). -/
def labelLetter (q : Fin 16) : Sym → LSym
  | .f => .f q
  | .t => .t q
  | .d0 => .d0 q
  | .d1 => .d1 q
  | .d2 => .d2 q
  | .L => .L
  | .R => .R q

/-- Prefix labelling of a word, starting at incoming residue `q`. -/
def labelWord : Fin 16 → List Sym → List LSym
  | _, [] => []
  | q, a :: w => labelLetter q a :: labelWord (next q a) w

/-- The labelled system: every rule at every starting residue. -/
def labelRules (S : Finset (List Sym × List Sym)) : Finset (List LSym × List LSym) :=
  (S ×ˢ (Finset.univ : Finset (Fin 16))).image
    fun x => (labelWord x.2 x.1.1, labelWord x.2 x.1.2)

/-- The letters occurring in the rules of a labelled system. -/
def symbols (S : Finset (List LSym × List LSym)) : Finset LSym :=
  S.biUnion fun lr => (lr.1 ++ lr.2).toFinset

/-- Every positive T-trajectory that never reaches 1 contains an
integer congruent to 7 modulo 8. -/
def conjecture : Prop :=
  ∀ n : ℕ, 0 < n → (∀ k : ℕ, collatzT^[k] n ≠ 1) → ∃ k : ℕ, collatzT^[k] n % 8 = 7

/-- T7 terminates on all finite strings iff the conjecture holds. -/
def equivalence : Prop :=
  Terminates t7 ↔ conjecture

/-- The same equivalence for the prefix-mod-16 labelling. -/
def labelledEquivalence : Prop :=
  Terminates (labelRules t7) ↔ conjecture

/-- The labelled system has 163 rules and 97 symbols. -/
def labelledSize : Prop :=
  (labelRules t7).card = 163 ∧ (symbols (labelRules t7)).card = 97

/-- Each remainder, deleting all B or all D rules, terminates on all
strings, before and after labelling. -/
def remainders : Prop :=
  Terminates (ruleA ∪ ruleD) ∧ Terminates (ruleA ∪ ruleB) ∧
    Terminates (labelRules (ruleA ∪ ruleD)) ∧ Terminates (labelRules (ruleA ∪ ruleB))

/-- The statement of claim L1200. -/
def statement : Prop :=
  equivalence ∧ labelledEquivalence ∧ labelledSize ∧ remainders

end Collatz.L1200
