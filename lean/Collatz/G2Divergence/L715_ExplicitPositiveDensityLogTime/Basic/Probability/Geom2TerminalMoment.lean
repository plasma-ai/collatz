import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Probability.CountableMarkov
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Probability.FullL1
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Probability.Geom2ListProjectivity

/-!
# L715 support: Basic.Probability.Geom2TerminalMoment

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/Tao/Probability/Geom2TerminalMoment.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Terminal Coordinate Of A Positive Geom(2) List

This neutral leaf proves that a positive-length iid Geom(2) list has terminal-coordinate mean
`2`.  The terminal value is zero on the empty list, so the length-zero expectation is exactly zero.
-/

namespace Collatz.L715
namespace Tao

noncomputable section

/-- Natural value of the last coordinate, extended by zero on the empty list. -/
def geom2PNatListTerminalValue (as : List ℕ+) : ℕ :=
  match as.getLast? with
  | none => 0
  | some a => (a : ℕ)

@[simp]
theorem geom2PNatListTerminalValue_nil :
    geom2PNatListTerminalValue [] = 0 := rfl


theorem geom2PNatListTerminalValue_eq_getLast
    {as : List ℕ+} (has : as ≠ []) :
    geom2PNatListTerminalValue as = (as.getLast has : ℕ) := by
  simp [geom2PNatListTerminalValue,
    List.getLast?_eq_getLast_of_ne_nil has]


end

end Tao
end Collatz.L715
