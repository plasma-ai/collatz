import GradeProbe

/-! Mutation: `E_*` and `L_*` swapped when the paper's `C` is formed. The
`C_eq` script of P5 must fail. -/

open L715Grade Collatz.L715

set_option exponentiation.threshold 40000

example : Recipe.CAt (2 ^ 80) (2 ^ 170) = mixingCoefficient := by
  unfold mixingCoefficient primitiveCoefficient
  rw [CAt_eq]
