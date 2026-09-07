import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.AffineTrajectory
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.Defs
import Mathlib.Tactic

/-!
# L715 support: Syracuse.FirstPassageInterval

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/Tao/Syracuse/FirstPassageInterval.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Cleared First-Passage Interval Bounds

This neutral leaf isolates the predecessor-indexed deterministic inequalities
behind the repaired Section 5 endpoint intervals.  All public bounds are in
`Nat`, so later consumers can form quotient endpoints without a real
floor/ceiling round trip.
-/

namespace Collatz.L715
namespace Tao

noncomputable section

/-- The positive valuation removed at the step after time `r`. -/
def syracuseTerminalExponentPNat
    (r M : ℕ) (hM : Odd M) : ℕ+ :=
  ⟨syracuseExponent ((syracuse^[r]) M),
    syracuseExponent_pos_of_odd
      (syracuse_iterate_odd_trajectory r M hM)⟩

/-- A valuation list through time `r+1` is its length-`r` prefix followed by
the valuation of the predecessor state. -/
theorem syracuseValuationPNatList_succ_eq_append_terminal
    (r M : ℕ) (hM : Odd M) :
    syracuseValuationPNatList (r + 1) M hM =
      syracuseValuationPNatList r M hM ++
        [syracuseTerminalExponentPNat r M hM] := by
  rw [syracuseValuationPNatList_add r 1 M hM]
  simp [syracuseValuationPNatList, syracuseTerminalExponentPNat]

/-- The full valuation weight is the prefix weight plus the terminal
valuation. -/
theorem taoTupleWeight_syracuseValuationPNatList_succ
    (r M : ℕ) (hM : Odd M) :
    taoTupleWeight (syracuseValuationPNatList (r + 1) M hM) =
      taoTupleWeight (syracuseValuationPNatList r M hM) +
        (syracuseTerminalExponentPNat r M hM : ℕ) := by
  rw [syracuseValuationPNatList_succ_eq_append_terminal,
    taoTupleWeight_append_trajectory]
  simp [taoTupleWeight]


end

end Tao
end Collatz.L715
