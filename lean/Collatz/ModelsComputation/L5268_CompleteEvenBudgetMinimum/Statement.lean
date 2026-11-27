/-
Collatz/ModelsComputation/L5268_CompleteEvenBudgetMinimum/Statement.lean -- the
statement of claim L5268 (complete inverse minimum with an even budget).

Wiki claim: wiki/theory/models_computation/source_elimination/L5268_complete_even_budget_minimum.
Statement field: For every positive integer z and d>=0, the set of positive odd heads reachable by legal inverse E(z)=2z and O(z)=(2z-1)/3 words with at most d E letters is finite. Its least h+1, denoted F_d(z), is infinity if the set is empty and otherwise is attained at a canonical head with 3 not dividing h+1. With q_j=2^j(z+1)/3^j-1 for 0<=j<=v3(z+1) and B(z)=min{q_j+1:q_j odd}, F_0=B and F_d(z)=min(B(z),min_j F_(d-1)(2q_j)). For q=q_v and s=v3(2q+1), F_1(z)=min(B(z),2^s(2q+1)/3^s) when s>=1 and F_1(z)=B(z) otherwise. For canonical odd q>1 the extra term strictly improves q+1 exactly when q=4 mod9.

Rendering notes:

* A word is a `List Bool` (`false` = the letter E, `true` = the letter O),
  applied to `z` from left to right (the first letter acts first, which
  is the order of "splitting at the first Ebar"). `invStep` is the
  partial letter map: `E z = 2 z` always, and `O z = (2 z - 1) / 3` is
  legal exactly when `3 ∣ 2 z - 1`, i.e. `z % 3 = 2` (then the quotient
  is exact). `run w z` is `none` when some letter is illegal. Starting
  from a positive `z` every value is positive.
* "Positive odd heads reachable from z with at most d E letters" is
  `reach d z`: the odd `h` (odd implies positive) with `run w z = some h`
  for a word `w` with `w.count false ≤ d`; the empty word is allowed,
  so `z` itself is reachable when it is odd.
* `F_d(z)` is `minHead d z`, the infimum of `h + 1` over `reach d z` in
  `ℕ∞`, so the empty set gives `⊤` (infinity). "Is attained at a
  canonical head with `3 ∤ h+1`" is the existence of `h ∈ reach d z`
  with `minHead d z = h + 1` and `¬ 3 ∣ h + 1`.
* `q_j` is `qchain z j = 2^j (z+1) / 3^j - 1` (exact natural division
  for `j ≤ v3(z+1)`), `v3` is `padicValNat 3`, and `B(z)` is `bmin z`,
  the infimum over `0 ≤ j ≤ v3(z+1)` of `q_j + 1` for odd `q_j`
  (`⊤` for even `q_j`, so an empty minimum is infinity).
* The recurrence is stated as `F_0 = B` and, for every `d`, the formula
  for `F_(d+1)` with `min_j` ranging over `0 ≤ j ≤ v3(z+1)`.
* `q = q_v` is `qchain z (padicValNat 3 (z+1))` and `s = v3(2q+1)`;
  `evenTerm q = 2^s (2q+1) / 3^s` is the extra term (exact division).
  The two cases `s ≥ 1` and `s = 0` ("otherwise") are separate
  conjuncts; the minimum in the first is in `ℕ∞`.
* "Canonical odd q > 1" is `Odd q`, `1 < q` and `¬ 3 ∣ q + 1`
  (canonical heads have `3 ∤ q + 1`). "The extra term strictly improves
  `q+1`" is `1 ≤ s` (the term is finite) and `evenTerm q < q + 1`,
  and "exactly when" is the biconditional with `q % 9 = 4`.
-/
import Mathlib

namespace Collatz.L5268

/-- The partial letter map of the legal inverse words: `false` is
`E(z) = 2z` and `true` is `O(z) = (2z-1)/3`, legal when `z % 3 = 2`. -/
def invStep : Bool → ℕ → Option ℕ
  | false, z => some (2 * z)
  | true, z => if z % 3 = 2 then some ((2 * z - 1) / 3) else none

/-- The result of applying a word to `z`, first letter first; `none` if
some letter is illegal. -/
def run : List Bool → ℕ → Option ℕ
  | [], z => some z
  | b :: w, z => (invStep b z).bind (run w)

/-- The positive odd heads reachable from `z` by legal words with at most
`d` letters E. -/
def reach (d z : ℕ) : Set ℕ :=
  {h | Odd h ∧ ∃ w : List Bool, w.count false ≤ d ∧ run w z = some h}

/-- `F_d(z)`: the least `h + 1` over `reach d z`, `⊤` when it is empty. -/
noncomputable def minHead (d z : ℕ) : ℕ∞ :=
  ⨅ h ∈ reach d z, ((h + 1 : ℕ) : ℕ∞)

/-- `q_j = 2^j (z+1) / 3^j - 1`. -/
def qchain (z j : ℕ) : ℕ :=
  2 ^ j * (z + 1) / 3 ^ j - 1

/-- `B(z) = min {q_j + 1 : 0 ≤ j ≤ v3(z+1), q_j odd}`. -/
noncomputable def bmin (z : ℕ) : ℕ∞ :=
  ⨅ j ∈ Finset.range (padicValNat 3 (z + 1) + 1),
    if Odd (qchain z j) then ((qchain z j + 1 : ℕ) : ℕ∞) else ⊤

/-- The extra term `2^s (2q+1) / 3^s` with `s = v3(2q+1)`. -/
def evenTerm (q : ℕ) : ℕ :=
  2 ^ padicValNat 3 (2 * q + 1) * (2 * q + 1) / 3 ^ padicValNat 3 (2 * q + 1)

/-- Finiteness of the reachable set. -/
def finiteness : Prop :=
  ∀ z d : ℕ, 1 ≤ z → (reach d z).Finite

/-- `F_d(z)` is infinity for the empty set and otherwise attained at a
canonical head. -/
def attainment : Prop :=
  ∀ z d : ℕ, 1 ≤ z →
    (reach d z = ∅ → minHead d z = ⊤) ∧
      ((reach d z).Nonempty →
        ∃ h ∈ reach d z, minHead d z = ((h + 1 : ℕ) : ℕ∞) ∧ ¬ 3 ∣ h + 1)

/-- The full recurrence. -/
def recurrence : Prop :=
  ∀ z : ℕ, 1 ≤ z →
    minHead 0 z = bmin z ∧
      ∀ d : ℕ, minHead (d + 1) z =
        min (bmin z)
          (⨅ j ∈ Finset.range (padicValNat 3 (z + 1) + 1),
            minHead d (2 * qchain z j))

/-- The one-doubling specialization. -/
def oneDoubling : Prop :=
  ∀ z : ℕ, 1 ≤ z →
    (1 ≤ padicValNat 3 (2 * qchain z (padicValNat 3 (z + 1)) + 1) →
      minHead 1 z =
        min (bmin z) ((evenTerm (qchain z (padicValNat 3 (z + 1))) : ℕ) : ℕ∞)) ∧
    (padicValNat 3 (2 * qchain z (padicValNat 3 (z + 1)) + 1) = 0 →
      minHead 1 z = bmin z)

/-- The extra term strictly improves `q + 1` exactly when `q ≡ 4 mod 9`. -/
def strictImprovement : Prop :=
  ∀ q : ℕ, Odd q → 1 < q → ¬ 3 ∣ q + 1 →
    ((1 ≤ padicValNat 3 (2 * q + 1) ∧ evenTerm q < q + 1) ↔ q % 9 = 4)

/-- The full claim. -/
def statement : Prop :=
  finiteness ∧ attainment ∧ recurrence ∧ oneDoubling ∧ strictImprovement

end Collatz.L5268
