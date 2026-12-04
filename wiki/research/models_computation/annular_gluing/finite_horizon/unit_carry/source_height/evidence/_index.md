---
name: research/models_computation/annular_gluing/finite_horizon/unit_carry/source_height/evidence
title: "Exact source-height evidence"
desc: "Twenty-six deterministic groups replay exact source cells, finite profiles, first crossings, complete anchor partitions and controls; a separate full census checks the finite anchor floor."
tags: []
sources: []
created: 2026-10-27T09:49:39Z
updated: 2026-10-27T18:14:49Z
---

# Exact source-height evidence

[[research/models_computation/annular_gluing/finite_horizon/unit_carry/source_height/_index|..]]

[[research/models_computation/annular_gluing/finite_horizon/unit_carry/source_height/evidence/anchor_census.py|anchor_census.py]]: ...

[[research/models_computation/annular_gluing/finite_horizon/unit_carry/source_height/evidence/main.py|main.py]]: ...

[[research/models_computation/annular_gluing/finite_horizon/unit_carry/source_height/evidence/produce.py|produce.py]]: ...

***

From the repository root, the default command runs all twenty-six groups:

```sh
uv run --no-sync python wiki/research/models_computation/annular_gluing/finite_horizon/unit_carry/source_height/evidence/main.py
```

Use `--select L5720`, `L5721`, `L5722`, `L5723`, `L5724`, `L5725`, `L5726`, `L5727`, `L5728`, `L5729`, `L5730`, `L5731`, `L5732`, `L5736`, `L5737`, `L5738`, `L5740`, `pinning`, or `transport` for a
declared subset. The claim-local entry points select their own groups. L5733, L5734 and L5735 are aliases of the shared L5729 calibration group; L5741 selects the L5736 family checks.
There is no reduced-range mode. All comparisons use integers or exact
Fraction arithmetic; all obligations remain active under `python -O`.
Expect about fifteen minutes and below 2 GiB; the full L5731 partition dominates runtime. A successful full run reports
`ALL CHECKS PASS (26 checks)`, one named aggregate per group; a failed
internal obligation raises an exception and produces nonzero exit status.

## Coverage and limitations

| Group | Complete declared finite scope |
| --- | --- |
| `lift_test` | Every prefix of the L5013 word, complete actual words at 1723519, 6649279, 16408062403, 10383226991, and four native cycle minima; Euclidean digit compared with full inverse; exact first empty old-witness intervals. |
| `test_cells` | Entire annulus 37 for L5013; full-annulus closures at both occupied G3 sources and four native cycle minima; direct Fraction comparison on all ten surviving grid points from six small-source words. Incomplete cells are explicitly counted. |
| `free_tail_tests` | All 3128 configurations with prefix lengths 1–3, letters 1–3, and the displayed finite horizon ranges; exhaustive continuations through both exits. Three early rational completions and native run-height controls. |
| `late_rational_completion` | Prefixes \((m,\ell)=(1723519,200),(6649279,224),(8400511,217),(10383226991,331)\); all literal valuations and complete rank comparisons; opposite certificate boundaries at \((1723519,201),(8400511,218)\). |
| `attack_tests` | Twelve named literal prefix envelopes; seven progression bases 3, 5, 7, 27, 31, 63, 127 at each parameter 0, 1, 2, 17, \(2^{20}\); source-truncation contrasts; native cycle minima and the L5013 rational control. |
| `replay_late_witness` | The entire retained 778-letter word, source formula, strict ranks, all 303031 period forms at three exact points, both real neighbor constraints, the first false source digit, and four native cycle controls. |
| `supplier_bound_test` | All odd sources 3–1023 and twelve named larger sources; full allowed coarse-guard range, both parameter choices and exact quantitative decrease; native guard failures. |
| `paired_sources` | Twelve named source pairs; the first-mismatch family at \(k=3,4,5,10,20,40,80,160\); exact discrepancy counterexamples and four native cycle controls. |
| `coupled_carry` | 80 steps each on five literal pairs and four native pairs, 720 total; affine and normalized carry identities and the exact negative-carry instance. |
| critical_supports | Ten nonimmediate literal sources; exact critical inequalities, reverse ballot constraints, integer support caps, two rational controls and four native cycle failures. |
| integer_profiles | 2490 budget evaluations across all three maps; six long current and six long next runs; fifteen delayed-burst inputs; four deep-source profiles and four native failures. |
| boundary_profiles | Every original comparison through the first exit on the twelve deep-source inputs and the four native controls. |
| deep_sources | Twelve deep sources: exact first rank drops, minimal observed envelope prefixes, exit-height counterexamples, moving and repeated supports, ordinary versus rank dips, native failures and Q32 calibration. |
| dual_cells | Full forward/reverse occupancy and every reverse suffix for both rational witnesses, four actual literal sources and four native minima; selected supporting prefixes and the lower-endpoint/parity tests. |
| terminal_progressions | Every combination of y=3,27,1723519 and z=1,3,17 at K=A+1; exact padded endpoint, allowed comparison and both guards; native terminal controls. |
| source_refinements | Thirty exact source windows, thirteen deep-prefix tests, twenty complete short reverse extinctions, C2 and weighted-stopping counterexamples, greedy reverse counterexample, common-gain cuts and native controls. |
| suffix_bounds | Exact suffix/minimum-rank inequalities and exclusion implications on eight literal sources and native controls; strict logarithm routine on all positive pairs below 120. |
| shell_checks | Signed-shell bounds on four large literal sources and native maps; both complete short gain trees; 1989 paired-profile inputs; L5013 annulus rejection and exact occupied source controls. |
| anchor_certificates | Complete partitions for anchors 32428961494589 and 102328708446629: all 264259 and 25674322 visited cells, exact child-count conservation, every guard and all singleton ranks; a visit cap fails. |
| rational_anchors | Four rational sources replayed from reduced fractions with actual valuations, full rank windows, exact fixed integer anchors, original binary rejection and neighboring integer rank checks. |
| finite_profile_checks | Every required envelope query at four anchors; a 3000-bit source; one complete 51952-cell partition; five arbitrary-depth shell-family instances; budget exhaustion must fail. |
| crossing_checks | Ten named nonimmediate first crossings, four actual common-profile window checks, both exact rational failures at their first integer crossing anchors, and four native controls. |
| crossing_certificates | Complete partitions at three first-crossing anchors with gain cap 12: 139337, 222300 and 3251121 nonempty cells; every original source is accounted for and every singleton rank is checked. |
| horizon_transport_checks | 724 exact carried-profile identities, two native-horizon reset and cap counterexamples, and five increasing budgets on the native minus cycle through 5. |
| pinning_checks | Exact scalar comparisons, four free-prefix counts, a 10000-anchor slice, one complete anchor partition, an occupied joint CRT cylinder, three literal digit-count examples and eight flat-anchor shell tests. Floating values only illustrate the exact checks. |
| block_height_checks | Six named literal sixteen-block tests, the exact failed original-window bridge at 2081751768559, and four native cycle controls. No uniform block contraction is claimed. |


The twelve older sources used by the original groups are
1723519, 3732423, 5649499, 6649279, 8400511, 9973919, 10507503,
13298559, 14960879, 15761255, 16408062403, and 10383226991. The source
files expose the smaller finite ranges and every stopping condition.

The general proofs of L5720, L5721, L5724, L5725, L5727, L5728, L5729, L5730, L5736, L5737, L5740 and L5741 are mathematical arguments on their
claim pages. These finite checks calibrate their implementations and
examples. They do not prove integer P16, a universal transport rule, or
universal c=32 coverage. Native \(3n-1\) and \(5n+1\) cycles are tested
in their own arithmetic, not by replaying a literal \(3n+1\) word.

## Inputs and implementation dependencies

The new exact witness lives with
[[theory/models_computation/annular_gluing/L5722_closed_window_period_coverage/_index|L5722]],
at `wiki/theory/models_computation/annular_gluing/L5722_closed_window_period_coverage/evidence/assets/late_period_witness.json`.
It contains the accepted finite word, nearby integer, and precision
parameter, selected by a finite search over irregular all-ones runs and
valuation-2 breaks. The replay validates the source, length, positive
letters, total valuation, and every claimed property, without a search
seed, cached success, or byte pin.

The earlier input is
`wiki/research/models_computation/annular_gluing/finite_horizon/unit_carry/evidence/assets/period_height_witness.json`.
The four new rational sources and complete incoming words are retained in
local assets/rational_bridge.json and assets/rational_buffer.json.
They were constructed by reverse credit scheduling with the fixed integer
anchor and then independently replayed from the stored fraction.
The bridge inputs impose bounded one-runs and a short integral suffix.
Local assets/glide_inputs.json contains thirty selected integers, with no
external record-table assertion used as a premise.
The two complete anchor partitions regenerate their objects from the two
integer anchors and gain thresholds in their helper source.
All other inputs are explicit integers and finite ranges in the helper source. Required implementations are local `util/` and the held
`windows.py`, `periods.py`, and `checks.py` under the sibling
`unit_carry/evidence/util/` directory, plus the shared `tools.Checker`
and `tools.evidence_parser` harness. Everything resolves by repository
path in an ordinary clone. The existing public window/period helpers are
loaded under a distinct module namespace so the two `util` folders do
not shadow each other.

Disposable JSON products go only to ignored `output/`, or an explicitly
chosen `--outdir`. They are not retained premises. No external theorem,
network access, private path, discovery log, or floating-point decision
is required.

## Complete finite anchor floor

The separate `anchor_census.py` regenerates the full L5739 census:

```sh
uv run --no-sync python wiki/research/models_computation/annular_gluing/finite_horizon/unit_carry/source_height/evidence/anchor_census.py
```

It covers every odd anchor congruent to 2 modulo 3 below 2^29. The exact
depth-40 reverse gain test, source-cap test and thirteen complete source
partitions are implemented in `util/anchor_floor.py`. Its named anchor
tuples are input checks, not substitutes for the census. Expect tens of
minutes and below 2 GiB. The claim-local L5739 entry point runs this same
full check. A `--quick` run covers only [4194304,4254304), exactly 10000
eligible anchors, and cannot establish the full floor. The optional
`--part p --parts P` covers one explicitly reported disjoint part; every
part is required for the complete interval. Outputs go to ignored `output/`
or an explicit `--outdir`. A cap or missing partition fails the check.

All new original-source certificates use the finite budget
max(H(z),17D); a tail-to-one oracle is not required. The retained `tail`
helper is used only as a bounded calibration reference on named anchors.


## Calibrated inverse discovery probe

The optional produce.py explores exact integer predecessors of three
fixed supports while retaining the known difficult paths from
1224961663 to 4607, 7219136416377236271195 to 23956240843471, and
51173735510107 to 54194779318049. It queries finite profiles and first
rank drops with exact binary lifting, and cross-checks five newly
encountered nonimmediate cases with the direct window constructor.

From the repository root:

~~~sh
uv run --no-sync python wiki/research/models_computation/annular_gluing/finite_horizon/unit_carry/source_height/evidence/produce.py
~~~

The default is width 128 and depth 800, with ordinary inverse letters
at most 8. A reference path may retain a larger exact letter. Expect
under five minutes and below 4 GiB. The optional --calibrate-only
replays just the three complete reference paths. Outputs go to ignored
output/inverse_probe.json or --outdir, never to assets automatically.

This is a deliberately biased finite beam, not an exhaustive inverse
tree or a proof of the open exit-rank comparison. The separated support-height comparison is refuted by L5733. It relies on specified
finite anchor paths to 1 only for this search. The universal finite
profile definitions and critical-support bounds do not assume convergence.
At the terminal state the profile maximum is zero; horizon endpoints
used for nonimmediate sources occur before that terminal state.

The twelve deep-source inputs are listed on
[[research/models_computation/annular_gluing/finite_horizon/unit_carry/source_height/deep|the hard-instance page]].
The ten critical-support inputs are 30957503, 21146727, 1224961663,
1837442495, 1451806415, 51173735510107, 100759293214567,
268360655214719480367, 6852539645233079741799 and
7219136416377236271195. Integer literals and exact public word assets
are the retained inputs; no discovery output is a premise.
