import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Probability.Geom
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Syracuse.Affine
import Mathlib.Data.Finsupp.Multiset
import Mathlib.Data.List.OfFn
import Mathlib.Data.Nat.Choose.Sum
import Mathlib.Data.Sym.Card

/-!
# L715 support: Basic.Probability.Truncation

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/Tao/Probability/Truncation.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Finite Truncation Interface For Valuation Tuples

This module introduces a finite codomain for later truncated positive-valuation tuple laws.  It
defines the bounded tuple type, its list/weight adapters, and the finite stars-and-bars count for
bounded positive tuples.  Iid tuple PMFs, tail estimates, and Proposition 1.9 statements are left
to later modules.
-/

namespace Collatz.L715
namespace Tao

/-- Positive naturals less than a cutoff `M`, represented as positive elements of `Fin M`. -/
abbrev PNatBelow (M : ℕ) : Type :=
  {a : Fin M // 0 < (a : ℕ)}

namespace PNatBelow

def toPNat {M : ℕ} (a : PNatBelow M) : ℕ+ :=
  ⟨a.1, a.2⟩


instance (M : ℕ) : Fintype (PNatBelow M) := inferInstance

end PNatBelow

/-- Length-`n` positive valuation tuples with every entry below `M` and total weight `< M`. -/
abbrev BoundedValuationTuple (n M : ℕ) : Type :=
  {v : Fin n → PNatBelow M //
    (Finset.univ.sum fun i => (PNatBelow.toPNat (v i) : ℕ)) < M}


namespace BoundedValuationTuple

instance (n M : ℕ) : Fintype (BoundedValuationTuple n M) := inferInstance

def toList {n M : ℕ} (v : BoundedValuationTuple n M) : List ℕ+ :=
  List.ofFn fun i : Fin n => PNatBelow.toPNat (v.1 i)

theorem toList_length {n M : ℕ} (v : BoundedValuationTuple n M) :
    (toList v).length = n := by
  simp [toList]


end BoundedValuationTuple


end Tao
end Collatz.L715
