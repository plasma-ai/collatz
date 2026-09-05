/-
Collatz/SpinePotential/L683_GarciaTalFloor/Statement.lean -- candidate
statement surface for L683 (the Garcia--Tal FLOOR).

Wiki claim: collatz/theory/spine_potential/L683_garcia_tal_floor.

Map convention: `collatzT n = n/2` for even `n` and
`collatzT n = (3*n+1)/2` for odd `n`, on positive naturals.  The two
named summability parts below occur under one common positive divergent-orbit
hypothesis, in the filed order: odd actual orbit times first, then every
actual shortcut-orbit time.  The page's downstream-kill and `3n-1` sentences
are scope disclosures, not mathematical conjuncts.
-/
import Collatz.SpinePotential.L683_GarciaTalFloor.QualitativeTarget

namespace Collatz.L683

/-- The reciprocal series restricted to odd actual shortcut-orbit times. -/
def oddPointReciprocalSummable (n : ℕ) : Prop :=
  Summable (fun k : OddTOrbitTime n => tOrbitReciprocal n k.1)

/-- The reciprocal series over every actual shortcut-orbit time. -/
def fullOrbitReciprocalSummable (n : ℕ) : Prop :=
  Summable (tOrbitReciprocal n)

/-- **L683 (Garcia--Tal FLOOR).** Every divergent positive shortcut-`T`
orbit has both its odd-point and full actual-orbit reciprocal series
summable. -/
def statement : Prop :=
  ∀ n : ℕ, 1 ≤ n → TOrbitDiverges n →
    oddPointReciprocalSummable n ∧ fullOrbitReciprocalSummable n

end Collatz.L683
