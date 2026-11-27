import GradeProbe

/-! Mutation: the map read as the shortcut map `T(n) = (3n+1)/2` on odd `n`
instead of the ordinary map. The map-equality script of P6 must fail. -/

open L715Grade Collatz

def mutMap (n : ℕ) : ℕ := if Even n then n / 2 else (3 * n + 1) / 2

example : mutMap = collatzC := by
  funext n
  unfold mutMap collatzC
  simp only [Nat.even_iff]
