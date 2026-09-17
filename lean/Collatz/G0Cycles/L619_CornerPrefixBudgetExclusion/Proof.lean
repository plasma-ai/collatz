/-
Collatz/G0Cycles/L619_CornerPrefixBudgetExclusion/Proof.lean
-- kernel proof of L619 (corner-prefix budget exclusion).

The proof only assembles the plain-namespace `CornerPrefixBudget` declarations.
In particular it does not enter any other `Collatz.L<m>` namespace, and the
class-exclusion part consumes closure rather than cycle minimality.
-/
import Collatz.G0Cycles.L619_CornerPrefixBudgetExclusion.Statement

namespace Collatz.L619

open Collatz.CornerPrefixBudget

theorem partA_proof : partA := by
  refine ⟨normalizedY_telescope, ?_, prefixState_budget_spec⟩
  intro x hclose
  have hbudget := closure_budget_identity hclose.1 hclose.2
  refine ⟨hbudget, ?_⟩
  rw [hbudget, cornerThreshold]
  have hdelta : cornerDelta ≠ 0 := ne_of_gt cornerDelta_pos
  have hthree : (3 : ℚ) ^ cornerK ≠ 0 := by positivity
  field_simp [hdelta, hthree]

theorem partB_proof : partB := by
  intro x k hodd hwin hk2 hk122 hclose
  obtain ⟨henvelope, hcap, hinteger⟩ :=
    row461_clause_i hodd hwin hk2 hk122 hclose
  exact ⟨henvelope, corner_envelope_lt_cap hwin.2 hk122, hcap, hinteger⟩

theorem partC_proof : partC := by
  intro representative k hkill y hsame hyodd hwin hk2 hk122 hclose
  exact row461_class_exclusion hsame (by simpa [BudgetKilled] using hkill)
    hyodd hwin hk2 hk122 hclose

theorem partD_proof : partD := by
  intro Γ hΓ x hxΓ hmin hx
  exact row461_clause_ii hΓ hxΓ hmin hx

/-- **L619, kernel proof.** -/
theorem claim : L619.statement :=
  ⟨partA_proof, partB_proof, partC_proof, partD_proof⟩

end Collatz.L619
