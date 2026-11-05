import Collatz.ModelsComputation.CtFiniteOrbitsEight.CompileComp
import Collatz.ModelsComputation.CtFiniteOrbitsEight.CompileSpec
import Collatz.ModelsComputation.CtFiniteOrbitsEight.MaskReduction
import Collatz.ModelsComputation.CtFiniteOrbitsEight.Membership
import Collatz.ModelsComputation.CtFiniteOrbitsEight.Pi02
import Collatz.ModelsComputation.CtFiniteOrbitsEight.RowsMain

/-!
# Finite orbits of eight class transpositions are `Π⁰₂`-complete

Kernel proof of the eight-generator theorem of the research page
`wiki/research/models_computation/ct_finite_orbits/eight_generators`
(`EightGenerators`, stated in `Statement.lean`). This is a fragment landing in
`namespace Collatz.CtFiniteOrbits`, with no claim identifier and no claim
surface.

The hardness reduction composes, for a `Π⁰₂` set `T`: the reduction of `T`
to totality (`tot_isPi02Complete`); totality to termination of the bounded mask
map (`tot_to_mask`, through uniform FRACTRAN halting and the page's Sections
1-6, with the page's two external premises proved here: `tot_to_fractran` and
`primeIntervals`); the seven-row interpreter of Sections 7-10
(`allComponentsFinite_rows_iff`); and the compiler of Section 11
(`compile_spec`), which pads the seven row letters with `k - 7` bridge pieces.
Membership is `finiteOrbitsProblem_isPi02`.
-/

namespace Collatz.CtFiniteOrbits

/-- For `k ≥ 8`, every `Π⁰₂` set reduces into promise instances of length `k`. -/
theorem promisePi02Hard {k : ℕ} (hk : 8 ≤ k) : PromisePi02Hard k := by
  intro T hT
  obtain ⟨g, hg, hgT⟩ := tot_isPi02Complete.2 T hT
  obtain ⟨G, hG, hGs⟩ := tot_to_mask
  refine ⟨fun n => compile (rows (G (g n)).1 (G (g n)).2) k,
    (computable_compile_rows k).comp (hG.comp hg), fun n => ?_⟩
  obtain ⟨hev, hM2, hd2, hiff⟩ := hGs (g n)
  have hlen : (rows (G (g n)).1 (G (g n)).2).length < k := by
    rw [rows_length]
    omega
  obtain ⟨hval, horb⟩ := compile_spec (rowsOK_rows hev hM2 hd2) hlen
  exact ⟨hval, (hgT n).trans (hiff.trans
    ((allComponentsFinite_rows_iff hev hM2 hd2).symm.trans horb.symm))⟩

/-- The eight-generator theorem. -/
theorem eightGenerators : EightGenerators := by
  refine ⟨tot_isPi02Complete, fun k hk => ⟨⟨finiteOrbitsProblem_isPi02 k, ?_⟩,
    promisePi02Hard hk⟩⟩
  intro T hT
  obtain ⟨f, hf, hfs⟩ := promisePi02Hard hk T hT
  exact ⟨f, hf, fun n => ⟨fun h => ⟨(hfs n).1, (hfs n).2.1 h⟩,
    fun h => (hfs n).2.2 h.2⟩⟩

end Collatz.CtFiniteOrbits
