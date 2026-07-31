/-
Row-461-verbatim readings of the L619 stage-1 core.

The stage-1 modules prove each piece of row 461 with the SMALLEST hypothesis set
that carries it, which is a strengthening but makes the row's own sentence hard
to read off.  This module states the row's sentences with the row's own
hypothesis sets, so a statement-fidelity auditor can compare a single
declaration against a single filed sentence.  Where the row carries a hypothesis
the proof does not consume, the hypothesis is still bound (and the unused-
variable linter is silenced for that declaration, with the omission recorded in
the docstring) -- never dropped, because dropping it would silently restate the
row.

Plain declarations only: no `Collatz.L619` claim surface, no `Statement/Proof/
Fidelity`, no pin, no tier assertion.
-/
import Collatz.G0Cycles.L619_CornerPrefixBudgetExclusion.Cap
import Collatz.G0Cycles.L619_CornerPrefixBudgetExclusion.MinimalityResidue

namespace Collatz.CornerPrefixBudget

/-- Row 461's window `(T, X*]`, with `T` the rational corner threshold. -/
def InCornerWindow (x : ℕ) : Prop :=
  cornerThreshold < (x : ℚ) ∧ x ≤ cornerXstar

/-- Row 461's closure condition "the T-orbit closes at the cell -- `T^A(x) = x`
with exactly `K` odd steps among the `A`". -/
def ClosesAtCorner (x : ℕ) : Prop :=
  collatzT^[cornerA] x = x ∧ oddSteps x cornerA = cornerK

set_option linter.unusedVariables false in
/-- **Row 461 clause (i), the row's own hypothesis set.**  For every odd
`x ∈ (T, X*]` whose `T`-orbit closes at the cell and every `2 ≤ k ≤ 122`, the
prefix budget obeys the envelope, the cap, and the integer-state cap.

Recorded omissions: the proof consumes neither `hodd` nor the window's lower
bound nor `2 ≤ k`.  Omitting them would be a strengthening, so they are bound
here rather than dropped. -/
theorem row461_clause_i {x k : ℕ}
    (hodd : x % 2 = 1)
    (hwin : InCornerWindow x)
    (hk2 : 2 ≤ k) (hk122 : k ≤ 122)
    (hclose : ClosesAtCorner x) :
    prefixBudget x k ≤
        (x : ℚ) / cornerThreshold - 1
          + (2 : ℚ) ^ (k - oddSteps x k) * (2 / 3 : ℚ) ^ cornerK
      ∧ prefixBudget x k < (cornerD + 1 : ℚ) / cornerT0
      ∧ (prefixState x k).2 * cornerT0
          < (cornerD + 1) * 3 ^ (prefixState x k).1 := by
  obtain ⟨hlow, hhigh⟩ := hwin
  obtain ⟨hcl, hcount⟩ := hclose
  have hkA : k ≤ cornerA := by
    have h122 : 122 ≤ cornerA := by norm_num [cornerA]
    omega
  exact ⟨prefixBudget_le_corner_envelope hkA hcl hcount,
    prefixBudget_lt_corner_cap hhigh hk122 hcl hcount,
    prefixState_integer_cap hhigh hk122 hcl hcount⟩

/-- **The row's "equivalently".**  Row 461 states the cap as
`B_k < (D+1)/t0, equivalently b·t0 < (D+1)·3^f`.  The stage-1 core proves each
side; the row asserts they are the same statement, so the equivalence is proved
here.  Unconditional: it is pure algebra on the state/sum binding. -/
theorem prefixBudget_lt_cap_iff_integer_cap (x k : ℕ) :
    prefixBudget x k < (cornerD + 1 : ℚ) / cornerT0
      ↔ (prefixState x k).2 * cornerT0
          < (cornerD + 1) * 3 ^ (prefixState x k).1 := by
  rw [(prefixState_budget_spec x k).2]
  have hthree : (0 : ℚ) < (3 : ℚ) ^ (prefixState x k).1 := by positivity
  have ht0 : (0 : ℚ) < cornerT0 := by norm_num [cornerT0]
  rw [div_lt_div_iff₀ hthree ht0]
  constructor
  · intro h; exact_mod_cast h
  · intro h; exact_mod_cast h

set_option linter.unusedVariables false in
/-- **Row 461's class-exclusion sentence, the row's own hypothesis set.**  A
strict `b·t0 > (D+1)·3^f` on one representative of a shared-prefix class kills
every member of the class that lies in the window and closes at the cell.

Because minimality is never consumed, this excludes cycle ELEMENTS, not merely
cycle minima: `ClosesAtCorner y` is exactly "y is an element of a `T`-cycle at
the corner cell".

Recorded omissions: `hyodd`, the window's lower bound, and `2 ≤ k` are not
consumed. -/
theorem row461_class_exclusion {representative y k : ℕ}
    (hsame : SamePrefix representative y k)
    (hstrict : (cornerD + 1) * 3 ^ (prefixState representative k).1
        < (prefixState representative k).2 * cornerT0)
    (hyodd : y % 2 = 1)
    (hwin : InCornerWindow y)
    (hk2 : 2 ≤ k) (hk122 : k ≤ 122)
    (hclose : ClosesAtCorner y) : False :=
  strict_prefix_predicate_excludes_corner_closure hsame hwin.2 hk122
    hclose.1 hclose.2 hstrict

/-- **Row 461 clause (ii), the enumeration warrant.**  A nontrivial `T`-cycle
minimum `x > 1` is odd with `x ≡ 3 (mod 4)`; so the class enumeration over
`x ≡ 3 (mod 4)` prefixes loses no corner-cell cycle minimum. -/
theorem row461_clause_ii {Γ : Finset ℕ} (hΓ : IsCycle collatzT Γ)
    {x : ℕ} (hxΓ : x ∈ Γ) (hmin : ∀ y ∈ Γ, x ≤ y) (hx : 1 < x) :
    x % 2 = 1 ∧ x % 4 = 3 := by
  have h := cycle_min_three_mod_four hΓ hxΓ hmin hx
  exact ⟨by omega, h⟩

-- Equality `b·t0 = (D+1)·3^f` is deliberately not excluded: `hstrict` above is
-- the strict inequality, and no declaration in this file or in the stage-1 core
-- derives a contradiction from the equality case.

end Collatz.CornerPrefixBudget
