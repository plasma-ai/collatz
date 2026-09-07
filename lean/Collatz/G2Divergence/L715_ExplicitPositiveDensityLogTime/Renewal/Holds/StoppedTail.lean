import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.Holds.IID
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.Recursion.FiniteApprox

/-!
# L715 support: Renewal.Holds.StoppedTail

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/Tao/Renewal/HoldStoppedTail.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Shared Hold Stopped-Tail Support

This module records the first reusable Hold-list algebra needed before the
outer `(7.54)` large-horizontal tail and Lemma 7.10 `E'` probability sockets.
It proves fixed-list append mass identities and a finite prefix/tail cylinder
inequality, then names the shared stopped-tail bound surface that later
probability work should consume.

It does not prove a stopped strong-Markov theorem, a tail estimate, outer
`(7.54)`, Lemma 7.10, Proposition 7.8, or Tao's theorem.
-/

open scoped BigOperators

namespace Collatz.L715
namespace Tao

theorem taoSection7HoldListMass_append
    (pre tail : List TaoSection7RenewalPoint) :
    taoSection7HoldListMass (pre ++ tail) =
      taoSection7HoldListMass pre * taoSection7HoldListMass tail := by
  simp [taoSection7HoldListMass, List.map_append, List.prod_append]

theorem taoSection7HoldListPMF_append_toReal
    (pre tail : List TaoSection7RenewalPoint) :
    (taoSection7HoldListPMF (pre.length + tail.length)
      (pre ++ tail)).toReal =
      (taoSection7HoldListPMF pre.length pre).toReal *
        (taoSection7HoldListPMF tail.length tail).toReal := by
  have hlen : (pre ++ tail).length = pre.length + tail.length := by
    simp [List.length_append]
  rw [← hlen]
  rw [taoSection7HoldListPMF_apply_length_toReal]
  rw [taoSection7HoldListPMF_apply_length_toReal]
  rw [taoSection7HoldListPMF_apply_length_toReal]
  simp [taoSection7HoldListMass_append]

theorem taoSection7HoldListPMF_append_toReal_of_lengths
    {K p : ℕ} {pre tail : List TaoSection7RenewalPoint}
    (hpre : pre.length = K) (htail : tail.length = p) :
    (taoSection7HoldListPMF (K + p) (pre ++ tail)).toReal =
      (taoSection7HoldListPMF K pre).toReal *
        (taoSection7HoldListPMF p tail).toReal := by
  subst K
  subst p
  exact taoSection7HoldListPMF_append_toReal pre tail


/-- One-step list mass for a singleton terminal `Hold` increment. -/
theorem taoSection7HoldListPMF_singleton_toReal
    (last : TaoSection7RenewalPoint) :
    (taoSection7HoldListPMF 1 [last]).toReal =
      (taoSection7HoldPMF last).toReal := by
  simpa [taoSection7HoldListMass] using
    (taoSection7HoldListPMF_apply_length_toReal [last])

/-- Snoc form of the finite iid `Hold` list independence identity. -/
theorem taoSection7HoldListPMF_snoc_toReal
    (pre : List TaoSection7RenewalPoint) (last : TaoSection7RenewalPoint) :
    (taoSection7HoldListPMF (pre.length + 1) (pre ++ [last])).toReal =
      (taoSection7HoldListPMF pre.length pre).toReal *
        (taoSection7HoldPMF last).toReal := by
  simpa [taoSection7HoldListPMF_singleton_toReal] using
    (taoSection7HoldListPMF_append_toReal pre [last])


end Tao
end Collatz.L715
