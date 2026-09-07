import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Fourier.OscillationAlgebra
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Fourier.SourceLaw
import Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Mixing.GatePartition

/-!
# L715 support: Mixing.EventAggregation

Adapted from Lech Mazur (2026),
`Explicit Positive-Density Collatz Convergence in Logarithmic Time`,
upstream module `Erdos1135/Tao/Section6/EventAggregation.lean` (Apache-2.0).
This excerpt retains selected source declarations, with imports and namespace
roots changed for the corpus. Retained declaration statements are preserved
under that relocation. Proof-script adjustments and edits to retained source
comments are listed in the claim folder's `Attribution/CHANGES.md`; exact edits
and selection are recorded beside it. Original notices are preserved.
-/



/-!
# Section 6 Event Aggregation

This leaf replaces the full Syracuse source law by the enlarged parent local
gate once, charges its complement once, and then applies the exact disjoint
slice partition.  Concentration and polynomial slice summation are separate
later producers.
-/

open scoped BigOperators

namespace Collatz.L715
namespace Tao

noncomputable section

/-- Source mass outside the repaired global typical event. -/
noncomputable def taoSection6GlobalFailureMass (CA : ℝ) (n : ℕ) : ℝ :=
  ((geom2PNatListPMF n).toOuterMeasure
    {full | ¬ taoSection6GlobalTypical CA n full}).toReal

theorem taoSection6GlobalFailureMass_eq_rejectedMass
    (CA : ℝ) (n : ℕ) :
    taoSection6GlobalFailureMass CA n =
      taoGatedRejectedMass
        (geom2PNatListPMF n)
        (taoSection6GlobalTypical CA n)
        (taoSection7OffsetZMod n) := by
  unfold taoSection6GlobalFailureMass
  rw [taoGatedRejectedMass_eq_toOuterMeasure]

/-- The full source law is within twice the parent local-union rejection mass
of the enlarged local-union submass. -/
theorem syracFineScaleOscillation_le_localUnion_add_two_rejected
    (CA : ℝ) {m n : ℕ} (hmn : m ≤ n) :
    syracFineScaleOscillation m n ≤
      taoZModPowOscillation m n (taoSection6LocalUnionSubmass CA n) +
        2 * taoGatedRejectedMass
          (geom2PNatListPMF n)
          (taoSection6LocalUnionGate CA n)
          (taoSection7OffsetZMod n) := by
  unfold syracFineScaleOscillation syracPMFMassVector
  rw [syracPMF_eq_geom2PNatListPMF_map_taoSection7OffsetZMod]
  exact taoZModPowOscillation_map_le_gated_add_two_rejected
    (geom2PNatListPMF n) (taoSection6LocalUnionGate CA n) hmn
      (taoSection7OffsetZMod n)

/-- Exact local-union partition followed by finite-sum subadditivity. -/
theorem taoSection6LocalUnionOscillation_le_sum_sum
    (CA : ℝ) (m n : ℕ) :
    taoZModPowOscillation m n (taoSection6LocalUnionSubmass CA n) ≤
      ∑ k : Fin n, ∑ l : Fin (2 * n),
        taoZModPowOscillation m n
          (taoSection6FixedAmbientSubmass CA n k l) := by
  calc
    taoZModPowOscillation m n (taoSection6LocalUnionSubmass CA n) =
        taoZModPowOscillation m n
          (fun y => ∑ i : taoSection6LocalGateIndex n,
            taoSection6FixedAmbientSubmass CA n i.1 i.2 y) := by
              congr 1
              funext y
              exact taoSection6LocalUnionSubmass_eq_sum CA n y
    _ ≤ ∑ i : taoSection6LocalGateIndex n,
        taoZModPowOscillation m n
          (taoSection6FixedAmbientSubmass CA n i.1 i.2) :=
      taoZModPowOscillation_sum_le_sum m n
        (fun i : taoSection6LocalGateIndex n =>
          taoSection6FixedAmbientSubmass CA n i.1 i.2)
    _ = ∑ k : Fin n, ∑ l : Fin (2 * n),
        taoZModPowOscillation m n
          (taoSection6FixedAmbientSubmass CA n k l) :=
      Fintype.sum_prod_type _


end

end Tao
end Collatz.L715
