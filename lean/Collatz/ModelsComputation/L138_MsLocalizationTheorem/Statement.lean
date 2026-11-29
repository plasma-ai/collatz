/-
Collatz/ModelsComputation/L138_MsLocalizationTheorem/Statement.lean --
the statement of claim L138 (MS localization theorem), whole statement.

Wiki claim: wiki/theory/models_computation/L138_ms_localization_theorem.
Statement field: Fix De Mol's 2-tag system D (deletion number 2; productions
a -> bc, b -> a, c -> aaa), the encoding E(n) = a^n of n >= 1,
and the invariant language R = a*(bc)* U (bc)*a* U c(bc)*a* with
its canonical parses S1(i, j) = a^i (bc)^j, S2(j, i) = (bc)^j a^i,
S3(j, i) = c (bc)^j a^i (pure words canonical as S1(i, 0) = a^i
and S2(j, 0) = (bc)^j). Name the seven stepping sub-rows: T1:
S1(i >= 3, j) -> S1(i-2, j+1); T2: S1(2, j) -> S2(j+1, 0); T3:
S1(1, j >= 1) -> S3(j, 0); T4: S2(j >= 2, i) -> S2(j-1, i+1); T5:
S2(1, i) -> S1(i+1, 0); T6: S3(j >= 1, i) -> S3(j-1, i+3); T7:
S3(0, i >= 1) -> S1(i+2, 0); weak rows are T1, T2, T3, T4, T6 and
strict rows are T5, T7 (the unique re-entries into pure-a words).
An MS certificate is a map Phi: R -> (W', <') into a well-founded
strict order, non-increasing at every application of a weak row
and strictly decreasing at every application of a strict row. Let
T be the shortcut map on Z_{>=1}: T(n) = n/2 for even n,
(3n + 1)/2 for odd n. THEOREM: for every well-founded strict
order (W, <) and every map phi: Z_{>=1} -> W, the following are
equivalent. (1) There exist a well-founded order (W', <'), an
order-embedding iota: W -> W', and an MS certificate
Phi: R -> W' with boundary trajectory Phi(S1(n, 0)) =
iota(phi(n)) for all n >= 1. (2) phi(n) > phi(T(n)) for every
n >= 2. Moreover (1) is witnessed explicitly with
W' = W x {0, 1} ordered lexicographically and iota(w) = (w, 0).
COROLLARY (shape localization): for any property P of maps from
Z_{>=1} to well-founded orders, an MS certificate whose boundary
trajectory has property P (up to the embedding iota) exists iff
some phi with property P satisfies phi(n) > phi(T(n)) for all
n >= 2. COROLLARY (margin/Q form): if phi: Z_{>=1} -> Q_{>=0}
satisfies phi(n) >= phi(T(n)) + 1 for all n >= 2 then there is an
MS certificate with values in Q_{>=0} and boundary trajectory
2 phi; conversely an MS certificate with values in Q_{>=0} whose
boundary trajectory has image with common denominator N yields,
after scaling by N, an integer-valued phi with
phi(n) >= phi(T(n)) + 1. COROLLARY (D' mirror): for the 3n-1 rig
D' (productions a -> cb, b -> a, c -> aaa; encoding
E(n) = a^(n-1); same sub-row structure with strict rows T5':
S2(1, i) -> S1(i+3, 0) and T7': S3(0, i >= 1) -> S1(i, 0)), the
MS class of D' is EMPTY: no macro-step certificate exists.
[map: shortcut T]

Rendering notes:

* The machine D is L17's rendered machine (`Sym`, `Word`, `tagStep`,
  `encode`, `bcRep`, `PureA`) and R, S1/S2/S3 are L18's (`InR`,
  `shapeS1`, `shapeS2`, `shapeS3`), imported unchanged; T is Core's
  `collatzT`. `phi : Z_{>=1} -> W` is `φ : ℕ → W` with the value at 0
  never read.
* The two systems share their sub-row structure, so it is one
  structure `Rig`: its three shape functions plus the four constants
  where the rigs differ (the T4 and T6 `i`-increments and the T5, T7
  re-entry constants). `rigD` is D (T4 +1, T6 +3, T5 -> S1(i+1, 0),
  T7 -> S1(i+2, 0)) exactly as the statement names the rows; `rigD'`
  is D' on the shapes S1'(i, j) = a^i (cb)^j, S2'(j, i) = (cb)^j a^i,
  S3'(j, i) = b (cb)^j a^i with T4' +3, T6' +1, T5' -> S1(i+3, 0),
  T7' -> S1(i, 0) (the T4/T6 increment swap of the card's proof; the
  rest of the D' structure is "same"). A row application is a pair of
  words (w, w') related by the row's parametrized shapes with its
  side condition; weak rows are T1, T2, T3, T4, T6 and strict rows T5,
  T7. `RowsAreSteps` ties each rig's rows to its own tag step
  (`tagStep` for D, `tagStep'` of the productions a -> cb, b -> a,
  c -> aaa for D'), and `ReEntry` is the parenthetical "the unique
  re-entries into pure-a words": strict rows leave a non-pure word
  and arrive at a pure-a word, weak rows never arrive at one.
* An MS certificate is `Φ : Word → W'` with the two row conditions;
  the rows only ever mention words of R, so a map defined on R and
  one defined on all words with the same values on R are the same
  data (R is nonempty, so W' is nonempty). "Non-increasing" is
  `Φ w' = Φ w ∨ r' (Φ w') (Φ w)`: the weak order x >= y derived
  from the strict order. A "well-founded strict order" is
  `WFStrictOrder`: `IsStrictOrder` and `WellFounded`, on a relation
  `r : W → W → Prop` for `W : Type`; an order-embedding is Mathlib's
  relation embedding `r ↪r r'` (injective, `r a b ↔ r' (ι a) (ι b)`).
  "phi(n) > phi(T n)" is `r (φ (collatzT n)) (φ n)`.
* Part `explicitWitness` states "(1) is witnessed explicitly" as: for
  any `φ` with (2), `lexRel r` (the lexicographic order on
  `W × Bool`, `false < true`, i.e. 0 < 1) is a well-founded strict
  order and carries an embedding `ι w = (w, false)` and a certificate
  with boundary trajectory `ι ∘ φ`.
* Part `shapeLocalization`: a property `P` of a boundary map is a
  predicate on triples `(W, r, φ)` (`W : Type`); "has property P up to
  the embedding" is read as: `P` holds of the preimage map `φ` of the
  trajectory `ι ∘ φ`.
* Part `marginForward` / `marginConverse`: "MS certificate with
  values in Q_{>=0}" is `QCert`: `Φ : Word → ℚ`, nonnegative on R, an
  MS certificate for `<` on ℚ, whose image of R is well-founded
  (`Set.IsWF`) -- the sense in which an unrestricted rational
  certificate lies "into a well-founded order" is on its image.
  "Boundary trajectory 2 phi" is `Φ (encode n) = 2 * φ n` for n >= 1;
  "image has common denominator N" is `∃ k : ℤ, Φ (encode n) = k / N`
  with `N ≥ 1`, for every n >= 1, and "scaling by N" is
  `(φ n : ℚ) = N * Φ (encode n)` with `φ : ℕ → ℤ`. The hypothesis
  `φ : Z_{>=1} -> Q_{>=0}` is `0 ≤ φ n` for n >= 1.
* Part `dPrimeEmpty`: no `Φ : Word → W'` is an MS certificate for D'
  into any well-founded strict order; no boundary condition is
  involved, so the encoding E'(n) = a^(n-1) is not read.
-/
import Collatz.ModelsComputation.L18_RegularOverApproximation.Statement
import Mathlib.Order.RelIso.Basic
import Mathlib.Order.WellFoundedSet
import Mathlib.Data.Rat.Defs
import Mathlib.Algebra.Order.Field.Rat

namespace Collatz.L138

open L17 (Sym Word tagStep encode bcRep PureA)
open L18 (shapeS1 shapeS2 shapeS3 InR)

/-! ## The rigs D and D': shapes and sub-rows -/

/-- The block (cb)^k of the rig D'. -/
def cbRep : ℕ → Word
  | 0 => []
  | k + 1 => .c :: .b :: cbRep k

/-- The productions of the 3n-1 rig D': a -> cb, b -> a, c -> aaa. -/
def production' : Sym → Word
  | .a => [.c, .b]
  | .b => [.a]
  | .c => [.a, .a, .a]

/-- One step of D' (deletion number 2): a word of length < 2 is
halted; otherwise delete the first two symbols and append the head
symbol's production. -/
def tagStep' : Word → Option Word
  | s :: _ :: w => some (w ++ production' s)
  | _ => none

/-- The shared sub-row structure of D and D': the three canonical
shapes S1(i, j), S2(j, i), S3(j, i), the `i`-increments of T4 and T6,
and the constants of the re-entry rows T5 and T7. -/
structure Rig where
  /-- `S1(i, j)`. -/
  s1 : ℕ → ℕ → Word
  /-- `S2(j, i)`. -/
  s2 : ℕ → ℕ → Word
  /-- `S3(j, i)`. -/
  s3 : ℕ → ℕ → Word
  /-- The increment of `i` in T4. -/
  inc4 : ℕ
  /-- The increment of `i` in T6. -/
  inc6 : ℕ
  /-- T5 arrives at `S1(i + re5, 0)`. -/
  re5 : ℕ
  /-- T7 arrives at `S1(i + re7, 0)`. -/
  re7 : ℕ

/-- De Mol's system D: S1(i, j) = a^i (bc)^j, S2(j, i) = (bc)^j a^i,
S3(j, i) = c (bc)^j a^i; T4: S2(j-1, i+1), T6: S3(j-1, i+3),
T5: S1(i+1, 0), T7: S1(i+2, 0). -/
def rigD : Rig where
  s1 := shapeS1
  s2 := shapeS2
  s3 := shapeS3
  inc4 := 1
  inc6 := 3
  re5 := 1
  re7 := 2

/-- The 3n-1 rig D': S1'(i, j) = a^i (cb)^j, S2'(j, i) = (cb)^j a^i,
S3'(j, i) = b (cb)^j a^i; T4': S2(j-1, i+3), T6': S3(j-1, i+1),
T5': S1(i+3, 0), T7': S1(i, 0). -/
def rigD' : Rig where
  s1 := fun i j => encode i ++ cbRep j
  s2 := fun j i => cbRep j ++ encode i
  s3 := fun j i => Sym.b :: (cbRep j ++ encode i)
  inc4 := 3
  inc6 := 1
  re5 := 3
  re7 := 0

namespace Rig

/-- T1: S1(i >= 3, j) -> S1(i-2, j+1). -/
def T1 (R : Rig) (w w' : Word) : Prop :=
  ∃ i j : ℕ, 3 ≤ i ∧ w = R.s1 i j ∧ w' = R.s1 (i - 2) (j + 1)

/-- T2: S1(2, j) -> S2(j+1, 0). -/
def T2 (R : Rig) (w w' : Word) : Prop :=
  ∃ j : ℕ, w = R.s1 2 j ∧ w' = R.s2 (j + 1) 0

/-- T3: S1(1, j >= 1) -> S3(j, 0). -/
def T3 (R : Rig) (w w' : Word) : Prop :=
  ∃ j : ℕ, 1 ≤ j ∧ w = R.s1 1 j ∧ w' = R.s3 j 0

/-- T4: S2(j >= 2, i) -> S2(j-1, i + inc4). -/
def T4 (R : Rig) (w w' : Word) : Prop :=
  ∃ j i : ℕ, 2 ≤ j ∧ w = R.s2 j i ∧ w' = R.s2 (j - 1) (i + R.inc4)

/-- T5: S2(1, i) -> S1(i + re5, 0). -/
def T5 (R : Rig) (w w' : Word) : Prop :=
  ∃ i : ℕ, w = R.s2 1 i ∧ w' = R.s1 (i + R.re5) 0

/-- T6: S3(j >= 1, i) -> S3(j-1, i + inc6). -/
def T6 (R : Rig) (w w' : Word) : Prop :=
  ∃ j i : ℕ, 1 ≤ j ∧ w = R.s3 j i ∧ w' = R.s3 (j - 1) (i + R.inc6)

/-- T7: S3(0, i >= 1) -> S1(i + re7, 0). -/
def T7 (R : Rig) (w w' : Word) : Prop :=
  ∃ i : ℕ, 1 ≤ i ∧ w = R.s3 0 i ∧ w' = R.s1 (i + R.re7) 0

/-- The weak rows T1, T2, T3, T4, T6. -/
def Weak (R : Rig) (w w' : Word) : Prop :=
  R.T1 w w' ∨ R.T2 w w' ∨ R.T3 w w' ∨ R.T4 w w' ∨ R.T6 w w'

/-- The strict rows T5, T7. -/
def Strict (R : Rig) (w w' : Word) : Prop :=
  R.T5 w w' ∨ R.T7 w w'

end Rig

/-! ## Orders and macro-step certificates -/

/-- A well-founded strict order. -/
def WFStrictOrder {W : Type} (r : W → W → Prop) : Prop :=
  IsStrictOrder W r ∧ WellFounded r

/-- An MS certificate for the rig `R` into the order `r'`: non-increasing
at every application of a weak row, strictly decreasing at every
application of a strict row. -/
def MSCert {W' : Type} (R : Rig) (r' : W' → W' → Prop) (Φ : Word → W') : Prop :=
  (∀ w w' : Word, R.Weak w w' → Φ w' = Φ w ∨ r' (Φ w') (Φ w)) ∧
  (∀ w w' : Word, R.Strict w w' → r' (Φ w') (Φ w))

/-- Condition (1) of the theorem for `(W, r, φ)`: an order-embedding
into a well-founded strict order `(W', r')` and a D-certificate with
boundary trajectory `ι ∘ φ`. -/
def HasMSCert {W : Type} (r : W → W → Prop) (φ : ℕ → W) : Prop :=
  ∃ (W' : Type) (r' : W' → W' → Prop), WFStrictOrder r' ∧
    ∃ (ι : r ↪r r') (Φ : Word → W'),
      MSCert rigD r' Φ ∧ ∀ n : ℕ, 1 ≤ n → Φ (encode n) = ι (φ n)

/-- Condition (2) of the theorem: `φ n > φ (T n)` for every `n >= 2`. -/
def Descends {W : Type} (r : W → W → Prop) (φ : ℕ → W) : Prop :=
  ∀ n : ℕ, 2 ≤ n → r (φ (collatzT n)) (φ n)

/-- The lexicographic order on `W × {0, 1}` (`false < true`). -/
def lexRel {W : Type} (r : W → W → Prop) : W × Bool → W × Bool → Prop :=
  fun p q => r p.1 q.1 ∨ (p.1 = q.1 ∧ p.2 = false ∧ q.2 = true)

/-- An MS certificate with values in `Q_{>=0}`: nonnegative on R, an
MS certificate for `<` on `ℚ`, with well-founded image of R. -/
def QCert (Φ : Word → ℚ) : Prop :=
  (∀ w : Word, InR w → 0 ≤ Φ w) ∧ MSCert rigD (· < ·) Φ ∧
    (Φ '' {w : Word | InR w}).IsWF

/-! ## The statement parts -/

/-- **Part 1 (the sub-rows).** Each rig's rows are steps of its own
tag system, and the strict rows are the unique re-entries into pure-a
words. -/
def subRows : Prop :=
  (∀ w w' : Word, (rigD.Weak w w' ∨ rigD.Strict w w') → tagStep w = some w') ∧
  (∀ w w' : Word, (rigD'.Weak w w' ∨ rigD'.Strict w w') → tagStep' w = some w') ∧
  (∀ R : Rig, R = rigD ∨ R = rigD' →
    (∀ w w' : Word, R.Weak w w' → ¬ PureA w') ∧
    (∀ w w' : Word, R.Strict w w' → ¬ PureA w ∧ PureA w'))

/-- **Part 2 (the theorem).** For every well-founded strict order
`(W, r)` and map `φ`, an MS certificate with boundary trajectory
`ι ∘ φ` exists iff `φ n > φ (T n)` for all `n >= 2`. -/
def localization : Prop :=
  ∀ (W : Type) (r : W → W → Prop), WFStrictOrder r →
    ∀ φ : ℕ → W, HasMSCert r φ ↔ Descends r φ

/-- **Part 3 (explicit witness).** Under (2), (1) is witnessed with
`W' = W × {0, 1}` lexicographic and `ι w = (w, 0)`. -/
def explicitWitness : Prop :=
  ∀ (W : Type) (r : W → W → Prop), WFStrictOrder r →
    ∀ φ : ℕ → W, Descends r φ →
      WFStrictOrder (lexRel r) ∧
        ∃ ι : r ↪r lexRel r, (∀ w, ι w = (w, false)) ∧
          ∃ Φ : Word → W × Bool,
            MSCert rigD (lexRel r) Φ ∧ ∀ n : ℕ, 1 ≤ n → Φ (encode n) = ι (φ n)

/-- **Part 4 (shape localization).** For every property `P` of maps
into well-founded orders, a certificate whose boundary trajectory has
property `P` exists iff some `φ` with property `P` satisfies (2). -/
def shapeLocalization : Prop :=
  ∀ P : (W : Type) → (W → W → Prop) → (ℕ → W) → Prop,
    (∃ (W : Type) (r : W → W → Prop), WFStrictOrder r ∧
        ∃ φ : ℕ → W, P W r φ ∧ HasMSCert r φ) ↔
      (∃ (W : Type) (r : W → W → Prop), WFStrictOrder r ∧
        ∃ φ : ℕ → W, P W r φ ∧ Descends r φ)

/-- **Part 5 (margin form, forward).** A map `φ` into `Q_{>=0}` with
margin 1 gives a `Q_{>=0}`-valued MS certificate with boundary
trajectory `2 φ`. -/
def marginForward : Prop :=
  ∀ φ : ℕ → ℚ, (∀ n : ℕ, 1 ≤ n → 0 ≤ φ n) →
    (∀ n : ℕ, 2 ≤ n → φ (collatzT n) + 1 ≤ φ n) →
      ∃ Φ : Word → ℚ, QCert Φ ∧ ∀ n : ℕ, 1 ≤ n → Φ (encode n) = 2 * φ n

/-- **Part 6 (margin form, converse).** A `Q_{>=0}`-valued MS
certificate whose boundary values have common denominator `N` scales
by `N` to an integer-valued `φ` with margin 1. -/
def marginConverse : Prop :=
  ∀ Φ : Word → ℚ, QCert Φ → ∀ N : ℕ, 1 ≤ N →
    (∀ n : ℕ, 1 ≤ n → ∃ k : ℤ, Φ (encode n) = k / N) →
      ∃ φ : ℕ → ℤ, (∀ n : ℕ, 1 ≤ n → (φ n : ℚ) = N * Φ (encode n)) ∧
        ∀ n : ℕ, 2 ≤ n → φ (collatzT n) + 1 ≤ φ n

/-- **Part 7 (D' mirror).** The MS class of D' is empty: no map into
any well-founded strict order is an MS certificate for D'. -/
def dPrimeEmpty : Prop :=
  ∀ (W' : Type) (r' : W' → W' → Prop), WFStrictOrder r' →
    ¬ ∃ Φ : Word → W', MSCert rigD' r' Φ

/-- **L138 (MS localization theorem, whole statement).** The sub-rows
of D and D' are their tag steps with the strict rows the unique
re-entries; a boundary trajectory is realized by a D-certificate iff
it strictly descends along T (witnessed on `W × {0, 1}`), whence the
shape-localization and margin/Q corollaries; and the MS class of D'
is empty. -/
def statement : Prop :=
  subRows ∧ localization ∧ explicitWitness ∧ shapeLocalization ∧
    marginForward ∧ marginConverse ∧ dPrimeEmpty

end Collatz.L138
