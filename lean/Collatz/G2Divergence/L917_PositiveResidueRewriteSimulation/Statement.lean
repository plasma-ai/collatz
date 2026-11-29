/-
Collatz/G2Divergence/L917_PositiveResidueRewriteSimulation/Statement.lean -- the statement of
claim L917 (positive residue rewrite simulation).

Wiki claim: wiki/theory/g2_divergence/L917_positive_residue_rewrite_simulation.
Statement field: Let T(x)=(3x+1)/2 for odd positive x and T(x)=x/2 for even x.
Fix an integer B>=1 and M=2^(B+1). A valid word L a_1...a_s R
starts at the exact integer 1. A binary b in {0,1} acts by p->2p+b,
a ternary d in {0,1,2} acts by p->3p+d, and every digit is labeled
by its incoming prefix modulo M. Binary and ternary symbols are distinct.
Use the 6M rules b_q d_(2q+b) -> j_q c_(3q+j), where
j=floor((3b+d)/2) is ternary and c=3b+d-2j is binary; the left rules
L0_1->Lt_1, L1_1->Lf_1f_2, L2_1->Lf_1t_2, with f=binary 0
and t=binary 1; and the terminal rules f_q R->R and t_q R->2_q R,
the latter only for q not in {M/2-1,M-1}. All labels are modulo M.
There are 8M+1 rules. They preserve the valid language, auxiliary rules
preserve numerical value, and terminal rules realize exactly T.
Every positive orbit avoiding -1 modulo M and never reaching one lifts
to an infinite valid rewrite; every infinite valid rewrite projects,
at its terminal steps, to such an orbit. Termination on all valid words
is therefore equivalent to every positive orbit avoiding -1 modulo M
reaching one. Auxiliary rewriting terminates by lexicographic rank
(trit count, binary-before-trit inversion count). When B=1 every rewrite
decreases (h(x), trit count, inversion count) in lexicographic N^3,
where x is the value, h(x)=5x for odd x and h(x)=3x for even x.
Hence the entire valid depth-one system terminates. No B>=2 termination
is asserted. [map: shortcut T; depth v_2(x+1)]

Rendering notes:

* `T` is the corpus shortcut map `collatzT` on ℕ (positive values only
  occur). `B` is a natural number with `1 ≤ B`; the modulus
  `M = 2^(B+1)` is written out, and residues are `ZMod (2 ^ (B + 1))`.
* The alphabet is `Letter B`: the boundaries `L`, `R`, binary symbols
  `bin b q` with `b : Fin 2` and ternary symbols `tern d q` with
  `d : Fin 3`, each carrying its label `q` (so binary and ternary
  symbols are distinct constructors). A word is a `List (Letter B)`.
* The digits are numbers: `j = floor((3b+d)/2)` and `c = 3b+d-2j` are
  `exchJ`, `exchC` (ℕ division is the floor). The 6M exchanges are
  `exchRule q b d` over all residues `q`, `b : Fin 2`, `d : Fin 3`;
  the three left rules and the even and odd terminal rules are
  `IsLeftRule`, `IsEvenTermRule`, `IsOddTermRule`; the odd terminal
  rule is restricted to `q` outside the residues of `M/2-1` and
  `M-1`. A rule is an ordered pair (left side, right side) of words;
  `IsAuxRule` is the exchanges and left rules, `IsTermRule` the
  terminal ones, `IsRule` all of them.
* A rewrite step `Step P w w'` replaces an occurrence of the left
  side of a rule satisfying `P` inside `w` (arbitrary words, not only
  valid ones) by its right side. "There are 8M+1 rules" is the
  cardinality `Set.ncard` of the set of rules (a positive value, so
  the set is finite).
* A valid word `ValidWord B w` is `L ds R` with the digit list `ds`
  valid from the exact integer 1 (`DigitsFrom`): each digit's label is
  the cast of the current prefix, which is then updated by
  `p -> 2p+b` or `p -> 3p+d`. `wordValue` is the value of the last
  running prefix (the boundaries act as the identity); the empty digit
  word has value one.
* "Every positive orbit avoiding -1 modulo M and never reaching one":
  `0 < x`, `(T^n x : ZMod M) ≠ -1` and `T^n x ≠ 1` for all `n`. "Lifts
  to an infinite valid rewrite" (`liftOrbit`): an infinite sequence of
  words `w` starting at a valid word of value `x`, each step a rewrite
  by a rule, whose terminal steps occur exactly at an increasing
  sequence of times `τ` with the value at the k-th terminal step the
  k-th orbit point and every other step an auxiliary one.
  "Projects, at its terminal steps, to such an orbit" (`projectInf`):
  for every infinite rewrite from a valid word, the times of terminal
  steps are an increasing enumeration `τ`, the values there are the
  `T`-orbit of the starting value, and that positive orbit avoids -1
  modulo M and never reaches one.
* "Termination on all valid words" is the absence of an infinite
  rewrite sequence starting at any valid word; the equivalence is the
  biconditional `terminationEquiv`. "Auxiliary rewriting terminates by
  lexicographic rank" is that every auxiliary step lexicographically
  lowers (trit count, inversion count) on ℕ² (for arbitrary words)
  and that no infinite auxiliary sequence exists. `trits` counts the
  ternary symbols; `inversions` counts pairs of a binary symbol before
  a ternary symbol (each binary symbol contributes the number of
  ternary symbols to its right).
* The depth-one part is stated for `Letter 1` (B=1): every rewrite from
  a valid word lowers `(h(value), trits, inversions)` in the
  lexicographic order on ℕ × ℕ × ℕ, and hence no infinite rewrite
  starts at a valid word. No statement for B ≥ 2 is made.
-/
import Mathlib.Data.ZMod.Basic
import Mathlib.Data.Set.Card
import Collatz.Core

namespace Collatz.L917

/-- The alphabet: the boundaries `L`, `R`, binary symbols `b_q` with
`b ∈ {0,1}` and ternary symbols `d_q` with `d ∈ {0,1,2}`, each labeled
by a residue `q` modulo `M = 2^(B+1)`. -/
inductive Letter (B : ℕ) where
  | L : Letter B
  | R : Letter B
  | bin (b : Fin 2) (q : ZMod (2 ^ (B + 1))) : Letter B
  | tern (d : Fin 3) (q : ZMod (2 ^ (B + 1))) : Letter B

/-- A rewrite rule: a left side and a right side. -/
abbrev Rule (B : ℕ) := List (Letter B) × List (Letter B)

/-- `j = floor((3b+d)/2)`, a ternary digit. -/
def exchJ (b : Fin 2) (d : Fin 3) : Fin 3 :=
  ⟨(3 * b.val + d.val) / 2, by omega⟩

/-- `c = 3b+d-2j`, a binary digit. -/
def exchC (b : Fin 2) (d : Fin 3) : Fin 2 :=
  ⟨3 * b.val + d.val - 2 * ((3 * b.val + d.val) / 2), by omega⟩

/-- The exchange `b_q d_(2q+b) -> j_q c_(3q+j)`. -/
def exchRule (B : ℕ) (q : ZMod (2 ^ (B + 1))) (b : Fin 2) (d : Fin 3) : Rule B :=
  ([Letter.bin b q, Letter.tern d (2 * q + (b.val : ZMod (2 ^ (B + 1))))],
   [Letter.tern (exchJ b d) q,
    Letter.bin (exchC b d) (3 * q + ((exchJ b d).val : ZMod (2 ^ (B + 1))))])

/-- The 6M exchange rules. -/
def IsExchRule (B : ℕ) (r : Rule B) : Prop :=
  ∃ (q : ZMod (2 ^ (B + 1))) (b : Fin 2) (d : Fin 3), r = exchRule B q b d

/-- The three left rules `L0_1 -> Lt_1`, `L1_1 -> Lf_1 f_2`,
`L2_1 -> Lf_1 t_2`. -/
def IsLeftRule (B : ℕ) (r : Rule B) : Prop :=
  r = ([Letter.L, Letter.tern 0 1], [Letter.L, Letter.bin 1 1]) ∨
  r = ([Letter.L, Letter.tern 1 1], [Letter.L, Letter.bin 0 1, Letter.bin 0 2]) ∨
  r = ([Letter.L, Letter.tern 2 1], [Letter.L, Letter.bin 0 1, Letter.bin 1 2])

/-- The even terminal rules `f_q R -> R`. -/
def IsEvenTermRule (B : ℕ) (r : Rule B) : Prop :=
  ∃ q : ZMod (2 ^ (B + 1)), r = ([Letter.bin 0 q, Letter.R], [Letter.R])

/-- The odd terminal rules `t_q R -> 2_q R`, only for `q` not in
`{M/2-1, M-1}`. -/
def IsOddTermRule (B : ℕ) (r : Rule B) : Prop :=
  ∃ q : ZMod (2 ^ (B + 1)),
    q ≠ ((2 ^ (B + 1) / 2 - 1 : ℕ) : ZMod (2 ^ (B + 1))) ∧
    q ≠ ((2 ^ (B + 1) - 1 : ℕ) : ZMod (2 ^ (B + 1))) ∧
    r = ([Letter.bin 1 q, Letter.R], [Letter.tern 2 q, Letter.R])

/-- The auxiliary rules: the exchanges and the left rules. -/
def IsAuxRule (B : ℕ) (r : Rule B) : Prop :=
  IsExchRule B r ∨ IsLeftRule B r

/-- The terminal rules. -/
def IsTermRule (B : ℕ) (r : Rule B) : Prop :=
  IsEvenTermRule B r ∨ IsOddTermRule B r

/-- All rules. -/
def IsRule (B : ℕ) (r : Rule B) : Prop :=
  IsAuxRule B r ∨ IsTermRule B r

/-- A rewrite step by a rule satisfying `P`: an occurrence of the left
side inside the word is replaced by the right side. -/
def Step {B : ℕ} (P : Rule B → Prop) (w w' : List (Letter B)) : Prop :=
  ∃ (u v : List (Letter B)) (r : Rule B), P r ∧ w = u ++ r.1 ++ v ∧ w' = u ++ r.2 ++ v

/-- Digits valid from the prefix `p`: each digit is labeled by the
current prefix modulo `M`, which is updated by `p -> 2p+b` or
`p -> 3p+d`; the boundaries do not occur. -/
def DigitsFrom (B : ℕ) : ℕ → List (Letter B) → Prop
  | _, [] => True
  | p, Letter.bin b q :: t =>
      q = (p : ZMod (2 ^ (B + 1))) ∧ DigitsFrom B (2 * p + b.val) t
  | p, Letter.tern d q :: t =>
      q = (p : ZMod (2 ^ (B + 1))) ∧ DigitsFrom B (3 * p + d.val) t
  | _, Letter.L :: _ => False
  | _, Letter.R :: _ => False

/-- A valid word `L a_1 ... a_s R`, starting at the exact integer 1. -/
def ValidWord (B : ℕ) (w : List (Letter B)) : Prop :=
  ∃ ds : List (Letter B), w = Letter.L :: (ds ++ [Letter.R]) ∧ DigitsFrom B 1 ds

/-- The prefix after reading a letter. -/
def letterVal {B : ℕ} (p : ℕ) : Letter B → ℕ
  | Letter.L => p
  | Letter.R => p
  | Letter.bin b _ => 2 * p + b.val
  | Letter.tern d _ => 3 * p + d.val

/-- The numerical value of a word: the prefix after reading it from the
exact integer 1. -/
def wordValue {B : ℕ} (w : List (Letter B)) : ℕ :=
  w.foldl letterVal 1

/-- The trit (ternary symbol) count. -/
def trits {B : ℕ} : List (Letter B) → ℕ
  | [] => 0
  | Letter.tern _ _ :: t => trits t + 1
  | _ :: t => trits t

/-- The binary-before-trit inversion count: the number of pairs of a
binary symbol followed later by a ternary symbol. -/
def inversions {B : ℕ} : List (Letter B) → ℕ
  | [] => 0
  | Letter.bin _ _ :: t => trits t + inversions t
  | _ :: t => inversions t

/-- `h(x) = 5x` for odd `x` and `3x` for even `x`. -/
def hWeight (x : ℕ) : ℕ :=
  if x % 2 = 1 then 5 * x else 3 * x

/-- There are 8M+1 rules. -/
def ruleCount (B : ℕ) : Prop :=
  Set.ncard {r : Rule B | IsRule B r} = 8 * 2 ^ (B + 1) + 1

/-- The rules preserve the valid language. -/
def validPreserved (B : ℕ) : Prop :=
  ∀ w w' : List (Letter B), ValidWord B w → Step (IsRule B) w w' → ValidWord B w'

/-- Auxiliary rules preserve numerical value. -/
def auxPreservesValue (B : ℕ) : Prop :=
  ∀ w w' : List (Letter B), ValidWord B w → Step (IsAuxRule B) w w' →
    wordValue w' = wordValue w

/-- Terminal rules realize exactly `T`. -/
def termRealizesT (B : ℕ) : Prop :=
  ∀ w w' : List (Letter B), ValidWord B w → Step (IsTermRule B) w w' →
    wordValue w' = collatzT (wordValue w)

/-- Every positive orbit avoiding -1 modulo M and never reaching one
lifts to an infinite valid rewrite, whose terminal steps occur at the
times `τ k` with value the k-th orbit point and whose other steps are
auxiliary. -/
def liftOrbit (B : ℕ) : Prop :=
  ∀ x : ℕ, 0 < x →
    (∀ n : ℕ, ((collatzT^[n] x : ℕ) : ZMod (2 ^ (B + 1))) ≠ -1) →
    (∀ n : ℕ, collatzT^[n] x ≠ 1) →
    ∃ w : ℕ → List (Letter B), ValidWord B (w 0) ∧ wordValue (w 0) = x ∧
      (∀ n : ℕ, Step (IsRule B) (w n) (w (n + 1))) ∧
      ∃ τ : ℕ → ℕ, StrictMono τ ∧
        (∀ k : ℕ, Step (IsTermRule B) (w (τ k)) (w (τ k + 1)) ∧
          wordValue (w (τ k)) = collatzT^[k] x) ∧
        (∀ n : ℕ, n ∉ Set.range τ → Step (IsAuxRule B) (w n) (w (n + 1)))

/-- Every infinite valid rewrite projects, at its terminal steps, to a
positive orbit avoiding -1 modulo M and never reaching one. -/
def projectInf (B : ℕ) : Prop :=
  ∀ w : ℕ → List (Letter B), ValidWord B (w 0) →
    (∀ n : ℕ, Step (IsRule B) (w n) (w (n + 1))) →
    ∃ τ : ℕ → ℕ, StrictMono τ ∧
      (∀ n : ℕ, Step (IsTermRule B) (w n) (w (n + 1)) ↔ n ∈ Set.range τ) ∧
      (∀ k : ℕ, wordValue (w (τ k)) = collatzT^[k] (wordValue (w 0))) ∧
      0 < wordValue (w 0) ∧
      (∀ n : ℕ, ((collatzT^[n] (wordValue (w 0)) : ℕ) : ZMod (2 ^ (B + 1))) ≠ -1) ∧
      (∀ n : ℕ, collatzT^[n] (wordValue (w 0)) ≠ 1)

/-- Termination on all valid words is equivalent to every positive
orbit avoiding -1 modulo M reaching one. -/
def terminationEquiv (B : ℕ) : Prop :=
  (∀ w : List (Letter B), ValidWord B w →
      ¬ ∃ s : ℕ → List (Letter B), s 0 = w ∧ ∀ n : ℕ, Step (IsRule B) (s n) (s (n + 1))) ↔
    ∀ x : ℕ, 0 < x →
      (∀ n : ℕ, ((collatzT^[n] x : ℕ) : ZMod (2 ^ (B + 1))) ≠ -1) →
      ∃ n : ℕ, collatzT^[n] x = 1

/-- Auxiliary rewriting lowers (trit count, inversion count) in the
lexicographic order on ℕ², hence terminates. -/
def auxTerminates (B : ℕ) : Prop :=
  (∀ w w' : List (Letter B), Step (IsAuxRule B) w w' →
      Prod.Lex (· < ·) (· < ·) (trits w', inversions w') (trits w, inversions w)) ∧
    ∀ s : ℕ → List (Letter B), ¬ ∀ n : ℕ, Step (IsAuxRule B) (s n) (s (n + 1))

/-- When B=1 every rewrite from a valid word lowers
`(h(x), trit count, inversion count)` in the lexicographic order on
ℕ³. -/
def depthOneRank : Prop :=
  ∀ w w' : List (Letter 1), ValidWord 1 w → Step (IsRule 1) w w' →
    Prod.Lex (· < ·) (Prod.Lex (· < ·) (· < ·))
      (hWeight (wordValue w'), trits w', inversions w')
      (hWeight (wordValue w), trits w, inversions w)

/-- Hence the entire valid depth-one system terminates. -/
def depthOneTerminates : Prop :=
  ∀ w : List (Letter 1), ValidWord 1 w →
    ¬ ∃ s : ℕ → List (Letter 1), s 0 = w ∧ ∀ n : ℕ, Step (IsRule 1) (s n) (s (n + 1))

/-- The full claim. -/
def statement : Prop :=
  (∀ B : ℕ, 1 ≤ B →
    ruleCount B ∧ validPreserved B ∧ auxPreservesValue B ∧ termRealizesT B ∧
      liftOrbit B ∧ projectInf B ∧ terminationEquiv B ∧ auxTerminates B) ∧
    depthOneRank ∧ depthOneTerminates

end Collatz.L917
