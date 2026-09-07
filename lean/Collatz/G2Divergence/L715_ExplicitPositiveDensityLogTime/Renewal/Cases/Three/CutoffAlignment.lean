import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.GeometryBridge
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.Cases.Three.Event
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Renewal.SourceActualQ

/-!
# L715 support: Renewal.Cases.Three.CutoffAlignment

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/Tao/Renewal/Prop78Case3CutoffAlignment.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Section 7 Case 3 Cutoff Alignment Support

This module records the checked alignment layer that keeps the local
low-window predicate `W : Nat -> Prop` tied to Tao's source cutoff-white
predicate before source-facing Case 3 consumers use it.

It is support-only.  It transfers finite low-window counts and raw-white facts
under explicit full-window alignment hypotheses.  It does not produce the
alignment, source-path data, source `(7.11)`, source `r`/`t_R`, Lemma 7.9,
Lemma 7.10, Tao's many-whites inequality, `(7.41)`, Proposition 7.8,
Proposition 7.3/7.1, or Tao's theorem.
-/

namespace Collatz.L715
namespace Tao

open Finset

/-- The point-indexed cutoff-white predicate used by the Case 3 low window. -/
def taoSection7Case3SourceCutoffPointW
    (pointAt : ℕ → TaoSection7Point)
    (n : ℕ) (xi : ZMod (3 ^ n)) (epsilon : ℝ) (J : ℕ) (p : ℕ) : Prop :=
  taoSection7SourcePointInDomain J (pointAt p) ∧
    taoSection7SourceWhitePoint n xi epsilon (pointAt p)

/-- Finite low-window counts are invariant under pointwise equivalence on `range P`. -/
theorem taoSection7Case3WindowWhiteCount_congr_range
    (W W' : ℕ → Prop) [DecidablePred W] [DecidablePred W']
    {P : ℕ}
    (halign : ∀ p : ℕ, p < P → (W p ↔ W' p)) :
    taoSection7Case3WindowWhiteCount W P =
      taoSection7Case3WindowWhiteCount W' P := by
  unfold taoSection7Case3WindowWhiteCount
  refine Finset.sum_congr rfl ?_
  intro p hp
  have hp_lt : p < P := Finset.mem_range.mp hp
  by_cases hW : W p
  · have hW' : W' p := (halign p hp_lt).mp hW
    simp [hW, hW']
  · have hW' : ¬ W' p := by
      intro h'
      exact hW ((halign p hp_lt).mpr h')
    simp [hW, hW']


/--
The renewal source-actual predicate agrees with the point-indexed cutoff
predicate after applying `toPoint`.
-/
theorem taoSection7Case3_sourceActualW_iff_sourceCutoffPointW_toPoint
    (renewalAt : ℕ → TaoSection7RenewalPoint)
    {n p : ℕ} {xi : ZMod (3 ^ n)} {epsilon : ℝ} :
    taoSection7SourceActualW n xi epsilon (renewalAt p) ↔
      taoSection7Case3SourceCutoffPointW
        (fun q => (renewalAt q).toPoint) n xi epsilon (n / 2) p := by
  simpa [taoSection7SourceActualW, taoSection7Case3SourceCutoffPointW] using
    (taoSection7SourceWhiteRenewal_cutoff_iff_toPoint
      (n := n) (J := n / 2) (xi := xi) (epsilon := epsilon)
      (p := renewalAt p))

end Tao
end Collatz.L715
