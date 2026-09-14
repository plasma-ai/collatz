import Collatz.G0Cycles.L3_CycleProductIdentity.Statement
import Collatz.G0Cycles.L3_CycleProductIdentity.Convergents
import Collatz.G0Cycles.L3_CycleProductIdentity.Negative

/-!
# Registration of the existing five-clause L3 construction

The claim assembles the retained displayed-traversal theorems. The product,
logarithmic, denominator-reduction and negative-count arguments remain in
their existing modules with their original hypotheses.
-/

namespace Collatz.L3

/-- The five clauses, by direct reuse and conjunction of the existing proofs. -/
theorem claim : Collatz.L3.statement :=
  ⟨shortcut_cycle_product_of_traversal,
    fun X n k h hk hkpos hpos =>
      ⟨(shortcut_positive_cycle_of_traversal X n k h hk hkpos hpos).1,
        (shortcut_positive_cycle_of_traversal X n k h hk hkpos hpos).2,
        shortcut_positive_cycle_log_bounds_of_traversal X n k h hk hkpos hpos⟩,
    shortcut_positive_cycle_approximation_of_traversal,
    fun X n k h hk hkpos hpos =>
      ⟨shortcut_positive_cycle_convergent_of_traversal X n k h hk hkpos hpos,
        shortcut_positive_cycle_convergent_of_square_le_min X n k h hk hkpos hpos⟩,
    shortcut_negative_cycle_of_traversal⟩

end Collatz.L3
