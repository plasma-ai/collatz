/-
Collatz/ModelsComputation/L491_NegationConjugationTransducer/Statement.lean
-- the statement of claim L491 (negation conjugation transducer).

Wiki claim: wiki/theory/models_computation/L491_negation_conjugation_transducer.
Statement field: Fix an odd m >= 3 and an odd b, and the shortcut (T-form) map
T_{m,b}(x) = x/2 for even x, (m x + b)/2 for odd x; write
word_l(x) in {0,1}^l for the first-l parity word of the T-orbit
of x. (i) CONJUGATION: for every integer x,
T_{m,-b}(-x) = -T_{m,b}(x) and parity(-x) = parity(x); hence
word_l^{(m,-b)}(-x) = word_l^{(m,b)}(x) for every l. (ii)
PREFIX-RELATION INVOLUTION: word_l descends to residue classes
mod 2^l (via the one-step affine identity T(s + 2^l t) =
T(s) + m^{parity(s)} 2^{l-1} t), so R_l^{(m,b)} =
{(s, word_l(s)) : s in Z/2^l} is the graph of a function with
|R_l| = 2^l; with neg_l(s) = (2^l - s) mod 2^l,
R_l^{(m,-b)} = {(neg_l(s), w) : (s, w) in R_l^{(m,b)}}, and neg_l
is realized by the 2-state LSB-first letter transducer -- state A
(no 1 seen): 0/0 -> A, 1/1 -> B; state B (a 1 was seen):
0/1 -> B, 1/0 -> B (copy through the lowest 1, then flip) --
acting on the class track with the word track carried unchanged
(neg_l tensor id). (iii) FUSION PRINCIPLE, SUFFICIENT ONLY: let
sigma_l, sigma'_l assign to each class its reachable state at
length l in the (m,b) and (m,-b) prefix automata (any state
notion that is a function of the class), and let Psi_l =
{(sigma_l(s), sigma'_l(neg_l(s))) : s in Z/2^l}. If Psi_l and its
converse are BOTH right-unique then Psi_l is a bijection between
the reachable state sets and the reachable-state counts coincide
at length l; if only Psi_l is right-unique, it is a surjection
onto the (m,-b) reachable set and gives only >=. The converse is
NOT claimed: count coincidence does not imply fusion. [map:
shortcut T_{m,b}; LSB-first residue words mod 2^l]

Rendering notes:

* The rig is `(m, b) : ℤ × ℤ` with `Odd m`, `3 ≤ m`, `Odd b`; every
  part that mentions the map carries these hypotheses (`3 ≤ m` is
  unused by the proofs and kept for fidelity). `T_{m,b}` is `mapT m b`
  on ℤ, the odd branch with ℤ division `(m * x + b) / 2`, exact there.
  The sign twin `T_{m,-b}` is `mapT m (-b)`.
* Letters `{0,1}` are `Fin 2`; `parity x` is `0` for `x % 2 = 0` and
  `1` otherwise, and `m^{parity(s)}` is `m ^ (parity s : ℕ)`.
  `word_l(x)` is `word m b l x`, the list
  `[parity x, parity (T x), ..., parity (T^{l-1} x)]` (front
  recursion), of length `l`.
* (i) is `conjugation`, for every integer `x` and every `l : ℕ`.
* (ii)'s "via" clause is stated as its own part `oneStepAffine`, for
  every `l ≥ 1` (at `l = 0` the `2^{l-1}` factor is meaningless) and all
  integers `s, t` of either sign; the descent itself is `classDescent`:
  integers congruent mod `2^l` have equal `word_l`, for every `l`.
* `Z/2^l` is `ZMod (2 ^ l)`. `R_l^{(m,b)}` is `rel m b l`, the set of
  pairs `(x mod 2^l, word_l(x))` over ALL integers `x`, so "the graph
  of a function" is a real assertion: every class carries exactly one
  word (`∃!`), and `|R_l| = 2^l` is `Nat.card (rel m b l) = 2 ^ l`
  (`relGraph`, every `l`).
* `neg_l(s) = (2^l - s) mod 2^l` is `negl l s`, computed on the
  representative `s.val ∈ [0, 2^l)` in ℕ and cast back. The relation
  involution is `relInvolution`: `rel m (-b) l` is the image of
  `rel m b l` under `(s, w) ↦ (negl l s, w)`.
* The transducer is `negStep` on the two states `NegState.A`,
  `NegState.B`, each transition giving (output letter, next state)
  exactly as the card's table; `runT δ q` runs a letter transducer from
  state `q`. A class `s` is read LSB-first as the length-`l` word
  `bitsLSB l s.val`. "neg_l is realized" is `transducerRealizes`:
  from state A the output on `bitsLSB l s.val` is
  `bitsLSB l (negl l s).val`, for every `l` and every class (the
  all-zeros input included).
* "acting on the class track with the word track carried unchanged
  (neg_l tensor id)" is `tensorRealizes`: the tensored transducer
  `tensorStep` reads pair letters (class bit, word letter), runs
  `negStep` on the first and copies the second; on the lockstep
  encoding `encode l (s, w) = (bitsLSB l s.val).zip w` it outputs
  `encode l (negl l s, w)` for every word `w`, and it maps the encoded
  `R_l^{(m,b)}` exactly onto the encoded `R_l^{(m,-b)}`.
* (iii): the state notions are arbitrary functions
  `σ : ZMod (2^l) → S`, `σ' : ZMod (2^l) → S'` ("any state notion that
  is a function of the class"; the statement does not depend on the
  rig, so no rig is fixed), the reachable sets are `Set.range σ`,
  `Set.range σ'`, and `Psi_l` is `psi l σ σ'`. Right-uniqueness of a
  set of pairs is `RightUniqueSet`, of its converse
  `ConverseRightUniqueSet`. "Psi_l is a bijection between the
  reachable state sets" is: `Psi_l` is the graph of an equivalence
  `Set.range σ ≃ Set.range σ'`; "a surjection onto the (m,-b)
  reachable set" is: `Psi_l` is the graph of a surjection
  `Set.range σ → Set.range σ'`. Counts are `Nat.card` of the ranges;
  ">=" is `Nat.card (Set.range σ') ≤ Nat.card (Set.range σ)`. Both
  cases are stated for every `l`.
* "The converse is NOT claimed" asserts nothing; "count coincidence
  does not imply fusion" is stated as `fusionConverseFails`: some
  length and state notions with equal reachable counts whose `Psi_l`
  is not right-unique.
-/
import Mathlib.Data.ZMod.Basic
import Mathlib.SetTheory.Cardinal.Finite

namespace Collatz.L491

/-- The shortcut map `T_{m,b}(x) = x/2` for even `x`, `(m x + b)/2` for
odd `x`, on ℤ. -/
def mapT (m b x : ℤ) : ℤ :=
  if x % 2 = 0 then x / 2 else (m * x + b) / 2

/-- The parity letter of an integer: `0` for even, `1` for odd. -/
def parity (x : ℤ) : Fin 2 :=
  if x % 2 = 0 then 0 else 1

/-- `word_l(x)`: the first-`l` parity word
`[parity x, parity (T x), ..., parity (T^{l-1} x)]` of the
`T_{m,b}`-orbit of `x`. -/
def word (m b : ℤ) : ℕ → ℤ → List (Fin 2)
  | 0, _ => []
  | l + 1, x => parity x :: word m b l (mapT m b x)

/-- `R_l^{(m,b)}`: the pairs `(x mod 2^l, word_l(x))` over all integers
`x`. -/
def rel (m b : ℤ) (l : ℕ) : Set (ZMod (2 ^ l) × List (Fin 2)) :=
  Set.range fun x : ℤ => ((x : ZMod (2 ^ l)), word m b l x)

/-- `neg_l(s) = (2^l - s) mod 2^l`, on the representative
`s.val ∈ [0, 2^l)`. -/
def negl (l : ℕ) (s : ZMod (2 ^ l)) : ZMod (2 ^ l) :=
  (((2 ^ l - s.val) % 2 ^ l : ℕ) : ZMod (2 ^ l))

/-- The LSB-first length-`l` binary word of `n` (its residue mod
`2^l`). -/
def bitsLSB : ℕ → ℕ → List (Fin 2)
  | 0, _ => []
  | l + 1, n => (if n % 2 = 0 then 0 else 1) :: bitsLSB l (n / 2)

/-- The two transducer states: `A` (no 1 seen) and `B` (a 1 was
seen). -/
inductive NegState
  | A
  | B

/-- The transducer table, as (output letter, next state): state A
`0/0 -> A`, `1/1 -> B`; state B `0/1 -> B`, `1/0 -> B`. -/
def negStep : NegState → Fin 2 → Fin 2 × NegState
  | .A, c => if c = 0 then (0, .A) else (1, .B)
  | .B, c => if c = 0 then (1, .B) else (0, .B)

/-- Run a letter transducer `δ` (one output letter per input letter)
from state `q`. -/
def runT {Q α β : Type} (δ : Q → α → β × Q) : Q → List α → List β
  | _, [] => []
  | q, a :: w => (δ q a).1 :: runT δ (δ q a).2 w

/-- `neg_l ⊗ id`: on a pair letter (class bit, word letter), `negStep`
acts on the class bit and the word letter is copied. -/
def tensorStep (q : NegState) (p : Fin 2 × Fin 2) : (Fin 2 × Fin 2) × NegState :=
  (((negStep q p.1).1, p.2), (negStep q p.1).2)

/-- The lockstep two-track encoding of a pair `(s, w)`: the class track
`bitsLSB l s.val` zipped with the word track `w`. -/
def encode (l : ℕ) (p : ZMod (2 ^ l) × List (Fin 2)) : List (Fin 2 × Fin 2) :=
  (bitsLSB l p.1.val).zip p.2

/-- `Psi_l = {(σ(s), σ'(neg_l(s))) : s ∈ Z/2^l}`. -/
def psi (l : ℕ) {S S' : Type} (σ : ZMod (2 ^ l) → S) (σ' : ZMod (2 ^ l) → S') :
    Set (S × S') :=
  Set.range fun s => (σ s, σ' (negl l s))

/-- A set of pairs is right-unique: each left entry has at most one
partner. -/
def RightUniqueSet {α β : Type} (P : Set (α × β)) : Prop :=
  ∀ a b b', (a, b) ∈ P → (a, b') ∈ P → b = b'

/-- The converse of a set of pairs is right-unique: each right entry has
at most one partner. -/
def ConverseRightUniqueSet {α β : Type} (P : Set (α × β)) : Prop :=
  ∀ a a' b, (a, b) ∈ P → (a', b) ∈ P → a = a'

/-- (i) "for every integer x, T_{m,-b}(-x) = -T_{m,b}(x) and
parity(-x) = parity(x); hence word_l^{(m,-b)}(-x) = word_l^{(m,b)}(x)
for every l". -/
def conjugation : Prop :=
  ∀ m b : ℤ, Odd m → 3 ≤ m → Odd b → ∀ x : ℤ,
    mapT m (-b) (-x) = -mapT m b x ∧ parity (-x) = parity x ∧
      ∀ l : ℕ, word m (-b) l (-x) = word m b l x

/-- (ii), the one-step affine identity
"T(s + 2^l t) = T(s) + m^{parity(s)} 2^{l-1} t", for `l ≥ 1`. -/
def oneStepAffine : Prop :=
  ∀ m b : ℤ, Odd m → 3 ≤ m → Odd b → ∀ l : ℕ, 1 ≤ l → ∀ s t : ℤ,
    mapT m b (s + 2 ^ l * t) = mapT m b s + m ^ (parity s : ℕ) * 2 ^ (l - 1) * t

/-- (ii) "word_l descends to residue classes mod 2^l". -/
def classDescent : Prop :=
  ∀ m b : ℤ, Odd m → 3 ≤ m → Odd b → ∀ l : ℕ, ∀ x y : ℤ,
    x ≡ y [ZMOD 2 ^ l] → word m b l x = word m b l y

/-- (ii) "R_l^{(m,b)} is the graph of a function with |R_l| = 2^l". -/
def relGraph : Prop :=
  ∀ m b : ℤ, Odd m → 3 ≤ m → Odd b → ∀ l : ℕ,
    (∀ s : ZMod (2 ^ l), ∃! w : List (Fin 2), (s, w) ∈ rel m b l) ∧
      Nat.card (rel m b l) = 2 ^ l

/-- (ii) "R_l^{(m,-b)} = {(neg_l(s), w) : (s, w) in R_l^{(m,b)}}". -/
def relInvolution : Prop :=
  ∀ m b : ℤ, Odd m → 3 ≤ m → Odd b → ∀ l : ℕ,
    rel m (-b) l = (fun p : ZMod (2 ^ l) × List (Fin 2) => (negl l p.1, p.2)) '' rel m b l

/-- (ii) "neg_l is realized by the 2-state LSB-first letter
transducer", run from state A. -/
def transducerRealizes : Prop :=
  ∀ l : ℕ, ∀ s : ZMod (2 ^ l),
    runT negStep NegState.A (bitsLSB l s.val) = bitsLSB l (negl l s).val

/-- (ii) "acting on the class track with the word track carried
unchanged (neg_l tensor id)": pairwise, and on the encoded relations. -/
def tensorRealizes : Prop :=
  (∀ l : ℕ, ∀ s : ZMod (2 ^ l), ∀ w : List (Fin 2),
    runT tensorStep NegState.A (encode l (s, w)) = encode l (negl l s, w)) ∧
  ∀ m b : ℤ, Odd m → 3 ≤ m → Odd b → ∀ l : ℕ,
    encode l '' rel m (-b) l = runT tensorStep NegState.A '' (encode l '' rel m b l)

/-- (iii), two-sided: "If Psi_l and its converse are BOTH right-unique
then Psi_l is a bijection between the reachable state sets and the
reachable-state counts coincide at length l". -/
def fusionTwoSided : Prop :=
  ∀ (l : ℕ) (S S' : Type) (σ : ZMod (2 ^ l) → S) (σ' : ZMod (2 ^ l) → S'),
    RightUniqueSet (psi l σ σ') → ConverseRightUniqueSet (psi l σ σ') →
      (∃ e : Set.range σ ≃ Set.range σ',
        psi l σ σ' = Set.range fun a : Set.range σ => ((a : S), (e a : S'))) ∧
      Nat.card (Set.range σ) = Nat.card (Set.range σ')

/-- (iii), one-sided: "if only Psi_l is right-unique, it is a surjection
onto the (m,-b) reachable set and gives only >=". -/
def fusionOneSided : Prop :=
  ∀ (l : ℕ) (S S' : Type) (σ : ZMod (2 ^ l) → S) (σ' : ZMod (2 ^ l) → S'),
    RightUniqueSet (psi l σ σ') →
      (∃ f : Set.range σ → Set.range σ', Function.Surjective f ∧
        psi l σ σ' = Set.range fun a : Set.range σ => ((a : S), (f a : S'))) ∧
      Nat.card (Set.range σ') ≤ Nat.card (Set.range σ)

/-- (iii) "count coincidence does not imply fusion": equal reachable
counts with `Psi_l` not right-unique. -/
def fusionConverseFails : Prop :=
  ∃ (l : ℕ) (σ σ' : ZMod (2 ^ l) → ℕ),
    Nat.card (Set.range σ) = Nat.card (Set.range σ') ∧ ¬ RightUniqueSet (psi l σ σ')

/-- The full claim: conjugation, the one-step identity and class
descent, the relation graph and its count, the relation involution, the
transducer and its tensor action, and the sufficient-only fusion
principle with the failure of its converse. -/
def statement : Prop :=
  conjugation ∧ oneStepAffine ∧ classDescent ∧ relGraph ∧ relInvolution ∧
    transducerRealizes ∧ tensorRealizes ∧ fusionTwoSided ∧ fusionOneSided ∧
    fusionConverseFails

end Collatz.L491
