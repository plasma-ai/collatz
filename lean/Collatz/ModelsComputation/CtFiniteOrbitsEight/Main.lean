import Collatz.ModelsComputation.CtFiniteOrbitsEight.CompileComp
import Collatz.ModelsComputation.CtFiniteOrbitsEight.CompileSpec
import Collatz.ModelsComputation.CtFiniteOrbitsEight.MaskReduction
import Collatz.ModelsComputation.CtFiniteOrbitsEight.Membership
import Collatz.ModelsComputation.CtFiniteOrbitsEight.Pi02
import Collatz.ModelsComputation.CtFiniteOrbitsEight.RowsMain

/-!
# Finite orbits of eight class transpositions are `Π⁰₂`-complete

Hardness of the eight-generator theorem, claim L13480 (card
`wiki/theory/models_computation/L13480_eight_transposition_finite_orbit_completeness`),
whose proof of record is the research page
`wiki/research/models_computation/ct_finite_orbits/eight_generators`. Part of
the proof of L13480, in `namespace Collatz.CtFiniteOrbits`, no claim surface;
the claim's `Proof.lean` (`Collatz.L13480.claim`) combines `promisePi02Hard`
with totality and membership.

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

end Collatz.CtFiniteOrbits
