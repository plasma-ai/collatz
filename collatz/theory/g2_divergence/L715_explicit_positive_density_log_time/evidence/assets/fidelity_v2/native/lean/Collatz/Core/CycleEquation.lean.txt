/-
Collatz/Core/CycleEquation.lean -- the exact T-cycle equation
statement forms.

The exact T-cycle equation
`x·(2^n − 3^k) = ρ = Σ_{i=1}^{k} 3^{k−i}·2^{q_i}`, stated purely
arithmetically over ℤ: positions are a strictly increasing
`q : Fin k → ℕ` inside `[0, n-1]` (0-indexed: `q ⟨i-1⟩` is the prose's
`q_i`). The connection to actual `collatzT`-orbit traversals (via the
parity-vector orbit formula) belongs to the cycle claims that use it,
never here.
-/
import Mathlib.Order.Monotone.Defs
import Mathlib.Algebra.BigOperators.Fin

namespace Collatz

/-- `ρ` of the exact T-cycle equation:
`ρ = Σ_{i=1}^{k} 3^{k−i} · 2^{q_i}`, with the prose's 1-indexed
`q_1, …, q_k` given 0-indexed as `q 0, …, q (k-1)`. -/
def cycleRho (k : ℕ) (q : Fin k → ℕ) : ℤ :=
  ∑ i : Fin k, 3 ^ (k - 1 - i.val) * 2 ^ (q i)

/-- Admissible odd-step positions for a period-`n` traversal with `k`
odd steps: `0 ≤ q_1 < q_2 < ⋯ < q_k ≤ n − 1`. -/
def AdmissiblePositions (n k : ℕ) (q : Fin k → ℕ) : Prop :=
  StrictMono q ∧ ∀ i : Fin k, q i < n

/-- The **exact T-cycle equation**: `x · (2^n − 3^k) = ρ`. Stated over
ℤ (`2^n − 3^k` may be negative; the sign analysis belongs to the cycle
claims). -/
def CycleEquation (x : ℤ) (n k : ℕ) (q : Fin k → ℕ) : Prop :=
  x * (2 ^ n - 3 ^ k) = cycleRho k q

end Collatz
