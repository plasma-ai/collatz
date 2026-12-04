---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/correlated_rounding
desc: "Whole-phase correlated rounding has exact native failures and repairs; unit cyclic rounding and adjacent strips have precise consumers."
tags: []
sources: []
created: 2026-10-28T07:38:31Z
updated: 2026-10-28T07:53:27Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/correlated_rounding

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/_index|..]]

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/correlated_rounding/evidence/_index|evidence/]]: Exact finite graphs, repaired native witness, unit rounding counterexamples, adjacent-strip first tests and model-domain checks.

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/correlated_rounding/model_limits|model_limits]]: Unconditional residue counts do not estimate target existence conditioned on a closed ordinary unit source.

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/correlated_rounding/unit_rounding|unit_rounding]]: Full cyclic binary rounding and adjacent-strip collapse, with unit counterexamples to monotone descent and separate edge feasibility.

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/correlated_rounding/whole_phase|whole_phase]]: Exact source means, full cyclic projections and correlated threshold sweeps, with complete native failures and a repaired witness.

***

The target is [[theory/g0_cycles/L7902_ordinary_unit_rectification_supplier/_index|the ordinary unit-source half-target supplier]].
Its source is one primitive positive ordinary literal $3x+1$ cycle avoiding
$1$, with odd period $2t$, odd $t$, exponent total $2a$, and changing
absolute half-height. Rational cycles, separately ordinary traces and finite
ordinary paths are not antecedents.

The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/correlated_rounding/whole_phase|whole-phase construction]]
uses both exchanged source rows to choose simultaneous integer seeds, legalizes
all heights, and solves each complete cyclic forcing system. Its native
inhabited-coverage extension is
[[theory/g0_cycles/L7924_native_rounding_graph_completeness/_index|refuted by a complete graph with nine available target words]].
An exact sweep of common fractional thresholds repairs that example. Neither
its successes nor a necessary target divisor supplies unit reachability.

The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/correlated_rounding/unit_rounding|unit rounding argument]]
has two proved consumers: the
[[theory/g0_cycles/L7926_cyclic_binary_rounding_criterion/_index|full cyclic binary-matrix criterion]]
and the [[theory/g0_cycles/L7925_adjacent_unit_strip_collapse/_index|fixed-point theorem for total adjacent strips]].
Each still needs its hypotheses to be constructed from the same ordinary unit
source. Local edge feasibility and source-free monotone descent are false
substitutes for those hypotheses.

## Current argument

1. **Held source encoding.** The exchanged $P,Q$ give periodic $S$,
   antiperiodic $U$, periodic $V_i=(-1)^iU_i$, and positive normalized
   exponents $\alpha$ of total $a$. Both $D=2^a-3^t$ and $M=2^a+3^t$
   closure equations are retained from one ordinary unit source.
2. **Held target consumer.** For legal canonical $q$, set
   $N(q)=\sum_j3^{t-1-j}2^{A_j+q_j}$, $A_j=\sum_{i<j}\alpha_i$.
   [[theory/g0_cycles/L7900_cyclic_unit_rectification_identity/_index|L7900 gives the unique positive cyclic target row]]
   with $R_0=N(q)/D$, ordinary exactly when $D\mid N(q)$.
   [[theory/g0_cycles/L7914_complete_canonical_target_envelope/_index|L7914 supplies complete inclusive bounds]]
   for canonical targets, not their existence.
3. **Tested generation.** Source means and signed thresholds generate initial
   heights. Exact cyclic projections, common-threshold sweeps and both legal
   height envelopes generate further branches. Native witnesses include the
   full signed correction charge, both internal endpoints, all carries through
   the upper zero boundary, full $D$, and the original ranks.
4. **Proved additional consumers.** A cyclic binary assignment around a
   nonintegral root is accepted only after every literal edge closes. A total
   adjacent unit strip guarantees such a periodic row by its order structure.
   The large-forcing obstruction to nearest-cube correction does not apply
   automatically at unit forcing.
5. **Open selection.** Both ordinary closed unit modes must force a generated
   root with $D\mid N(q)$ or a compatible cyclic integer rounding. This
   source-conditioned implication is unknown. No converse or strict weakness
   relative to the supplier is proved. Total-strip existence is a more
   restrictive sufficient condition, not an available premise.
6. **Held downstream conclusion.** An accepted unit target avoids $1$, is
   disjoint from the original primitive cycle, and has primitive odd period
   $p\le t<2t$ and shortcut period $ap/t\le a<2a$.

All new results are author-recorded, tier $0$ where filed. The supplier and
[[theory/g0_cycles/L7906_ordinary_unit_seam_nonreversal/_index|the separate ordinary unit non-reversal assertion]]
remain open, including its actual $d=1,z=0$ seam. Even half periods, constant
height and other coverage toward L526 remain separate.

The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/correlated_rounding/model_limits|conditional-model analysis]]
explains why unconditional target scarcity cannot decide this source-conditioned
question. The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/correlated_rounding/evidence/_index|evidence specification]]
states complete and guarded domains separately and retains the exact inputs.
