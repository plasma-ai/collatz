/-
Collatz/G0Cycles/L619_CornerPrefixBudgetExclusion/Statement.lean
-- statement surface for L619 (corner-prefix budget exclusion).

Wiki claim: collatz/theory/g0_cycles/L619_corner_prefix_budget_exclusion.

Map convention: `collatzT` is the positive shortcut map.  The rational
corner threshold is named `cornerThreshold` so that it is never confused
with the map.  The four named parts below follow the filed theorem in order:
the exact normalized-budget mechanism, the corner cap, the shared-prefix
class exclusion, and the mod-four minimum residue.
-/
import Collatz.G0Cycles.L619_CornerPrefixBudgetExclusion.RowStatement

namespace Collatz.L619

open Collatz.CornerPrefixBudget

/-- The strict integer predicate used to prune a shared-prefix class.
Equality is deliberately not part of this predicate. -/
def BudgetKilled (x k : ℕ) : Prop :=
  (prefixState x k).2 * cornerT0 >
    (cornerD + 1) * 3 ^ (prefixState x k).1

/-- Part (a): the exact `Y_i` telescope, its corner-closure specialization
(in both displayed denominator forms), and the exact `(f,b)` state/sum
binding. -/
def partA : Prop :=
  (∀ x k : ℕ,
      normalizedY x k = (x : ℚ) + 1 + prefixBudget x k) ∧
    (∀ x : ℕ, ClosesAtCorner x →
      prefixBudget x cornerA =
          ((x : ℚ) + 1) * cornerDelta / (3 : ℚ) ^ cornerK ∧
        prefixBudget x cornerA =
          ((x : ℚ) + 1) / cornerThreshold) ∧
    ∀ x k : ℕ,
      (prefixState x k).1 = oddSteps x k ∧
        prefixBudget x k =
          ((prefixState x k).2 : ℚ) /
            (3 : ℚ) ^ (prefixState x k).1

/-- Part (b): row 461 clause (i), with the row's full hypothesis set and every
relation of its displayed chain.  The row states
`B_k <= x/T - 1 + 2^{k-f}(2/3)^K < (D+1)/t_0, equivalently b t_0 < (D+1) 3^f`,
so the conjuncts below are, in order: the envelope, the envelope's own strict
position under the cap (the middle relation of the chain), the rational cap, and
the equivalent integer cap. -/
def partB : Prop :=
  ∀ x k : ℕ,
    x % 2 = 1 →
    InCornerWindow x →
    2 ≤ k → k ≤ 122 →
    ClosesAtCorner x →
      prefixBudget x k ≤
          (x : ℚ) / cornerThreshold - 1 +
            (2 : ℚ) ^ (k - oddSteps x k) *
              (2 / 3 : ℚ) ^ cornerK ∧
        (x : ℚ) / cornerThreshold - 1 +
              (2 : ℚ) ^ (k - oddSteps x k) *
                (2 / 3 : ℚ) ^ cornerK <
            (cornerD + 1 : ℚ) / cornerT0 ∧
        prefixBudget x k < (cornerD + 1 : ℚ) / cornerT0 ∧
        (prefixState x k).2 * cornerT0 <
          (cornerD + 1) * 3 ^ (prefixState x k).1

/-- Part (c): a strict predicate on one representative kills every closing
corner-window orbit element sharing that representative's length-`k` prefix.
No minimality hypothesis occurs here. -/
def partC : Prop :=
  ∀ representative k : ℕ,
    BudgetKilled representative k →
      ∀ y : ℕ,
        SamePrefix representative y k →
        y % 2 = 1 →
        InCornerWindow y →
        2 ≤ k → k ≤ 122 →
        ClosesAtCorner y → False

/-- Part (d): a nontrivial minimum of any shortcut-`T` cycle is odd and
congruent to three modulo four. -/
def partD : Prop :=
  ∀ (Γ : Finset ℕ), IsCycle collatzT Γ →
    ∀ x : ℕ, x ∈ Γ →
      (∀ y ∈ Γ, x ≤ y) → 1 < x →
        x % 2 = 1 ∧ x % 4 = 3

/-- **L619 (corner-prefix budget exclusion).**  The four filed theorem
parts, assembled as named conjuncts in their filed order. -/
def statement : Prop := partA ∧ partB ∧ partC ∧ partD

end Collatz.L619
