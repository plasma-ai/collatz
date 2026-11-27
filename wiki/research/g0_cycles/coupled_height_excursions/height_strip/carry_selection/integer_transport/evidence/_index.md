---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/evidence
desc: "Exact source and return words, integer transport, signed arc counts, joint lattices and full-numerator endpoint witnesses."
tags: []
sources: []
created: 2026-10-27T09:28:50Z
updated: 2026-10-27T17:47:49Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/evidence

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/_index|..]]

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python -O wiki/research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/evidence/main.py
```

The full deterministic check uses Python integers and fractions and the shared
Checker harness. Runtime is ordinarily seconds; allow a few minutes on a busy
host. It requires no downloaded material, cached output, external
process or Lean build, and remains effective under Python optimization.

`assets/controls.json` retains the exact source words, forcings and third
injection witness. Its named older controls originate in the coupled-height
and carry-selection evidence; the new forcing-62167915 word is an explicit
positive-composition witness. The checker reconstructs source values and
does not rerun or rely on its discovery search. `util/model.py` gives exact
profiles and literal transport, `util/residue.py` gives complete finite
residue joining, `util/reset_checks.py` retains the physical reset words and
checks the two ordinary paths and three rational closings, and
`util/boundary.py` carries the explicitly bounded boundary-pair test.

Coverage includes all clauses of the finite refutations L2680-L2682; all 27
targets by independent word and height enumeration; every allowed pair-sum
at every source cut; the specified larger finite radii; all phases of the
three-term repair and its carry seam; the required denominator, changed-forcing,
W1016, W2337 and L1077/L1078 controls; exact sign/multiplier cycle replays;
and the stated small bounded boundary tests. Most residue joins are compared
with a separate full height enumeration. W2337 uses the documented complete
join rather than enumerating its full composition cell. An intentionally
small prefix cap checks that exhaustion is reported as inconclusive.

The entry point checks examples and finite sets, not a universal unit-source
selector or cyclic inequality. The abstract completeness argument for the
join and the consumer remain mathematical arguments on their owning pages.
No independent verification tier is claimed.


`assets/joint_selection.json` retains the three extended return words and
ordinary local seeds, three ordinary excursion witnesses, the exceptional
center paths, expected finite counts, and one large-strip target. These are
exact mathematical inputs, not captured success output. The checker replays
all phases and reconstructs the rational fixed points from their words.

The additional legs are:

- `util/joint_lattice.py`: forward and inverse ordinary lifts, their exact
  nonzero half-seam defects, the bounded lattice intersection on all source
  controls and extended returns, and 2,245 independently replayed local seeds.
- `util/agreement_arcs.py` and `util/endpoint_arcs.py`: complete signed and
  endpoint-only diagnostic grammar counts, with independent full enumeration
  on twelve smaller strips. Both exchange the source boundary labels at the
  half seam. Unit-size diagnostic counts do not assert ordinary membership.
- `util/endpoint_join.py` and `util/middle_extraction.py`: complete endpoint
  and exact middle accepted sets on twelve controls, compared with a separate
  complete legal-height enumeration, plus the first target on (23,37).
- `util/interpolation.py`: the full signed reset identity on 99 choices,
  including explicitly rational algebra checks.
- `util/selection_checks.py`: the crossing interface and literal map controls,
  all retained bounded crossing-U injections, new ordinary returns and
  exceptional reset paths, and the complete forcing-5063 interval-hole witness.

The signed arc equations are checked on 6,426 actual-forcing targets. This
covers every target of the twelve smaller strips and one target of (23,37).
The large strip's 5,317,412 legal-word count and 492,225 signed-arc diagnostic
count are complete; its target replay is not. No sampled target test is
reported as exhaustive there. The L1077 and L1078 distinctions remain as
stated on the owner page.

L2683-L2685 have general mathematical proofs on their claim pages; these
finite checks test their interfaces and controls, not every possible source.
L2686 has its exact complete finite counterexample here. The selection helper
checks use the same explicit Checker callback as the entry point and remain
active under `python -O`. No leg reads a scratch path or cached output.


The periodic correction legs retain the fixed source words and the exact
invariant family in `assets/periodic_correction.json`. They add:

- `util/carry_envelope.py`: rational minimum/maximum forcings, exact cyclic
  minorants and majorants, deterministic nearest projection and finite closure.
- `util/correction_checks.py`: literal ordinary replay of three occupied
  sources; complete target counts by Cartesian legal heights and independent
  positive compositions; the two projection traps; and every meet, join and
  conductor-neighbor closure obligation for the eighteen-word certificate.
- `util/leastness_checks.py`: transparent fixed words for the forcing-14753
  and forcing-191 counterexamples, the forcing-6283 and forcing-83 comparisons,
  and the four forcing/rank controls. Exact minimum bounds and full finite
  denominator cells justify each leastness claim. The forcing-191 half-cell
  exclusion is independent of the shorter-period enumeration.
- `util/sign_block_checks.py`: exact transported block sums, every legal
  boundary signing of the retained controls, minimum-envelope decoding,
  explicit near-source entry tests and both cyclic legalizations.

L2687 has a general mathematical proof; its finite interface checks are
not a proof by sampling. L2688-L2690 have the exact counterexamples above.
The three occupied correction examples have, respectively, 84/12, 191/26
and 275/46 legal words/targets. Their closed rational unit sources have
full U and nonordinary S. No example is treated as an ordinary unit source.
The shared entry point binds every new obligation to its explicit Checker
callback and writes diagnostic reconstructions only under ignored `output/`.
No new leg reads discovery output or a private path. All claims remain tier 0.

## Modular transport and the two-loop family

L2691-L2693 and the modular/return research pages use three further
mathematical input files:

- `assets/modular_transport.json` gives sixteen exact source words and
  forcings, seven short construction traces, two fixed-cut counterexamples,
  three finite empty-component inputs, five cyclic dilation corrections and
  the two odd target-count examples.
- `assets/dilation_witnesses.json` gives 316 distinct source rotation classes.
  For 315 of them a cut, exponent and endpoint are witnesses to binary
  selection. The remaining input is the known empty forcing-191 source.
  The file also lists the 161 classes in the complete small source census.
- `assets/two_loop_returns.json` gives the five signed lattice blocks and
  eight ordinary local seeds, indexed by their two loop counts. It contains
  no cached fixed-point or proof-verdict output.

`util/modular_transport.py` implements finite binary/literal reachability.
An acceptance requires t consecutive unedited literal steps and an exact
return, not a mixed-operation circuit. A state cap is explicitly inconclusive.
`util/modular_checks.py` reconstructs the full source conductor split by
independent forward affine composition, checks every trace edge, and
independently replays and decodes each accepted target. It enumerates the
entire fixed-cut binary orbits and target sets, using positive exponent
compositions as an independent target enumeration. It regenerates and
separately checks all three complete empty components, including both
source spines, every legal outgoing edge and absence of a literal half seam.
The 315 broad-set witnesses are replays of exact inputs; their discovery
search domain is not a claimed exhaustive domain.

The complete small census enumerates primitive necklaces of positive
exponents of length 2t and sum 2a, t<=8 and 3^t<2^a<4^t, then selects
nonconstant H and full unit U. The necklace recurrence is documented in
the code and compared with independent rooted composition enumeration
through t=7. It reconstructs forty classes through t=7 and 121 at t=8;
all 161 have a retained target witness. This bounded census is a finite
calculation, not a universal existence argument or a probability estimate.

`util/two_loop_checks.py` checks every signed edge in the fixed family,
derives its symbolic affine coefficients, replays all eight closed rational
sources and ordinary nonclosing local lifts, and evaluates the complete
273-pair finite remainder in L2693. Its exact integer inequalities verify
the elementary application of Rhin's published all-height bound. Neither
the script nor the claim re-verifies the original source proof. The
unbounded-family conclusion follows from the mathematical induction and
logarithmic argument on the claim page, not by sampling the eight examples.

All legs run from this entry point with explicit Checker calls, including
under `python -O`. General modular acceptance, coverage of arbitrary U
return connectors, and the ordinary-unit half-target implication remain
open. No verification tier is awarded by this computation.
