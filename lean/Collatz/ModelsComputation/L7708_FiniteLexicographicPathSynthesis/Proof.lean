/-
Collatz/ModelsComputation/L7708_FiniteLexicographicPathSynthesis/Proof.lean -- proof of
claim L7708.

Wiki claim: wiki/theory/models_computation/L7708_finite_lexicographic_path_synthesis
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Walks and trimming (`Walks.lean`): concatenation of walks, trimming keeps
  every complete walk (`walk_trim`) and is idempotent (`trim_trim`), and a
  trimmed edge set with distinct start and finish has a complete walk exactly
  when it is nonempty (`hasComplete_trim_iff_nonempty`).
* The scalar potential lemma (`exists_potential_int`): on a trimmed current
  graph with absorbing finish, nonnegative complete walk costs give integer
  potentials from shortest walk costs, attained as infima of integer sets
  bounded below through a path to the finish; closed walks at the start are
  nonnegative by repetition (`closed_nonneg`). The rational form
  (`exists_potential_rat`) clears denominators. Telescoping
  (`walkCost_reduced_complete`) makes a complete walk's cost the sum of its
  reduced costs, so it vanishes exactly when every reduced cost does.
* The layered characterization (`layerCert_iff`), by induction on the
  coordinates: the first coordinate of a positive tuple is nonnegative, the
  potential lemma supplies the layer, and the walks surviving to the next
  layer are exactly those whose first total vanishes.
* Integer scaling (`scaling_holds`): one common denominator per coordinate,
  and lexicographic positivity is invariant under positive coordinatewise
  scaling (`lexPos_mul_iff`).
* Maximal payment (`Payment.lean`): weak candidates add, so one candidate pays
  every payable edge (`exists_maximal`), and nonpayable edges have zero
  reduced cost for every weak candidate. A successful tuple of length `d`
  leaves no complete walk after `d` stages (`not_hasComplete_of_succeeds`);
  conversely the maximal payments of `n` stages that leave no complete walk
  form a successful tuple (`succeeds_of_not_hasComplete`). The stages
  decrease, so they are stationary from some stage at most `|E|`
  (`iterate_card_subset`); this gives `maxPayment_holds` and, with integer
  scaling of each coordinate, `coordinateBound_holds`.
* Decidability: Fourier-Motzkin elimination decides rational feasibility of
  integer rows with strict and weak inequalities (`FourierMotzkin.lean`,
  `fmFeasible_iff`); reachability is a bounded closure (`Reach.lean`,
  `mem_reachSet`). On a code the payability of an edge is the feasibility of
  the scaled reduced-cost system in the generator coefficients and the
  potentials (`Decide.lean`, `payC_iff`), so the list form of the stages
  computes the maximal payment stages (`iterate_payStepC`) and the decider is
  correct (`decideC_iff`). Integer arithmetic, the list operations and the
  bounded iterations are primitive recursive (`Computable.lean`,
  `primrec_decideC`).
-/
import Collatz.ModelsComputation.L7708_FiniteLexicographicPathSynthesis.Computable

namespace Collatz.L7708

theorem claim : statement :=
  ⟨characterization_holds, maxPayment_holds, coordinateBound_holds, decidability_holds,
    scaling_holds⟩

end Collatz.L7708
