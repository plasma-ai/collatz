---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/evidence
desc: "Exact source and return words, integer transport, signed arc counts, joint lattices and full-numerator endpoint witnesses."
tags: []
sources: []
created: 2026-10-27T09:28:50Z
updated: 2026-10-27T23:57:30Z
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
Checker harness. Allow several minutes for the full finite enumerations;
busy-host runtime can be longer. It requires no downloaded material, cached output, external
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


## Ordered return envelopes and continuation controls

L2694-L2697 and the corresponding research arguments use two additional
input files. `assets/return_envelopes.json` contains the four exact paired
prefixes, the fixed blocks, and the two new compatible returns. It stores
words, not sampled proof outcomes. `assets/transport_continuation.json`
contains 24 full forward construction traces, ten sources with seventeen
complete target words, 135 crossing-classification source words and 25
empty-cell controls. These are explicit selected sets, not an unbounded
coverage claim or a probability model.

The entry point runs these additional legs:

- `util/contracting_tail_checks.py` derives every connector coefficient from
  its affine map, checks the four complete finite remainders and the exact
  integer base and ratio inequalities for the Rhin tail, and verifies 96
  independently composed words. It also checks the counterexamples to
  commutation and decreasing-ratio shortcuts.
- `util/short_return_checks.py` enumerates the complete first-return paths
  of length at most six, with both exponents in 1..5, |h|<=6 and |U|<=5000,
  and checks all 107 returned loops. It independently reconstructs both
  height-three full-U source counterexamples from their paired words.
- `util/return_envelope_checks.py` checks the five reset macros, the complete
  logarithm grid 1<=t<=33620 and all 117 remaining triples. It composes 256
  actual tails and 2048 exact identities, including 27 full source checks.
- `util/recomputed_pole_checks.py` derives the B^5C center and its four new
  coefficients, checks both logarithmic tails and the empty finite
  remainder, and composes 100 identities and eight positive full-U sources.
- `util/continuation_checks.py` replays the 24 traces and verifies their
  final unedited literal half seam. It checks every enumerated reverse
  edge against the original forward operation on the thirteen native
  controls; reconstructs all seventeen target cycles and their exact height
  lifts; corrects the distinction between h and U crossings; and completes
  all 25 empty-cell joins. The two above-one empty controls are checked
  against explicit shorter cycles at the same forcing.

All checks use the shared explicit Checker callback and remain active under
`python -O`. No leg imports disposable discovery code or reads a private
path. The finite remainders and identities support the mathematical proofs
on the claim pages; the infinite exclusions additionally consume Rhin's
published inequality with its stated qualification. No new independent
verification tier or complete ordinary-source acceptance theorem is claimed.


## Ordered cuts and signed bridge inputs

L2698-L2702 have elementary written arguments and the following finite
interface checks. They consume no logarithmic estimate.

- `assets/cut_controls.json` holds the four long-arc loop counts, eight
  balanced sample counts, seven small qualified leastness words, and
  thirty-two additional discovered source words. The list of discovered
  words is not a completeness claim for their discovery domain.
- `assets/signed_bridges.json` holds 300 exact source words and their
  shorter target height words, together with the three finite graph
  restrictions. These 300 records contain 299 distinct rooted words;
  the last group repeats one length-82 word. These are mathematical witness inputs, not cached
  computed values or pass records. The full list is a selected set,
  not a complete enumeration of the bounded graphs.
- `util/ordered_reset_checks.py` derives the two balanced macro slopes,
  checks all reset concatenations through 128 macros and the linear
  bounds, reconstructs eight positive primitive full-U completions,
  and checks three ordinary local cylinders that fail physical closure.
  It also checks four large-width sources and their local context cuts.
- `util/cut_spacing.py` reconstructs source values in linear time and
  computes each selected determinant independently from its two arcs.
  `util/cut_checks.py` checks sixteen native controls, all 135 retained
  full-U words and 25 empty cells, the seven small controls and the
  thirty-two additional words. It pins the named cut quotients and
  M-denominators, every antipodal quotient of the denominator-233
  counterexample, its shorter target, and the distinct-context example.
  The first-mismatch and smooth-core bounds are also checked on all
  six ordinary sign/multiplier cycles.
- `util/signed_bridge_checks.py` reconstructs all 300 words, every signed
  graph edge and all declared bounds. It replays every retained target
  as an unedited literal half seam at the actual reduced forcing.
  All have context cuts; twelve selected words also undergo the stronger
  dyadic and mixed-core tests and the complete residue-gap detector.
- `util/twin_selection_checks.py` checks the twin signed-sum identities
  on all native sources and exhaustively enumerates the seven named
  corner, sign-side and endpoint-order counterexample strips.

Every check is called by `main.py` through the explicit Checker callback,
including under optimization. Inputs never come from scratch or generated
output. Diagnostics are written under ignored `output/`. The extra legs
ordinarily take tens of seconds; busy-host runtime can be longer. None of
these finite tests supplies a universal strict cut, ordinary unit target,
global leastness, sign separation or finite source coverage.

## Full-phase carries and arbitrary-cut samples

The written argument for L2703 and the exact refutations L2704-L2705
use the following additional retained inputs and checks:

- `assets/full_phase_controls.json` contains the three exact counterexample
  words, two shorter actual-forcing cycles, and five balanced F/E sequences
  with selected arbitrary cuts. It contains inputs, not computed success
  records. `util/phase_displacement_checks.py` reconstructs all phases,
  tests every repeated signed-state pair in the two local-cut controls,
  and checks their minimum real gaps and the nonintegral return centers.
  It also checks the cyclic coefficient defect and every successful target
  in the selected small native strips: 6502 targets from the 14 one-switch
  cases among the 16 native words, retaining only strips of at most 20000
  legal words for enumeration. Every target avoids both source tracks at
  every phase. The five balanced completions have the exact large totals
  and successful cuts stated in full_phase_carries.
  The helper also reads L1057's retained `evidence/assets/word.json` and
  checks every unweighted phase-pair core, its large minimum and amplitude
  using integer arithmetic alone; it does not rerun or consume that
  claim's stronger weighted-pair proof. The existing continuation helper
  checks the one-switch property of both size-qualified empty strips.
- `assets/cut_supplier_sources.json` contains 13230 conductor-source
  inputs, 2174 trajectory-source inputs and 82 near-critical inputs.
  Each row gives reduced forcing, ordinary starting phase, period, total,
  optional dyadic cut pair and mixed cut pair. Integers are decimal
  strings where needed. `util/supplier_sample_checks.py` reconstructs
  each primitive closed word, both conductors and every U phase; it
  recomputes each selected cut from the two complete arcs. It checks the
  stated size-qualified subsets, all return-restricted and real-spacing
  counts on the first set, and distinct rotation classes within each set.
  Overlap between sets is permitted. No discovery-domain completeness is
  asserted.
- `assets/target_selection_sources.json` contains 2538 forcing, start,
  period and total tuples. The same helper verifies full U, changing H,
  exactly one U sign switch and nontrivial actual-forcing gate for every
  source. It streams every legal periodic height word and its residue,
  checking the legal count independently by dynamic programming. The
  totals are 23781604 legal words, 2407751 accepted words and four empty
  strips; all empty strips fail minimum>1. The largest strip has at most
  20000 legal words. These are finite counts, not an existence theorem.
- The helper also derives an exact cyclic-product minimum bound and
  enumerates all cycles of primitive period at most 28 at forcings 61
  and 107. The only results are the two fixed phases 1,61 at forcing 61
  and the fixed phase 107 at forcing 107. Counting all period-one cycles
  as fixed is essential; this bounded census supports no claim about
  longer periods or other forcings.

The source lists retain only exact mathematical inputs. Discovery scripts,
resource-capped searches and broader experimental census summaries are not
dependencies of the evidence. The main entry point invokes both new
helpers under the explicit Checker callback, including with `python -O`.
