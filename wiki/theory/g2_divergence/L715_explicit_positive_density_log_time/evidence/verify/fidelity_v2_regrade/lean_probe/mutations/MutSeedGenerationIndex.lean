import GradeProbe

/-! Mutation: `q = Q(b, ⌊β(N_t)/4⌋, N)`, the terminal generation in place of the
seed generation `N` inside `β`. The `Mcal_eq` script of P5 must fail. -/

open L715Grade Collatz.L715

def mutMcal (b C : ℕ) : ℕ :=
  4 ^ (2 * b + 1 + 3 ^ Recipe.Q b (Recipe.beta b (Recipe.Nt b C) / 4) (Recipe.N b C))

example (b C : ℕ) : mutMcal b C = seedRootBound b (seedGeneration b C) := by
  unfold mutMcal seedRootBound onePeriodRootBound exactSeedConductor
  rw [Q_eq, beta_eq, N_eq]
