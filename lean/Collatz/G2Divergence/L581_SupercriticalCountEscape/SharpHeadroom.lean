import Collatz.G2Divergence.L581_SupercriticalCountEscape.GlobalCapSharp
import Mathlib.Analysis.SpecialFunctions.Exp

namespace Collatz

/-- `4/3 < e^{1/3}`, from the strict tangent-line bound `x + 1 < exp x`. -/
theorem l581_four_thirds_lt_exp_third : (4 : ℝ) / 3 < Real.exp (1 / 3) := by
  have h := Real.add_one_lt_exp (x := (1 : ℝ) / 3) (by norm_num)
  linarith

/-- **The headroom, certified.**  The constant carried by the `40/27` cap proved
in `GlobalCapSharp.lean` is strictly below L326's filed analytic constant
`(10/9) e^{1/3}` — so the filed GLOBAL CAP sentence is not sharp.  (Indeed
`40/27 = (10/9)(4/3)` and `4/3 < e^{1/3}` is exactly the gap.) -/
theorem l581_sharp_constant_lt_filed_analytic :
    (40 : ℝ) / 27 < (10 / 9) * Real.exp (1 / 3) := by
  have h := l581_four_thirds_lt_exp_third
  linarith

#print axioms l581_four_thirds_lt_exp_third
#print axioms l581_sharp_constant_lt_filed_analytic

end Collatz
