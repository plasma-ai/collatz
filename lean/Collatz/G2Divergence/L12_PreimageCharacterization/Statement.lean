/-
Collatz/G2Divergence/L12_PreimageCharacterization/Statement.lean -- the
statement of claim L12 (preimage characterization).

Wiki claim: wiki/theory/g2_divergence/c1/L12_preimage_characterization.
Statement field: Let C be the charter map on Z_{>=1}: C(n) = n/2 for even n,
3n+1 for odd n. For every m in Z_{>=1}, the set of C-preimages of m in
Z_{>=1} is {2m} if m != 4 (mod 6), and {2m, (m-1)/3} if
m == 4 (mod 6); in the latter case (m-1)/3 is an odd positive
integer distinct from 2m. Consequently: (A) every m has exactly
one or exactly two preimages, and branching in the backward C-tree
occurs exactly at nodes m == 4 (mod 6) -- such nodes are even and
== 1 (mod 3); odd nodes and multiples of 3 never branch. (B) For
m == 4 (mod 6) with odd preimage n = (m-1)/3, the residue n mod 6
is determined by m mod 18: m == 4, 10, 16 (mod 18) give
n == 1, 3, 5 (mod 6) respectively. [map: C]

Rendering notes:

* `C` is the corpus charter map `collatzC` on `ℕ`; `Z_{>=1}` is
  `{n : ℕ | 1 ≤ n}`, so the preimage set of `m` is
  `preimages m = {n : ℕ | 1 ≤ n ∧ collatzC n = m}`, and every `m` is
  quantified with `1 ≤ m`.
* `(m-1)/3` is ℕ subtraction and division. In the case `m % 6 = 4` it
  is exact, and "is an ... integer" is rendered as the exactness
  `3 * ((m - 1) / 3) + 1 = m`; "odd positive" is `Odd` and `1 ≤`, and
  "distinct from 2m" is `≠ 2 * m`.
* "Exactly one or exactly two preimages" is
  `(preimages m).ncard = 1 ∨ (preimages m).ncard = 2` (`ncard` is 0 on
  an infinite set, so either value also forces finiteness).
* "Backward C-tree" is undefined on the card (the preimage graph of C
  contains the cycle 1 -> 4 -> 2 -> 1); following Corollary A of the
  proof, "branching at node m" is read as "m has two preimages",
  `(preimages m).ncard = 2`, and "never branch" as
  `(preimages m).ncard = 1`.
* "Such nodes are even and == 1 (mod 3)" is stated as
  `m % 6 = 4 → m % 2 = 0 ∧ m % 3 = 1`; "odd nodes and multiples of 3
  never branch" quantifies over every `m ≥ 1` with `m % 2 = 1` or
  `m % 3 = 0`.
* (B) "determined by m mod 18" is rendered by its explicit table: the
  three residues `m % 18 = 4, 10, 16` give `((m - 1) / 3) % 6 = 1, 3, 5`.
  That these are the only residues of `m ≡ 4 (mod 6)` mod 18 is stated
  as the disjunction `m % 18 = 4 ∨ m % 18 = 10 ∨ m % 18 = 16`, so the
  table covers every case.
-/
import Mathlib.Data.Set.Card
import Collatz.Core

namespace Collatz.L12

/-- The set of C-preimages of `m` in `Z_{>=1}`:
`{n ≥ 1 | C(n) = m}`. -/
def preimages (m : ℕ) : Set ℕ :=
  {n : ℕ | 1 ≤ n ∧ collatzC n = m}

/-- "the set of C-preimages of m in Z_{>=1} is {2m} if m != 4 (mod 6),
and {2m, (m-1)/3} if m == 4 (mod 6); in the latter case (m-1)/3 is an
odd positive integer distinct from 2m". -/
def preimageSets : Prop :=
  ∀ m : ℕ, 1 ≤ m →
    (m % 6 ≠ 4 → preimages m = {2 * m}) ∧
    (m % 6 = 4 →
      preimages m = {2 * m, (m - 1) / 3} ∧
      3 * ((m - 1) / 3) + 1 = m ∧ Odd ((m - 1) / 3) ∧ 1 ≤ (m - 1) / 3 ∧
      (m - 1) / 3 ≠ 2 * m)

/-- (A) "every m has exactly one or exactly two preimages, and
branching in the backward C-tree occurs exactly at nodes
m == 4 (mod 6) -- such nodes are even and == 1 (mod 3); odd nodes and
multiples of 3 never branch". -/
def branching : Prop :=
  ∀ m : ℕ, 1 ≤ m →
    ((preimages m).ncard = 1 ∨ (preimages m).ncard = 2) ∧
    ((preimages m).ncard = 2 ↔ m % 6 = 4) ∧
    (m % 6 = 4 → m % 2 = 0 ∧ m % 3 = 1) ∧
    (m % 2 = 1 ∨ m % 3 = 0 → (preimages m).ncard = 1)

/-- (B) "For m == 4 (mod 6) with odd preimage n = (m-1)/3, the residue
n mod 6 is determined by m mod 18: m == 4, 10, 16 (mod 18) give
n == 1, 3, 5 (mod 6) respectively". -/
def residueTransition : Prop :=
  ∀ m : ℕ, 1 ≤ m → m % 6 = 4 →
    (m % 18 = 4 ∨ m % 18 = 10 ∨ m % 18 = 16) ∧
    (m % 18 = 4 → ((m - 1) / 3) % 6 = 1) ∧
    (m % 18 = 10 → ((m - 1) / 3) % 6 = 3) ∧
    (m % 18 = 16 → ((m - 1) / 3) % 6 = 5)

/-- The full claim: the exact preimage sets with the odd preimage's
properties, the branching classification (A), and the mod-18
residue transition (B). -/
def statement : Prop :=
  preimageSets ∧ branching ∧ residueTransition

end Collatz.L12
