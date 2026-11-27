import GradeProbe

/-! Mutation: `c = 3 / (256 M 2^m)` taken as natural-number division, then cast
to `ℚ`, instead of rational division. The `cAt_eq` script of P5 must fail. -/

open L715Grade Collatz.L715

def mutC (b C : ℕ) : ℚ := ((3 / (256 * Recipe.Mcal b C * 2 ^ Recipe.m b C) : ℕ) : ℚ)

example (b C : ℕ) : mutC b C = densityConstantAt b C := by
  unfold mutC densityConstantAt
  simp only [Nat.cast_pow, Nat.cast_ofNat]
  rw [m_eq, Mcal_eq]
