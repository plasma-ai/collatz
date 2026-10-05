import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Fidelity

/- Grader diagnostic: mutation M3 changes syntax but not the numerical value.
   This is not a proof of the L715 count or of its constant correspondence. -/
namespace Collatz.L715.GraderDiagnostics

theorem case3_floor_redundant (Aweight Pmax P S0 bad : ℕ) :
    max 1 (max (renewalCase3Scale Aweight Pmax P S0) bad) =
      max (renewalCase3Scale Aweight Pmax P S0) bad := by
  apply max_eq_right
  have h : 1 ≤ renewalCase3Scale Aweight Pmax P S0 := by
    unfold renewalCase3Scale
    omega
  exact h.trans (le_max_left _ _)

end Collatz.L715.GraderDiagnostics

#print axioms Collatz.L715.GraderDiagnostics.case3_floor_redundant
#print axioms Collatz.L715.Fidelity.statement_iff_native_shape
#print axioms Collatz.L715.Fidelity.statement_iff_spec
#print axioms Collatz.L715.Fidelity.countBelow_eq
#print axioms Collatz.L715.Fidelity.ten48_of_sharp
#print axioms Collatz.L715.Fidelity.not_fastConvergent_27
#print axioms Collatz.L715.Fidelity.collatzC_eq_step
#check Collatz.L715.Fidelity.statement_iff_spec
#check Collatz.L715.Fidelity.corollary12_of_statement
