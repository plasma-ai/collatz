import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.Recursion.ActualRecursion
import Mathlib.Topology.Order.MonotoneConvergence

/-!
# L715 support: Renewal.Recursion.ActualLimit

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/Tao/Renewal/QActualLimit.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Section 7 Actual Q Limit Constructor

This module constructs the generic terminal-one limit object from the finite
approximants by pointwise infimum.  It remains generic over the renewal
predicate `W`; it does not instantiate Tao's source cutoff `Q` or source `Q_m`.
-/

open scoped BigOperators Topology

namespace Collatz.L715
namespace Tao

theorem taoSection7QFiniteTerminalOneApprox_antitone
    {epsilon : ℝ} (hepsilon : 0 ≤ epsilon)
    (W : TaoSection7RenewalPoint → Prop)
    (p : TaoSection7RenewalPoint) :
    Antitone fun K : ℕ =>
      taoSection7QFiniteTerminalOneApprox K epsilon W p := by
  intro K L hKL
  obtain ⟨D, rfl⟩ := Nat.exists_eq_add_of_le hKL
  exact taoSection7QFiniteTerminalOneApprox_add_le_left hepsilon K D W p

/--
Generic actual-`Q` candidate obtained as the pointwise infimum of terminal-one
finite approximants.
-/
noncomputable def taoSection7ActualQFiniteLimit
    (epsilon : ℝ) (W : TaoSection7RenewalPoint → Prop) :
    TaoSection7RenewalPoint → ℝ :=
  fun p => ⨅ K : ℕ, taoSection7QFiniteTerminalOneApprox K epsilon W p

theorem taoSection7ActualQFiniteLimit_statement
    {epsilon : ℝ} (hepsilon : 0 ≤ epsilon)
    (W : TaoSection7RenewalPoint → Prop) :
    TaoSection7ActualQFiniteLimitStatement epsilon W
      (taoSection7ActualQFiniteLimit epsilon W) := by
  intro p
  unfold taoSection7ActualQFiniteLimit
  refine tendsto_atTop_ciInf
    (taoSection7QFiniteTerminalOneApprox_antitone hepsilon W p) ?_
  refine ⟨0, ?_⟩
  intro x hx
  rcases hx with ⟨K, rfl⟩
  exact taoSection7QFiniteTerminalOneApprox_nonneg K epsilon W p

theorem taoSection7ActualQFiniteLimit_bounded01
    {epsilon : ℝ} (hepsilon : 0 ≤ epsilon)
    (W : TaoSection7RenewalPoint → Prop) :
    TaoSection7QBounded01 (taoSection7ActualQFiniteLimit epsilon W) := by
  intro p
  have hQ := taoSection7ActualQFiniteLimit_statement hepsilon W
  exact
    ⟨taoSection7ActualQ_nonneg_of_finiteLimit hQ p,
      taoSection7ActualQ_le_one_of_finiteLimit hepsilon hQ p⟩

theorem taoSection7ActualQFiniteLimit_fullHoldQRecursion
    {epsilon : ℝ} (hepsilon : 0 ≤ epsilon)
    (W : TaoSection7RenewalPoint → Prop)
    (p : TaoSection7RenewalPoint) :
    taoSection7ActualQFiniteLimit epsilon W p =
      taoSection7FullHoldQRecursionRHS epsilon W
        (taoSection7ActualQFiniteLimit epsilon W) p := by
  exact taoSection7ActualQ_fullHoldQRecursion_of_finiteLimit hepsilon
    (taoSection7ActualQFiniteLimit_statement hepsilon W) p


end Tao
end Collatz.L715
