/-
Collatz/SpinePotential/L606_HalvingRealizerCorrectness/Statement.lean -- the
statement of claim L606 (the halving realizer).

Wiki claim: wiki/theory/spine_potential/L606_halving_realizer_correctness.
Statement field: On the base-3/2 tape (canonical AFS words,
least-significant digit first), the five-state rational relation filed on
the afs_tape_dichotomy route (transition table with carry closure
{0,1,2}), with BOTH tapes externally restricted to canonical L_{3/2}
words, has graph exactly `{(⟨2n⟩, ⟨n⟩) : n >= 0}` — it computes division
by two on ALL of L_{3/2}. The correctness is carried by the one-step
doubling invariant `N' = 2N + c` with exact carry closure `{0,1,2}`, the
transition-level inversion congruence `2b − c ≡ a (mod 3)`, the
accepting-split value telescope `[in] = 2[out]`, and uniqueness of the
accepting output split; the terminal carry satisfies `c_m in {1,2}` and
the input/output length offset EQUALS `len ⟨c_m⟩ in {1,2}`. Moreover the
restricted halving function is strictly right-sequential: it is realized
by a total 9-state deterministic right-sequential transducer with NO
final-output function, with output delay exactly 2, and no realization
has delay less than 2. Five and nine states are realization counts, not
minimality claims; the canonical-language restrictions remain external to
the finite machine. [map: T]

Rendering notes:

* Digits are `Digit = Fin 3`; words are `List Digit`, least-significant
  digit first (the list head is the LSD). The value `[u]` is `wordVal`,
  `[a :: w] = a/2 + (3/2) [w]`, i.e. `[u] = sum_j (a_j/2) (3/2)^j`, in ℚ.
* `⟨N⟩` is `canon N`, the AFS digit recursion of the derivation's A1:
  digit `a = 2N mod 3` (`canonDigit`), remainder `F(N) = (2N - a)/3`
  (`canonRem`), stopping at `N = 0` (the empty word). `L_{3/2}` is
  `canonLang`, the set of words `canon N`.
* The five-state relation is `rawHalving`, a finite transducer whose
  edges carry (input word, output word) labels: state set `Fin 5`, with
  `0, 1, 2` the carry states, `3` the terminal auxiliary state and `4`
  the accept state; initial state carry `0`, final state `4`. Its edges
  are the route's filed table (`transition_table.tsv`, rows `half` and
  `half_terminal_inverse`) transcribed literally: the nine main edges
  `c --b/a--> c'` and the terminal gadget consuming `⟨c⟩ = ε, (2), (1,2)`
  with empty output. The relation is `Transducer.Rel`: some path from the
  initial to a final state whose concatenated labels are `(u, v)`. The
  external restriction of both tapes is the conjunction
  `u ∈ canonLang ∧ v ∈ canonLang`.
* "Graph exactly `{(⟨2n⟩, ⟨n⟩)}`" is `graphExact`, an iff over all word
  pairs.
* The doubling machine is the carry law (D) of the derivation:
  `b = 2(a + c) mod 3` (`dblDigit`) and `c' = (2c + 2a - b)/3`
  (`dblCarry`), with carries in ℕ; `dblRun c w` runs it over a word from
  carry `c`, returning the written word and the final carry.
* "The one-step doubling invariant `N' = 2N + c`" is
  `doublingInvariant`: if `N' = 2N + c` with `c ∈ {0,1,2}` and `a` is the
  canonical digit of `N`, the doubling step writes the canonical digit of
  `N'` and the remainders satisfy `F(N') = 2 F(N) + c'` (the derivation's
  (4)-(5)). "Exact carry closure `{0,1,2}`" is `carryClosure`: the carry
  update keeps `{0,1,2}`, and the carries reachable from `0` under digit
  steps (`CarryReach`) are exactly `{0,1,2}`.
* "The transition-level inversion congruence `2b − c ≡ a (mod 3)`" is
  `inversion`: for every doubling transition `(c, a) ↦ (b, c')` the
  congruence holds in ℤ, and the five-state table contains the inverse
  edge `c --b/a--> c'` (the raw relation is the inverse of the doubling
  machine). A carry `c ∈ {0,1,2}` names the state `Fin.ofNat 5 c`, which
  is `c` itself.
* "The accepting-split value telescope `[in] = 2[out]`" is
  `splitTelescope`, for every raw accepting pair (no restriction to
  `L_{3/2}`). "Uniqueness of the accepting output split" is
  `splitUnique`: an input has at most one raw output lying in `L_{3/2}`
  (distinct splits have distinct output lengths, so this is uniqueness
  of the split with output in `L_{3/2}`).
* "The terminal carry `c_m`" is the final carry of the doubling run on
  `⟨n⟩` from carry `0` (`terminalCarry n`). `terminalOffset` states, for
  `n > 0` (the derivation's scope; for `n = 0` both words are empty and
  `c_m = 0`): the doubling run writes `⟨2n⟩` with the suffix `⟨c_m⟩`
  (the A3 reading of the terminal carry), `c_m ∈ {1,2}`,
  `len ⟨2n⟩ = len ⟨n⟩ + len ⟨c_m⟩`, and `len ⟨c_m⟩ ∈ {1,2}`.
* A deterministic sequential transducer with no final-output function is
  `SeqTransducer Q`: an initial state and a total step function
  `Q → Digit → Q × List Digit` (total and deterministic by its type; the
  output is the concatenation of the step outputs, with nothing emitted
  at the end of input). "Right-sequential" is the LSD-first scan: the
  machine reads the list head first, i.e. the ordinary MSD-first
  numeral from its right end. "9-state" is the state type `Fin 9`.
  "Realized" is `SeqTransducer.Realizes`: the machine sends `⟨2n⟩` to
  `⟨n⟩` for every `n`.
* "Output delay" is the lag `k - |output after the first k input
  letters|` (`SeqTransducer.lag`). "Output delay exactly 2" is: the lag
  is at most 2 on every prefix of every input word, and equals 2 on some
  prefix of some `⟨2n⟩`. "No realization has delay less than 2"
  (`delayOptimal`) quantifies over every realizing sequential transducer
  on any state type, finite or not, and asserts a prefix of some `⟨2n⟩`
  where its lag is at least 2.
* "Five and nine states are realization counts, not minimality claims;
  the canonical-language restrictions remain external to the finite
  machine" are disclaimers and assert nothing beyond the parts above.
-/
import Mathlib.Data.Fin.Basic
import Mathlib.Data.Int.ModEq
import Mathlib.Data.Rat.Defs
import Mathlib.Algebra.Order.Field.Basic

namespace Collatz.L606

/-- The digit alphabet `{0,1,2}` of the base-3/2 tape. -/
abbrev Digit := Fin 3

/-- The value `[u] = sum_j (a_j/2) (3/2)^j` of an LSD-first word, by the
recursion `[a :: w] = a/2 + (3/2) [w]`; the empty word is zero. -/
def wordVal : List Digit → ℚ
  | [] => 0
  | a :: w => ((a : ℕ) : ℚ) / 2 + 3 / 2 * wordVal w

/-- The canonical digit `a = 2N mod 3` of `N`. -/
def canonDigit (N : ℕ) : Digit :=
  ⟨2 * N % 3, Nat.mod_lt _ (by norm_num)⟩

/-- The canonical remainder `F(N) = (2N - a)/3`. -/
def canonRem (N : ℕ) : ℕ :=
  (2 * N - 2 * N % 3) / 3

/-- `⟨N⟩`: the canonical base-3/2 word of `N`, least-significant digit
first, by the AFS digit recursion `N = a/2 + (3/2) F(N)`. -/
def canon (N : ℕ) : List Digit :=
  if N = 0 then [] else canonDigit N :: canon (canonRem N)
termination_by N
decreasing_by unfold canonRem; omega

/-- `L_{3/2}`: the canonical words. -/
def canonLang : Set (List Digit) :=
  Set.range canon

/-- A finite transducer over the digit alphabet: an initial state, the
final states, and a finite list of edges `(p, u, v, q)` reading the word
`u` and writing the word `v` from `p` to `q`. -/
structure Transducer (Q : Type) where
  init : Q
  final : Q → Prop
  edges : List (Q × List Digit × List Digit × Q)

/-- `T.Path p u v q`: a path from `p` to `q` whose concatenated input
labels are `u` and output labels are `v`. -/
inductive Transducer.Path {Q : Type} (T : Transducer Q) :
    Q → List Digit → List Digit → Q → Prop
  | nil (p : Q) : T.Path p [] [] p
  | cons {p q r : Q} {u v u' v' : List Digit} :
      (p, u, v, q) ∈ T.edges → T.Path q u' v' r → T.Path p (u ++ u') (v ++ v') r

/-- The rational relation of a transducer: the label pairs of paths from
the initial state to a final state. -/
def Transducer.Rel {Q : Type} (T : Transducer Q) (u v : List Digit) : Prop :=
  ∃ q : Q, T.final q ∧ T.Path T.init u v q

/-- The five-state raw halving relation filed on the afs_tape_dichotomy
route: carry states `0, 1, 2`, the terminal auxiliary state `3`, the
accept state `4`. The nine main edges `c --b/a--> c'` invert the doubling
carry law; the terminal gadget consumes `⟨c⟩` (`ε`, `(2)`, `(1,2)`) with
empty output. -/
def rawHalving : Transducer (Fin 5) where
  init := 0
  final := fun q => q = 4
  edges :=
    [ (0, [0], [0], 0), (0, [1], [2], 1), (0, [2], [1], 0),
      (1, [0], [2], 2), (1, [1], [1], 1), (1, [2], [0], 0),
      (2, [0], [1], 2), (2, [1], [0], 1), (2, [2], [2], 2),
      (0, [], [], 4), (1, [2], [], 4), (2, [1], [], 3), (3, [2], [], 4) ]

/-- The doubling machine's written digit `b = 2(a + c) mod 3`. -/
def dblDigit (c : ℕ) (a : Digit) : Digit :=
  ⟨2 * ((a : ℕ) + c) % 3, Nat.mod_lt _ (by norm_num)⟩

/-- The doubling machine's next carry `c' = (2c + 2a - b)/3`. -/
def dblCarry (c : ℕ) (a : Digit) : ℕ :=
  (2 * c + 2 * (a : ℕ) - (dblDigit c a : ℕ)) / 3

/-- The doubling run from carry `c` over an LSD-first word: the written
word and the final carry. -/
def dblRun : ℕ → List Digit → List Digit × ℕ
  | c, [] => ([], c)
  | c, a :: w => (dblDigit c a :: (dblRun (dblCarry c a) w).1, (dblRun (dblCarry c a) w).2)

/-- The carries reachable from carry `0` under doubling steps. -/
inductive CarryReach : ℕ → Prop
  | zero : CarryReach 0
  | step {c : ℕ} (a : Digit) : CarryReach c → CarryReach (dblCarry c a)

/-- The terminal carry `c_m` of the doubling run on `⟨n⟩`. -/
def terminalCarry (n : ℕ) : ℕ :=
  (dblRun 0 (canon n)).2

/-- A deterministic sequential transducer with no final-output function:
an initial state and a total step function emitting a word per input
digit. -/
structure SeqTransducer (Q : Type) where
  init : Q
  step : Q → Digit → Q × List Digit

/-- The output of a sequential transducer from state `q`: the
concatenation of its step outputs (nothing is emitted at the end). -/
def SeqTransducer.run {Q : Type} (S : SeqTransducer Q) : Q → List Digit → List Digit
  | _, [] => []
  | q, b :: w => (S.step q b).2 ++ S.run (S.step q b).1 w

/-- `S` realizes the restricted halving function `⟨2n⟩ ↦ ⟨n⟩`. -/
def SeqTransducer.Realizes {Q : Type} (S : SeqTransducer Q) : Prop :=
  ∀ n : ℕ, S.run S.init (canon (2 * n)) = canon n

/-- The output lag after the first `k` letters of `w`: letters read minus
letters emitted. -/
def SeqTransducer.lag {Q : Type} (S : SeqTransducer Q) (w : List Digit) (k : ℕ) : ℤ :=
  (k : ℤ) - ((S.run S.init (w.take k)).length : ℤ)

/-- "Externally restricting both tapes to canonical L_{3/2} words, its
graph is exactly `{(⟨2n⟩, ⟨n⟩) : n >= 0}`". -/
def graphExact : Prop :=
  ∀ u v : List Digit,
    (rawHalving.Rel u v ∧ u ∈ canonLang ∧ v ∈ canonLang) ↔
      ∃ n : ℕ, u = canon (2 * n) ∧ v = canon n

/-- "The one-step doubling invariant `N' = 2N + c`": the doubling step
on the canonical digit of `N` writes the canonical digit of `N'` and
propagates the invariant to the remainders, `F(N') = 2 F(N) + c'`. -/
def doublingInvariant : Prop :=
  ∀ N c : ℕ, c < 3 →
    dblDigit c (canonDigit N) = canonDigit (2 * N + c) ∧
      canonRem (2 * N + c) = 2 * canonRem N + dblCarry c (canonDigit N)

/-- "Exact carry closure `{0,1,2}`": the carry update preserves
`{0,1,2}`, and the reachable carries are exactly `{0,1,2}`. -/
def carryClosure : Prop :=
  (∀ (c : ℕ) (a : Digit), c < 3 → dblCarry c a < 3) ∧ ∀ c : ℕ, CarryReach c ↔ c < 3

/-- "The transition-level inversion congruence `2b − c ≡ a (mod 3)`",
for every doubling transition `(c, a) ↦ (b, c')`, and the five-state
table carries the inverse edge `c --b/a--> c'`. -/
def inversion : Prop :=
  ∀ c a : Digit,
    2 * ((dblDigit c a : ℕ) : ℤ) - ((c : ℕ) : ℤ) ≡ ((a : ℕ) : ℤ) [ZMOD 3] ∧
      (Fin.ofNat 5 (c : ℕ), [dblDigit c a], [a], Fin.ofNat 5 (dblCarry c a)) ∈
        rawHalving.edges

/-- "The accepting-split value telescope `[in] = 2[out]`", at every raw
accepting split. -/
def splitTelescope : Prop :=
  ∀ u v : List Digit, rawHalving.Rel u v → wordVal u = 2 * wordVal v

/-- "Uniqueness of the accepting output split": at most one raw output
of an input lies in `L_{3/2}`. -/
def splitUnique : Prop :=
  ∀ u v v' : List Digit, rawHalving.Rel u v → rawHalving.Rel u v' →
    v ∈ canonLang → v' ∈ canonLang → v = v'

/-- "The terminal carry satisfies `c_m in {1,2}` and the input/output
length offset EQUALS `len ⟨c_m⟩ in {1,2}`", for `n > 0`, with the
doubling run on `⟨n⟩` writing `⟨2n⟩` up to its terminal suffix `⟨c_m⟩`. -/
def terminalOffset : Prop :=
  ∀ n : ℕ, 0 < n →
    (dblRun 0 (canon n)).1 ++ canon (terminalCarry n) = canon (2 * n) ∧
      (terminalCarry n = 1 ∨ terminalCarry n = 2) ∧
      (canon (2 * n)).length = (canon n).length + (canon (terminalCarry n)).length ∧
      ((canon (terminalCarry n)).length = 1 ∨ (canon (terminalCarry n)).length = 2)

/-- "Realized by a total 9-state deterministic right-sequential
transducer with NO final-output function, with output delay exactly 2". -/
def strictSequential : Prop :=
  ∃ S : SeqTransducer (Fin 9), S.Realizes ∧
    (∀ (w : List Digit) (k : ℕ), k ≤ w.length → S.lag w k ≤ 2) ∧
    ∃ n k : ℕ, k ≤ (canon (2 * n)).length ∧ S.lag (canon (2 * n)) k = 2

/-- "No realization has delay less than 2": every sequential realization
lags by at least 2 on some prefix of some `⟨2n⟩`. -/
def delayOptimal : Prop :=
  ∀ (Q : Type) (S : SeqTransducer Q), S.Realizes →
    ∃ n k : ℕ, k ≤ (canon (2 * n)).length ∧ 2 ≤ S.lag (canon (2 * n)) k

/-- The full claim: the exact restricted graph, its carrying invariants,
the terminal carry and length offset, the strict 9-state sequential
realization of delay 2, and delay optimality. -/
def statement : Prop :=
  graphExact ∧ doublingInvariant ∧ carryClosure ∧ inversion ∧ splitTelescope ∧
    splitUnique ∧ terminalOffset ∧ strictSequential ∧ delayOptimal

end Collatz.L606
