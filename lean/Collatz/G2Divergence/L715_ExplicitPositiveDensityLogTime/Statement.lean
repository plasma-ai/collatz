/-
Collatz/G2Divergence/L715_ExplicitPositiveDensityLogTime/Statement.lean
-- the statement of claim L715 (explicit positive-density logarithmic time).

Wiki claim: collatz/theory/g2_divergence/L715_explicit_positive_density_log_time.
Statement field: the explicit rational c and natural X0 are positive; for every
natural X >= X0, at least c * X positive starts n < X reach 1 under the ordinary
`collatzC` map within (523/50) * log n steps. The logarithm is natural.
The named statement parts retain the coefficient and threshold positivity.
-/
import Collatz.Core
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Constants
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Data.Nat.Count

/-!
# Explicit positive-density Collatz convergence in ordinary logarithmic time

Lech Mazur's version-2 Theorem 1.1, expressed using the corpus's ordinary
`collatzC` map. The `fastConvergent` and `countBelow` interfaces adapt
`CollatzPositiveDensity.lean` from Mazur's Apache-2.0 formalization, corrected
release `0aef8b0cfaaf6959500063472f2e328c60df8d54`; see `Attribution/README.md`
and the retained license and notices. The fixed rational coefficient and natural
cutoff are the arithmetic Section 8 recipes in `Constants.lean`.

The count is strict below `X`, includes only positive starting values, and uses
the natural logarithm. Each ordinary map application counts as one step. A
bounded hitting witness expresses the least-hitting-time bound without assigning
a finite stopping time to nonconvergent orbits. In particular, the witness may
be zero for the starting value 1.

This is a uniform lower count bound for every `X` at or above the fixed
threshold `X0 = cutoff`. It does not assert that a density limit exists, that
its value is one, or that all starts converge.
-/

namespace Collatz.L715

/-- Reach one in at most `C log n` ordinary steps from a positive start. -/
def fastConvergent (C : ℝ) (n : ℕ) : Prop :=
  0 < n ∧ ∃ k : ℕ,
    (k : ℝ) ≤ C * Real.log (n : ℝ) ∧ collatzC^[k] n = 1

/-- Number of positive qualifying starts strictly below the variable bound `X`. -/
noncomputable def countBelow (C : ℝ) (X : ℕ) : ℕ := by
  classical
  exact Nat.count (fastConvergent C) X

/-- The explicit coefficient is a positive rational. -/
def coefficientPositive : Prop := 0 < densityConstant

/-- The explicit threshold is a positive natural number. -/
def cutoffPositive : Prop := 0 < cutoff

/-- The sharp clock is `523/50 = 10.46`, with fixed coefficient and threshold. -/
def sharpCountingBound : Prop :=
  ∀ X : ℕ, cutoff ≤ X →
    (densityConstant : ℝ) * (X : ℝ) ≤ (countBelow (523 / 50) X : ℝ)

/-- Mazur's explicit positive-density theorem, with named statement parts. -/
def statement : Prop :=
  coefficientPositive ∧ cutoffPositive ∧ sharpCountingBound

end Collatz.L715
