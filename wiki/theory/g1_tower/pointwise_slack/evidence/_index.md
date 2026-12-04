---
name: theory/g1_tower/pointwise_slack/evidence
desc: |
  Exact fixtures, counterexamples, complete joint-history and pivot prices, and finite tree diagnostics for the pointwise-slack claims.
tags: []
sources: []
created: 2026-10-28T02:39:59Z
updated: 2026-10-28T20:02:16Z
---

# theory/g1_tower/pointwise_slack/evidence

[[theory/g1_tower/pointwise_slack/_index|..]]

[[theory/g1_tower/pointwise_slack/evidence/history.py|history.py]]: ...

[[theory/g1_tower/pointwise_slack/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/pointwise_slack/evidence/main.py
```

The checker uses Python integers, rational arithmetic, and gmpy2. Its
default run replays all retained paths and floors, all chronological
blocks of the 256-edge fixture, the exact uncrossing and tail controls,
source-join identities, positive flags, the explicit Taylor truncations,
the scale rule, an all-subset binary search through twelve edges, and
both packet rules. It also reconstructs the source-one segment loop,
the fixed-source two-edge relation families, a same-clock large-toll
control, saturated prefix kernels, and exact projected-lift denominators.
Complete orthogonal and constant-prefix map/frame heights are computed
at geometric ratios 4,60,100,1000. All maximal minors of the small
shared-boundary tests and arbitrary packet taxes with holes are checked
using integers and rational arithmetic. FLINT supplies exact matrices
and candidate reduced bases; every resulting relation and unimodular
transformation is checked. No shortest-vector claim is made.
Expected runtime is a few minutes or less. `--quick`
omits the legacy pair-packet and source-chain subset searches and reduces
random algebra controls; exact counterexamples and complete path replay
remain included. Every theorem obligation uses
the shared Checker and remains active under Python optimization.

The 256-edge and two longer-clock finite witnesses are exact finite
constructions: they do not establish infinite extendibility. The source
one uncrossing path and the two CRT tail controls are explicit local
counterexamples with the scopes stated on their owning claims.
The smaller scaled path checks the distinction between pair gcd credits
and the full arity-dependent credit. No corrected large-arity optimum
is claimed by a numerical surrogate.

Packet selection and displayed exploratory prices use floating logs.
Their chosen integer trees are replayed exactly, but no global optimum
is certified. The interval optimum used for the uncrossing refutation
is instead computed by exact rational products. No finite check proves
the uniform price bound or the infinite clock theorem.
Required inputs live in `assets/`; disposable diagnostic output goes
only to ignored `output/`. No cached success file is a premise.

## Joint history, pivot costs and refinements

The main entry point also runs the complete `util/history_checks.py`
leg. It can be replayed separately with

```sh
uv run --no-sync python wiki/theory/g1_tower/pointwise_slack/evidence/history.py
uv run --no-sync python -O wiki/theory/g1_tower/pointwise_slack/evidence/history.py
```

Both commands run the same finite checks; `--quick` does not truncate
this leg. Its expected runtime is under a minute on a typical workstation.
`history_common.py` reconstructs ordinary integer paths and the CRT C=1
controls. `history_pairs.py` checks the complete primewise gcd identity,
both strict valuation estimates and the 27 place choices.
`history_spans.py` retains ties, reversals, every coefficient of the
selected three-prefix relations, zero evaluations and all four stopping
scales. `history_repairs.py` recovers every original C_i and its full
difference price, then checks exact rational truncated tails, their
guards, signed digit refinements and translated floor failures.
`history_pivots.py` reconstructs both polynomial families and the full
local and accumulated pivot tables with their actual source forms.

The orchestrator replays the original source-one 256-edge path, the
paid source-one and source-113 controls, three specified C=1 words,
all sixteen polynomial controls with their actual floor failures, and
all three retained cycles. It also checks the 2<=D,K<=24 two-edge
valuation-branch test, a profitable control outside the floor model,
a nonreturn zero source form, adaptive pivot cuts, commuting source
valuations, the scalar burst-clock formula, and native minus/five
zero branches with their actual signs and multipliers. No fixture is
silently taken to be an infinite extension or a Collatz orbit.

For the cycle asymptotic of
[[theory/g1_tower/pointwise_slack/L8869_two_pivot_source_cost/_index|L8869]],
it verifies the four nonzero form hypotheses, positive cycle contraction,
uniform c=10 envelope and valuation stabilization at 1,2,4,8,16
repetitions ending at the same nonreturn phase. The all-length statement
is the separate prose proof, not an extrapolation from these samples.
All decisive signs and gcds are exact integer or rational checks;
floating logarithms only display their sizes. Every new obligation
uses the shared Checker through `history_support.py`, remains active
under Python optimization, and fails closed on an unchecked exception.
The diagnostic `output/history.json` is disposable and is regenerated.

The [[research/spine_potential/pointwise_slack/history|joint-history]],
[[research/spine_potential/pointwise_slack/pivots|pivot]], and
[[research/spine_potential/pointwise_slack/refinements|refinement]] pages
state the exact finite scopes and the original-toll payment left open.

## Input roles and provenance

`assets/slow_256.json` is the exact source-one 256-edge slow-clock
construction. `assets/clock_120.json` and `assets/clock_160.json` are
finite residue-search constructions from sources seven and eleven with
120 and 80 edges. Their fixed envelope constant is 20. The checker
independently reconstructs every bank from the listed clocks and tolls;
it consumes no search transcript or growth heuristic.

`assets/source_113.json` and `assets/source_one.json` encode the explicit
three-edge gadget and its two-edge entry in L8835. Both use c=2.
`assets/scaled_two_edge.json` multiplies the first two slow-path banks
and tolls by five and retains c=20. The tail controls are constructed
from their specified modular formulas inside the checker, and the
polynomial controls from the formulas on the research tree page.
No finite witness is assumed to have an admissible infinite extension.

The additional controls require no cached search output. Their formulas
are retained in `util/relations.py`, with their scope in
[[research/spine_potential/pointwise_slack/relations|the relation analysis]]
and [[theory/g1_tower/pointwise_slack/L8844_small_cutoff_segments/_index|the
segment-loop refutation]]. `util/normalization.py` consumes the exact
fixtures and the polynomial paths reconstructed by `util/packets.py`.
The [[research/spine_potential/pointwise_slack/blocks|complete block-price
table]] is regenerated from those inputs; the deciding comparisons use
integer powers. Floating logarithms display sizes and diagnostic required
constants only. Neither a small residual nor successful finite replay
establishes the open arithmetic conversion.

## Profile, tail and signed controls

`util/cycle_scopes.py` replays the five-edge cycle through source one
at 1,10,100,1000 repetitions, retaining the complete scale-60 residual
and its linear carry. These are controls for the distinct T, U and AC
cycle consequences, not a refutation of the path target.
The fixed-bank cycle-ladder implication and conditional compactness
equivalence are proved in prose; no finite enumeration certifies them.

`assets/floor_cycle_controls.json` holds three complete lists of
(D,K) pairs for the ceiling recurrence from bank one, with minimum
(D,K) pairs (99,183), (5,235), and (4,241). `util/floor_cycles.py`
reconstructs every bank and toll, checks positivity, units, floors,
return to one and the exact minima, and computes the least integer
envelope constants 10,85,85. It also applies both complete and
selective tree rules. These explicit finite inputs require no search
transcript. They are not a growing-clock ladder or an infinite-path
refutation; the equal-clock price theorem is inapplicable to them.

`util/tail_controls.py` reconstructs finite real tails and checks their
multiplicative identity exactly, checks flat packet bounds with all gcds,
and reconstructs the local amplification and sparse-endpoint refutations.
The CRT source formula is retained in that module. Each such finite word
is checked independently; the sources are not identified across lengths.
`util/tail_stopping.py` tests the uniform analytic bound on monotone,
equal, downward-jump and cubic-spike clocks. Its actual paths retain all
banks and floors with c=1. Logarithmic stopping prices are diagnostics,
while the uniform analytic estimate has a separate proof. No estimate
of ordinary-source arithmetic is inferred from a real-tail check.

`util/dual_index.py` constructs the complete canonical source-one frame,
including all 256 edges, and checks its denominator/index trade. It
tests adaptive volume cuts and geometric cuts with actual and floor
weights, all source and block gcds, historical boundary prices and the
coordinate-box normalization. Small native minus and five congruence
modules are enumerated exactly. The paid polynomial entry/return
controls keep their original floor failures.

`assets/short_dual_rows.json` contains the exact integer numerators of
selected unit-source-phase short rows on the 32- and 64-edge prefixes of
`slow_256.json`, generated by integer weighted lattice reduction.
`util/dual_witnesses.py` independently checks each denominator, dual
membership, strict weighted norm, zero evaluation, full prefix support
and exact coordinate valuations. No candidate generator or optimality
claim is required to use these witnesses. Their large coefficient costs
are diagnostic examples, not a bound over all short rows.

All these exact checks also run in quick mode. Required formulas and
witnesses are in this evidence home; no result depends on a search
transcript or temporary research file. The shared Checker remains
active under Python optimization.

`assets/finite_prefix_controls.json` retains nonempty finite paths from
sources one and seven with K in [k,k+8], k in {96,128,160,192}, c=20,
and D>=2. They were selected by a width-ten search through forty edges,
testing every D allowed by the envelope window at visited states.
The retained checker independently replays the paths and their diagnostic
supplier ratios. It does not depend on the search trace, infer a uniform
constant, or claim that a failed search prefix has no extension.

## Source fibres and complete tree prices

`util/place_separation.py` exhaustively counts accepted odd residues
at the seven short clock words stated in L8854, checks the rational
Haar-tail bounds, and reconstructs ordinary CRT paths with unit,
ceiling, alternating and sharp-drop toll schedules. It verifies the
canonical source one at all 256 retained prefixes, the K=105
pointwise first-moment counterexample, the changed-multiplier
constant-bank control, source-address congruences and the complete
three-place product identity. Required paths are generated by the
explicit exact formulas in that module, not read from cached output.
The prose proof supplies the measure and dimension statements.

`assets/tree_price_witnesses.json` retains the exact binary merges
chosen by the unrestricted full-price rule, and the packets chosen
by the selective four-leaf rule. Leaf indices refer to the affine
leaf order; a binary merge creates the next available index. Its
extra paths keep the exact sources, clocks, tolls, floor-failure
indices and finite envelope constants for the polynomial and
equal-clock controls. These data were selected by the rules defined
in `util/tree_prices.py` and `util/selective_trees.py`. The retained
replay checks disjointness, complete coverage, every full gcd and
both complete identities independently of the selectors.

`util/tree_prices.py` also checks the exact prime-flow product and
the nonnegative charge of primes absent at every leaf, including
the valuations at 113 in the two source controls. It checks the
harmonic diameter bound against exact all-subset binary dynamic
programming through ten points and 270 arbitrary trees of arity
at most four. Equal-clock subtotal bounds are checked on all 8191
nonempty subsets of each of two twelve-edge controls. These are
finite tests of the complete prose proofs of L8855-L8857, not
computational substitutes for their asymptotic arguments.

`util/source_calibration.py` reconstructs the short-range exponent
counts on the actual banks and compares the explicitly specified
per-edge radical majorant by integer powers. It imports neither
an equidistribution theorem nor abc. Its exact toll ceiling is
computed once per clock, so it does not raise each candidate to
the thousandth power.

All these new checks run in both full and quick modes. The entry
point writes only disposable diagnostics to ignored `output/`.
The new obligations remain active under `python -O`, as does the
retained-witness replay. Numerical tree selection is not a global
optimum claim, and no finite control excludes an infinite path.

## Small-source spans and local refutations

`util/small_source.py` reconstructs the shifted geometric cuts at ratios
2,4,8,16,19,60 and checks both multiplicative ledgers exactly, including
all source and boundary banks. Only completed stopping blocks are used.
The fixed-cardinality refinement prices include every added cut bank;
their floating logarithms display costs, without certifying a global
partition optimum.

Every contiguous segment of `slow_256.json` satisfying the exact
source/span test is checked against the stated FSS inequality with
A=2, B0=0 and epsilon in {0,.02}. There are 5071 eligible segments at
lambda0=15 and 1913 at lambda0=100. Integer-power comparisons decide
both eligibility and the inequalities; successful finite tests are not
an all-length supplier. The three retained complete cycles are replayed
again for their conditional mean-clock ratios, with the source term and
the minimum D kept explicit.

The toll-seven construction is checked by exact modular exponent lifting
at K=3,12,30,100,300. A huge terminal is represented by the exact formula
(3^D+7)/2^K, with divisibility, oddness and the unit-three property supplied
by the congruence and the prose proof, rather than by allocating 3^D.
The exact floor at K=3 is checked by integer powers. Separately, the
complete scan of sources through 2^20 at D=K=300 uses an exact integer
thousandth-root cutoff and reconstructs all three accepted unit edges.
This certifies precisely that bounded scan, not any growing window or
eventual depletion claim.

The local-potential counterfamily at K=40,100,300,1000 retains each
ordinary source and terminal, checks its c=1 envelope and floor, and
tests the A=2 failures by integer powers. The prose refutation handles
every fixed coefficient choice. All four finite examples lie outside
the tested source/span ratio 100; none is a fixed-source infinite path.
Native minus and five cycles are checked with their actual signs,
multipliers, native units and floors. These checks run in full and quick
modes and use the shared optimization-safe Checker. The
[[research/spine_potential/pointwise_slack/spans|small-source analysis]] and
L8858-L8862 state exactly which results are proved, false, or open.

## Clock thresholds and complete joining prices

`assets/threshold_witnesses.json` retains only the ordinary sources,
clocks and tolls of three one-edge continued-fraction witnesses and
three two-edge lattice-selected witnesses. `util/clock_thresholds.py`
reconstructs every bank, unit condition, exact floor and the excess signs
at delta=.02,.01,.005. The discovery searches are not dependencies.
The floor-failing rows constrain only the unfloored fixed-length result;
no finite excess refutes a supplier with unspecified B0.

The same module constructs the exact D=K=200 bit-surrogate false
positive, the sharp-drop C=1 pairs (1000,2),(2000,40), the three-edge
coefficient test at clocks 3,4,5, and the repeated C=1 blocks at
(K,j)=(3,3),(12,10),(40,4),(40,101). It checks all 2400 nonzero
coefficient vectors in the specified box, every periodic divisibility,
all 255 adjacent reversal failures, the 32 small commutators, and the
exact product comparison for direct joining costs. The three existing
cycle lists are replayed with their minimum D and zero shifted source.

`util/join_prices.py` reduces the actual rational fixed-point differences
and every signed triple of bank differences to primitive form. It checks
the full first-difference equation, both gcd identities and all dyadic
span credits. At delta=.01, integer powers decide every selective
gain, including the eight explicit block constructions in the
[[research/spine_potential/pointwise_slack/joins|joining analysis]]. Every
cut bank and the original source/toll product are retained; compressed
toll floors are tested and their failures reported. These concrete
rules all give exactly zero selective gain. No global optimum over
partitions or general all-length impossibility follows.

The local height counterfamily is reconstructed at k=12,40,100,300,
checking every bank, c=1 envelope, reduced numerator and denominator,
and exact A=2,delta=.01 comparison. Full-prefix reduced denominators
are checked on [12,13], [40,40,40,40], [40,41,42,43], including
the finite-tail bound, U'/2^N and source-paid denominator bound.
The proofs of the infinite counterfamily and fixed-length threshold
remain the prose arguments of L8863 and L8866; no numeric replay
replaces them.

All these checks run in full and quick modes, use the optimization-safe
shared Checker, and need no temporary files. Their own replay takes
about a second; the whole entry point retains its broader runtime and
coverage described above. Diagnostic JSON is written only to ignored
`output/`. Exact inputs are corpus assets or explicit modular formulas;
floating logs display prices but decide no claimed success or failure.
