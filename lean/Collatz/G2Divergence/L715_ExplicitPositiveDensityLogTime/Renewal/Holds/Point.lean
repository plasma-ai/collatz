import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Basic.Probability.PascalPrime
import Mathlib.Tactic

/-!
# L715 support: Renewal.Holds.Point

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/Tao/Renewal/HoldPoint.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Section 7 Hold/Renewal Point Bridge

This module records deterministic finite-list bookkeeping for Tao's first
`b_j = 3` holding point and the renewal point type used by later finite
recursions.  It does not construct a `Hold` PMF or an iid renewal process.
-/

namespace Collatz.L715
namespace Tao


/-- A Section 7 renewal-process point `(j, l)` in `(ℕ+ × ℤ)`. -/
@[ext]
structure TaoSection7RenewalPoint where
  j : ℕ+
  l : ℤ
deriving DecidableEq, Repr

namespace TaoSection7RenewalPoint

/-- Addition of a holding-time increment to a Section 7 lattice point. -/
def add (p h : TaoSection7RenewalPoint) : TaoSection7RenewalPoint :=
  { j := p.j + h.j
    l := p.l + h.l }

instance : Add TaoSection7RenewalPoint where
  add := add

@[simp] theorem add_j (p h : TaoSection7RenewalPoint) :
    (p + h).j = p.j + h.j :=
  rfl

@[simp] theorem add_l (p h : TaoSection7RenewalPoint) :
    (p + h).l = p.l + h.l :=
  rfl

end TaoSection7RenewalPoint

namespace TaoSection7HoldPoint


end TaoSection7HoldPoint

/-- Shift a positive source index by a natural prefix length. -/
def taoSection7ShiftIndex (j : ℕ+) (n : ℕ) : ℕ+ :=
  ⟨(j : ℕ) + n, Nat.add_pos_left j.2 n⟩


@[simp] theorem taoSection7ShiftIndex_one_zero (n : ℕ) :
    taoSection7ShiftIndex (1 : ℕ+) n =
      ⟨n + 1, Nat.succ_pos n⟩ := by
  apply Subtype.ext
  simp [taoSection7ShiftIndex]
  omega


end Tao
end Collatz.L715
