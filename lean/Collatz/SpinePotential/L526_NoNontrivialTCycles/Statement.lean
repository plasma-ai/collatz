/-
Collatz/SpinePotential/L526_NoNontrivialTCycles/Statement.lean -- the
statement of claim L526 (no nontrivial T-cycles; the G0 kill). OPEN:
statement only, no claim.

Wiki claim: collatz/theory/spine_potential/L526_no_nontrivial_t_cycles.
Statement field: the only T-cycle in Z_{>=1} is {1, 2} -- every
positive T-periodic point is 1 or 2. [map: T]

The sanity theorem below (the trivial cycle exists) shows the
statement's `{1, 2}` is genuinely a cycle, so the shell is not
vacuously shaped.
-/
import Collatz.Core

namespace Collatz.L526

/-- **L526 (no nontrivial T-cycles; G0).** Every positive `T`-periodic
point is 1 or 2: the only `T`-cycle in `Z_{>=1}` is `{1, 2}`. -/
def statement : Prop :=
  ∀ n : ℕ, 1 ≤ n → (∃ p : ℕ, 1 ≤ p ∧ collatzT^[p] n = n) →
    n = 1 ∨ n = 2

/-- Sanity (the trivial cycle exists): `1` and `2` are `T`-periodic
with period 2 -- so the statement's `{1, 2}` is genuinely a cycle,
and the shell is not vacuously shaped. -/
theorem collatzT_trivial_cycle :
    collatzT^[2] 1 = 1 ∧ collatzT^[2] 2 = 2 := by
  constructor <;> decide

end Collatz.L526
