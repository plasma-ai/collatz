/-
Collatz/Wall/L284_DiagonalExactMu/Statement.lean -- the statement of
claim L284 (diagonal exact mu).

Wiki claim: wiki/theory/wall/wallk/L284_diagonal_exact_mu.
Statement field: Work in the charter family M_{q,c} at q = 3 (odd step
x -> 3x + c, even step x -> x/2; c = +1 the Collatz side, c = -1
the 3n-1 cousin), in Syracuse block form on odd v:
v -> (3v + c)/2^e with e = v_2(3v + c) >= 1. An INTO-1 odd chain
of depth r is v_0 -> v_1 -> ... -> v_r = 1, all v_t odd
positive, with letters e_t = v_2(3 v_{t-1} + c) and steps
3 v_{t-1} + c = 2^(e_t) v_t; word w = (e_1, ..., e_r) in orbit
order; S_t = e_1 + ... + e_t, E = S_r;
rho(w) = sum_{t=1..r} 3^(r-t) 2^(S_{t-1}); unrolled margin
identity 3^r v_0 + c rho(w) = 2^E. Interior states may equal 1
(forward-orbit convention: the all-ones chain is the 1-loop
ride). The (r, E) cell at sign c is the set of words of depth r
and budget E realized by an INTO-1 chain;
mu_c(r, E) = min rho over the cell. Then for every r >= 1:
(i) the diagonal cell (r, E = r) at c = -1 contains exactly one
word, the all-ones word (1, 1, ..., 1) -- a composition of r
into r parts >= 1 is unique -- realized by v_0 = 1 with the
constant chain v_t = 1 (the T_{-1} 1-loop orbit), and
mu_-(r, r) = rho(all-ones) = 3^r - 2^r. (ii) The realizing chain
of any word is unique: v_0 = (2^E - c rho)/3^r is forced by the
word via the margin identity. (iii) The diagonal cell (r, E = r)
at c = +1 is EMPTY for every r >= 1: the anchor-entry letter at
c = +1 is even (3v + 1 = 2^e with v odd forces 2^e = 1 mod 3,
e even) and the all-ones word needs entry letter 1;
equivalently, v_0 = (2^(r+1) - 3^r)/3^r is a non-integer at
r = 1 and negative for r >= 2. (iv) Ladder rung, exact in both
word-extension forms: mu_-(r+1, r+1) = 3 mu_-(r, r) + 2^r
(append) = 3^r + 2 mu_-(r, r) (prepend). The +-1 diagonal pair
(one-word-realized vs empty) is a per-cell sign read forced by
entry-letter parity. Fences: the closed form is c = -1 only (the
+1 diagonal is empty, not mu-valued); q = 3 only; off-diagonal
cells E > r are not covered; any mu-exact sub-family beyond the
diagonal is a lead, not a claim [map: charter family M_{3,c},
Syracuse block form; the shared tools package fixes the
definitions].

Rendering notes:

* Chains are Wall/Common's `Realized c r v e`: values `v 0, ..., v r`
  odd naturals (hence positive), `v r = 1`, and the exact steps
  `3 v_i + c = 2^(e_i) v_(i+1)` for `i < r`. Since `v (i+1)` is odd,
  the exponent is forced to be `v_2(3 v_i + c)` -- the card's full
  extraction. Interior values may equal 1. Common's step index `i`
  is the card's `t = i + 1`; values `v i` for `i > r` are unread.
  The sign ranges over `c = 1 ∨ c = -1` wherever it is quantified.
* A word of depth r is `w : Fin r → ℕ`, `w ⟨t-1, _⟩ = e_t`, so two
  words are equal exactly when their letters agree. `letters w`
  reads it as Common's letter function (letters past `r` are the
  junk value 0, never read by `Realized`, `wE` or `rho` at depth r).
  The budget `E = S_r` is `budget w = ∑ t, w t`; `rho(w)` is
  Common's `rho r (letters w)`, literally
  `sum_{t=1..r} 3^(r-t) 2^(S_{t-1})` (`rhoOf`).
* The cell is `cell c r E`, the set of depth-r words of budget E
  realized by some chain; `mu c r E` is the ℕ `sInf` of the rho
  values over it (the card's min; `sInf ∅ = 0` is a junk value never
  read, since part (iii) states the +1 diagonal empty rather than
  giving it a value, and the card's fence says the same).
* (i) "contains exactly one word, the all-ones word" is the set
  equation `cell (-1) r r = {ones r}`; the composition clause is
  stated separately (`compositionUnique`); the realization is the
  constant chain `fun _ => 1`; `3^r - 2^r` is read in ℤ.
* (ii) is the margin identity `3^r v_0 + c rho = 2^E` on every
  realized chain (so `v_0 = (2^E - c rho)/3^r`, exact division)
  together with uniqueness of the value track: two chains realizing
  the same word agree at every `i ≤ r`.
* (iii) states the emptiness `cell 1 r r = ∅`; the parity face as
  "every realized c = +1 chain of depth r >= 1 has even entry letter
  `e_r`" (`letters w (r - 1)`, the step into `v_r = 1`), and the
  all-ones word's entry letter is 1; the
  "equivalently" face as the forced start of the all-ones word,
  `2^r - rho(all-ones) = 2^(r+1) - 3^r`, with `3 ∤ 2^2 - 3` at r = 1
  and `2^(r+1) - 3^r < 0` for r >= 2.
* (iv) states both mu identities in ℕ, and the two word-extension
  forms as rho identities on every word: appending the letter 1 at
  the anchor end (`Fin.snoc`) gives `3 rho(w) + 2^E`, prepending it
  at the far end (`Fin.cons`) gives `3^r + 2 rho(w)`; the all-ones
  word extends to the all-ones word either way.
* The "per-cell sign read" sentence and the fences are scope
  remarks; they add no assertion beyond parts (i)-(iv).
-/
import Collatz.Wall.Common
import Mathlib.Data.Fin.Tuple.Basic
import Mathlib.Order.Lattice.Nat
import Mathlib.Data.Set.Image

namespace Collatz.L284

/-- A depth-r word `w = (e_1, ..., e_r)` read as Wall/Common's letter
function: `letters w i = e_(i+1)` for `i < r`, and the junk value 0
past the word (never read at depth r). -/
def letters {r : ℕ} (w : Fin r → ℕ) : ℕ → ℕ :=
  fun i => if h : i < r then w ⟨i, h⟩ else 0

/-- The budget `E = S_r = e_1 + ... + e_r` of a word. -/
def budget {r : ℕ} (w : Fin r → ℕ) : ℕ :=
  ∑ t, w t

/-- `rho(w) = sum_{t=1..r} 3^(r-t) 2^(S_{t-1})`: Wall/Common's `rho`
read on the word's letters. -/
def rhoOf {r : ℕ} (w : Fin r → ℕ) : ℕ :=
  rho r (letters w)

/-- The all-ones word `(1, 1, ..., 1)` of depth r. -/
def ones (r : ℕ) : Fin r → ℕ :=
  fun _ => 1

/-- The `(r, E)` cell at sign `c`: the depth-r words of budget E
realized by an INTO-1 odd chain. -/
def cell (c : ℤ) (r E : ℕ) : Set (Fin r → ℕ) :=
  {w | budget w = E ∧ ∃ v : ℕ → ℕ, Realized c r v (letters w)}

/-- `mu_c(r, E)`: the minimum of rho over the cell (ℕ `sInf`). -/
noncomputable def mu (c : ℤ) (r E : ℕ) : ℕ :=
  sInf (rhoOf '' cell c r E)

/-- (i) "the diagonal cell (r, E = r) at c = -1 contains exactly one
word, the all-ones word": the composition clause, the cell equation,
the realization by the constant chain at 1, and
`mu_-(r, r) = rho(all-ones) = 3^r - 2^r`. -/
def diagonalMinus : Prop :=
  ∀ r : ℕ, 1 ≤ r →
    (∀ w : Fin r → ℕ, (∀ t, 1 ≤ w t) → budget w = r → w = ones r) ∧
    cell (-1) r r = {ones r} ∧
    Realized (-1) r (fun _ => 1) (letters (ones r)) ∧
    mu (-1) r r = rhoOf (ones r) ∧
    ((rhoOf (ones r) : ℕ) : ℤ) = 3 ^ r - 2 ^ r

/-- (ii) "The realizing chain of any word is unique:
v_0 = (2^E - c rho)/3^r is forced by the word via the margin
identity": the margin identity on every realized chain, and any two
chains realizing the same word agree at every state. -/
def chainUnique : Prop :=
  ∀ c : ℤ, c = 1 ∨ c = -1 → ∀ r : ℕ, 1 ≤ r → ∀ (w : Fin r → ℕ) (v : ℕ → ℕ),
    Realized c r v (letters w) →
      (3 : ℤ) ^ r * v 0 + c * rhoOf w = 2 ^ budget w ∧
      ∀ v' : ℕ → ℕ, Realized c r v' (letters w) → ∀ i ≤ r, v' i = v i

/-- (iii) "The diagonal cell (r, E = r) at c = +1 is EMPTY for every
r >= 1": the emptiness, the even anchor-entry letter at c = +1 against
the all-ones entry letter 1, and the forced start
`(2^(r+1) - 3^r)/3^r` of the all-ones word, a non-integer at r = 1
and negative for r >= 2. -/
def diagonalPlusEmpty : Prop :=
  (∀ r : ℕ, 1 ≤ r → cell 1 r r = ∅) ∧
  (∀ r : ℕ, 1 ≤ r → ∀ (w : Fin r → ℕ) (v : ℕ → ℕ),
    Realized 1 r v (letters w) → Even (letters w (r - 1))) ∧
  (∀ r : ℕ, 1 ≤ r → letters (ones r) (r - 1) = 1) ∧
  (∀ r : ℕ, 1 ≤ r → (2 : ℤ) ^ r - 1 * rhoOf (ones r) = 2 ^ (r + 1) - 3 ^ r) ∧
  ¬ (3 : ℤ) ^ 1 ∣ 2 ^ (1 + 1) - 3 ^ 1 ∧
  (∀ r : ℕ, 2 ≤ r → (2 : ℤ) ^ (r + 1) - 3 ^ r < 0)

/-- (iv) "Ladder rung, exact in both word-extension forms":
`mu_-(r+1, r+1) = 3 mu_-(r, r) + 2^r` (append) `= 3^r + 2 mu_-(r, r)`
(prepend), with the two word extensions -- the letter 1 appended at
the anchor end, or prepended at the far end -- as rho identities on
every word, carrying the all-ones word to the all-ones word. -/
def ladderRung : Prop :=
  (∀ r : ℕ, 1 ≤ r →
    mu (-1) (r + 1) (r + 1) = 3 * mu (-1) r r + 2 ^ r ∧
    mu (-1) (r + 1) (r + 1) = 3 ^ r + 2 * mu (-1) r r) ∧
  (∀ r : ℕ, 1 ≤ r → ∀ w : Fin r → ℕ,
    rhoOf (Fin.snoc (α := fun _ => ℕ) w 1) = 3 * rhoOf w + 2 ^ budget w ∧
    rhoOf (Fin.cons (α := fun _ => ℕ) 1 w) = 3 ^ r + 2 * rhoOf w) ∧
  (∀ r : ℕ, 1 ≤ r →
    Fin.snoc (α := fun _ => ℕ) (ones r) 1 = ones (r + 1) ∧
    Fin.cons (α := fun _ => ℕ) 1 (ones r) = ones (r + 1))

/-- The full claim: the one-word c = -1 diagonal with its closed-form
mu, unique realizing chains, the empty c = +1 diagonal, and the exact
ladder rung in both word-extension forms. -/
def statement : Prop :=
  diagonalMinus ∧ chainUnique ∧ diagonalPlusEmpty ∧ ladderRung

end Collatz.L284
