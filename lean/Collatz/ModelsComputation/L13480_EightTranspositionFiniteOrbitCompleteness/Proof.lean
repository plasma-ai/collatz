/-
Collatz/ModelsComputation/L13480_EightTranspositionFiniteOrbitCompleteness/Proof.lean -- proof of
claim L13480.

Wiki claim: wiki/theory/models_computation/L13480_eight_transposition_finite_orbit_completeness
(see Statement.lean for the statement transcription; the proof of record is
the research page
wiki/research/models_computation/ct_finite_orbits/eight_generators, which
the modules under `Collatz/ModelsComputation/CtFiniteOrbitsEight/` render).

Proof route:

* Totality is `Π⁰₂`-complete (`tot_isPi02Complete`, `Pi02.lean`).
* Hardness for every `k ≥ 8` through the promise (`promisePi02Hard`,
  `CtFiniteOrbitsEight/Main.lean`): a `Π⁰₂` set reduces to totality, totality
  to termination of the bounded mask map (`tot_to_mask`), the mask map to the
  seven-row interpreter (`allComponentsFinite_rows_iff`), and the interpreter
  to `k` canonical class transpositions (`compile_spec`).
* Membership (`finiteOrbitsProblem_isPi02`, `Membership.lean`): a finite
  generator-closed set containing `x` certifies that the orbit of `x` is
  finite.
-/
import Collatz.ModelsComputation.CtFiniteOrbitsEight.Main
import Collatz.ModelsComputation.L13480_EightTranspositionFiniteOrbitCompleteness.Statement

namespace Collatz.L13480

open Collatz.CtFiniteOrbits

theorem claim : statement := by
  refine ⟨tot_isPi02Complete, fun k hk => ⟨⟨finiteOrbitsProblem_isPi02 k, ?_⟩,
    promisePi02Hard hk⟩⟩
  intro T hT
  obtain ⟨f, hf, hfs⟩ := promisePi02Hard hk T hT
  exact ⟨f, hf, fun n => ⟨fun h => ⟨(hfs n).1, (hfs n).2.1 h⟩,
    fun h => (hfs n).2.2 h.2⟩⟩

end Collatz.L13480
