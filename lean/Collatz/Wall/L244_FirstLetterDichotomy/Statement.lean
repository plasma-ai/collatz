/-
Collatz/Wall/L244_FirstLetterDichotomy/Statement.lean -- the
statement of claim L244 (first-letter dichotomy: 2-adic neighbor
valuations of odd qv).

Wiki claim: collatz/theory/wall/wallb/d1/L244_first_letter_dichotomy.
Statement field: over the integers: for odd v and odd q >= 3,
EXACTLY ONE of v_2(qv + 1), v_2(qv - 1) equals 1, where "exactly
one" is the explicit disjunction (A and not B) or (B and not A).
Companion OWNER form: for c in {+1, -1}, v_2(qv + c) = 1 <-> c ==
2 - qv (mod 4) (the ownership-collapse congruence: the owning sign
is determined by qv mod 4). Both statements unfold to padicValInt 2
(mathlib) plus integer hypotheses ONLY -- no orbit semantics; the
hypotheses are satisfiable (q = 3, v = 1) and the quantifiers
genuine. [map: 2-adic neighbor valuations of odd qv]

Rendering notes:

* v_2 is `padicValInt 2`; q and v range over odd integers with
  q >= 3, both signs of v included (oddness as `% 2 = 1`, which on
  ℤ excludes negatives' `-1` residue only in Lean's `emod`
  convention -- `(-3) % 2 = 1` in ℤ, so both signs of v genuinely
  satisfy the hypothesis).
* "Exactly one" is delivered as the explicit disjunction
  (A ∧ ¬B) ∨ (B ∧ ¬A), not a propositional `Xor'` -- a disclosed,
  intentional deviation of form, not content (the card carries the
  disclosure).
* The owner congruence `c ≡ 2 - qv (mod 4)` is `Int.ModEq 4`
  (`[ZMOD 4]`).
* The two displays are the named parts `dichotomy` and `owner`; the
  card names the delivering declarations, which live beside this
  statement in this folder's `NeighborValuations.lean` vocabulary
  leaf (`Collatz.wallFirstLetter_dichotomy` /
  `Collatz.wallFirstLetter_owner`).
-/
import Mathlib.NumberTheory.Padics.PadicVal.Basic
import Mathlib.Data.Int.ModEq

namespace Collatz.L244

/-! ### The named statement parts -/

/-- **Part 1 (the dichotomy)**: for odd `v` and odd `q ≥ 3`, exactly
one of `v_2(qv + 1)`, `v_2(qv - 1)` equals 1 -- "exactly one" as the
explicit disjunction. -/
def dichotomy : Prop :=
  ∀ q v : ℤ, 3 ≤ q → q % 2 = 1 → v % 2 = 1 →
    (padicValInt 2 (q * v + 1) = 1 ∧ ¬ padicValInt 2 (q * v - 1) = 1) ∨
      (padicValInt 2 (q * v - 1) = 1 ∧ ¬ padicValInt 2 (q * v + 1) = 1)

/-- **Part 2 (the owner form)**: for a sign `c ∈ {+1, -1}`, the
neighbor `qv + c` has `v_2 = 1` exactly when `c ≡ 2 - qv (mod 4)` --
the ownership-collapse congruence: the owning sign is determined by
`qv mod 4`. -/
def owner : Prop :=
  ∀ q v c : ℤ, 3 ≤ q → q % 2 = 1 → v % 2 = 1 → (c = 1 ∨ c = -1) →
    (padicValInt 2 (q * v + c) = 1 ↔ c ≡ 2 - q * v [ZMOD 4])

/-- **L244 (first-letter dichotomy).** For odd `v` and odd `q ≥ 3`,
exactly one of the neighbors `qv ± 1` carries 2-adic valuation
exactly 1, and the owning sign is read off `qv mod 4`. -/
def statement : Prop :=
  dichotomy ∧ owner

end Collatz.L244
