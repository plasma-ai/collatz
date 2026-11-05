import Collatz.ModelsComputation.CtFiniteOrbitsEight.Fractran
import Collatz.ModelsComputation.CtFiniteOrbitsEight.GoodComp
import Collatz.ModelsComputation.CtFiniteOrbitsEight.Params
import Collatz.ModelsComputation.CtFiniteOrbitsEight.PrimeIntervals
import Collatz.ModelsComputation.CtFiniteOrbitsEight.SourceSync
import Collatz.ModelsComputation.CtFiniteOrbitsEight.SourceWitness
import Collatz.ModelsComputation.CtFiniteOrbitsEight.Sync

/-!
# Totality reduces to termination of the bounded mask map

Part of the eight-generator fragment, in `namespace Collatz.CtFiniteOrbits`,
no claim surface. This module chains the page's Sections 1-6 with the
reduction from totality to uniform FRACTRAN halting: for the FRACTRAN program
`F c` of `tot_to_fractran`, the search for the first source parameters
satisfying `Good` (`srcSearch`) is computable (`primrecPred_good`), and the
mask and denominator they give terminate from every bounded mask exactly when
`c ∈ Tot` (`tot_to_mask`). The forward direction is Section 1 (`good_forward`)
with Section 5 (`sync_tail` under `good_syncHyps`), the converse Section 6
(`good_witness`).
-/

namespace Collatz.CtFiniteOrbits

open Collatz.CtCycleFiniteness

/-- A Good program has the mask map terminate exactly when it halts uniformly. -/
theorem uniformHalt_iff_maskTerminates {P : FracProg} {σ : SrcParams} (hWF : P.WF)
    (hG : Good P σ) : UniformHalt P ↔ MaskTerminates (srcMask P σ) (srcD P σ) := by
  constructor
  · exact fun hP => sync_tail (good_syncHyps hG) (good_forward hWF hG hP)
  · intro hT
    by_contra hP
    exact good_witness hWF hG hP hT

/-- The search for source parameters is computable along a computable family of
programs that always admit them. -/
theorem exists_computable_search {F : ℕ → FracProg} (hF : Computable F)
    (hex : ∀ c, ∃ σ, Good (F c) σ) : ∃ σ : ℕ → SrcParams, Computable σ ∧ ∀ c, Good (F c) (σ c) := by
  have hR : ∀ c, ∃ m, Good (F c) (Denumerable.ofNat SrcParams m) := fun c => by
    obtain ⟨σ, hσ⟩ := hex c
    exact ⟨Encodable.encode σ, by rw [Denumerable.ofNat_encode]; exact hσ⟩
  have hx : Computable fun x : ℕ × ℕ => (F x.1, Denumerable.ofNat SrcParams x.2) :=
    (hF.comp Computable.fst).pair ((Computable.ofNat SrcParams).comp Computable.snd)
  have hc := primrec_decide_good.to_comp.comp hx
  have hp : ComputablePred fun x : ℕ × ℕ => Good (F x.1) (Denumerable.ofNat SrcParams x.2) :=
    ⟨fun x => decidableGoodCt8 _ _, hc⟩
  exact ⟨fun c => Denumerable.ofNat SrcParams (Nat.find (hR c)),
    (Computable.ofNat SrcParams).comp (Computable.find hp hR), fun c => Nat.find_spec (hR c)⟩

/-- Totality reduces, by a computable map, to termination of the bounded mask
map: every image is an even mask at least two with denominator at least two. -/
theorem tot_to_mask : ∃ G : ℕ → ℕ × ℕ, Computable G ∧
    ∀ c, Even (G c).1 ∧ 2 ≤ (G c).1 ∧ 2 ≤ (G c).2 ∧ (c ∈ Tot ↔ MaskTerminates (G c).1 (G c).2) := by
  obtain ⟨F, hF, hFs⟩ := tot_to_fractran
  obtain ⟨σ, hσ, hG⟩ := exists_computable_search hF fun c => exists_good primeIntervals (hFs c).1
  refine ⟨fun c => (srcMask (F c) (σ c), srcD (F c) (σ c)), ?_, fun c => ?_⟩
  · have hx : Computable fun c => (F c, σ c) := hF.pair hσ
    exact (primrec_srcMask.to_comp.comp hx).pair (primrec_srcD.to_comp.comp hx)
  · obtain ⟨h1, h2, h3⟩ := good_mask (hG c)
    exact ⟨h1, h2, h3, ((hFs c).2.symm).trans
      (uniformHalt_iff_maskTerminates (hFs c).1 (hG c))⟩

end Collatz.CtFiniteOrbits
