---
name: theory/models_computation/moving_height_blocks/evidence
desc: |
  Rebuild exact native block transfers, source windows, inverse envelopes, paired carries, controls and descent witnesses.
tags: []
sources: []
created: 2026-10-28T04:10:00Z
updated: 2026-10-28T23:10:58Z
---

# theory/models_computation/moving_height_blocks/evidence

[[theory/models_computation/moving_height_blocks/_index|..]]

[[theory/models_computation/moving_height_blocks/evidence/main.py|main.py]]: ...

[[theory/models_computation/moving_height_blocks/evidence/query.py|query.py]]: ...

***

## Run

From the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/moving_height_blocks/evidence/main.py
```

The full run uses Python integers and Fractions plus the repository
`Checker` harness. The large source-window queries compile native replay
with a C11 compiler supporting unsigned 128-bit arithmetic, 64-bit
`unsigned long`, GMP and `pkg-config`. `CC` may select the compiler;
`pkg-config` supplies its GMP flags. The checked fast path falls back to
GMP before overflow. No network, solver, private path, Lean build, or
downloaded paper is required. Expected full runtime is tens of minutes.
Builds, generated interval rows and replay logs go only under ignored
`output/` subdirectories and are regenerated on each run.
The same obligations remain active under `python -O`. Exceptions, compiler
failures, incomplete replay and exhausted search limits produce nonzero exit.

`--quick` reduces the carry range from odd sources below 2^16 to below
2^10 and changes the two-block source cutoff from 2^44-1 to 2^40-1.
It also reduces the small source-cover domains and omits the 40 large
queries in `assets/source_queries.json`. It therefore does not establish
L9737's full cutoff or the finite premises of L9745 and L9746. All named
source witnesses, native controls, positive replay cases and forced GMP
fallback remain checked in either mode.

## Coverage and inputs

`assets/witnesses.json` retains five D15 sources, nine four-jump-bound
counterexamples, seven two-Syracuse-jump-bound counterexamples, and eleven
large sources with first B-descent index five. The first four D15 integers
also occur in the cited jump paper; their moving-height B data are
recomputed here. The other inputs are explicit retained search witnesses,
with no minimality or novelty claim. Small calibration seeds are also kept
in that file for reuse. Exact formulas such as 2^5314-1-2^5298 are parsed
as sums and differences of powers, never by unrestricted expression evaluation.

The seven original calibration sources and five native control sources are
explicit constants in `main.py`. Its four further orbit-union seeds are
also explicit integers; no unverified record property of those seeds is
assumed. Every orbit state used by L9737 is reconstructed from them.

`assets/source_queries.json` retains exactly 40 query inputs: eight
two- and three-block full-cutoff queries at four nonmultiples of 3 among
the D15 sources, 24 specified two-block orbit mergers with native tails,
and eight full-cutoff queries at two common heads and lengths 1 through 4.
The latter heads are 2600012049341427823 and 3466682732455237097.
Each row gives its endpoint, original-source cutoff, length, candidate-entry
count and expected fibre. These are checked mathematical inputs, not cached
success records. Tails, cutoffs, interval covers, entry counts and complete
native hit sets are reconstructed. The 24 merger rows are not claimed to
cover the entire earlier orbit union.

The required clauses are:

- L9733: exact cumulative carry, fixed-original reserve, all original
  first-descent indices, native controls, carry extrema, and complete parser
  checks below 2^16. General prefix intervals are checked below 2^14.
- L9734: 1,628 native insertion cases, whole-boundary coalescence at four
  insertion multiples for twelve source witnesses and all five controls,
  and exact regeneration of finite minimal-word representatives.
- L9735: the explicit 16-transition synthetic play, its changing heights,
  all relaxed guards and original-source reserves, rejection by the full
  parser, and the actual source's immediate block descent.
- L9736: all five sources' first fifteen comparisons and descent at sixteen.
- L9737: exhaustive forward/inverse comparison below 256 for all three maps;
  all one-block, finite orbit-union, and two-block exclusions at their
  stated cutoffs. Completion is required, not inferred from an empty
  partially searched list.
- L9739 and L9740: every named large jump witness, range and first-descent
  index, with native definitions kept distinct. Eleven further large
  five-B-boundary witnesses and the shortcut/B relation are also checked.
- L9741: 402 actual endpoint-family members across the native maps and
  seven large symbolic exponent families. Enormous powers of 2 are never
  allocated for the symbolic cases.
- L9742: two-block cover inclusion for all odd originals below 2^12 and
  three-block inclusion below 2^10 on all three maps; exact fixed-endpoint
  guards use integer bit lengths and rational arithmetic. Every large
  candidate is replayed with its original threshold unchanged.
- L9743: forward minimum-source profiles versus independent per-original
  replay for all 511 odd originals through 1023, at every boundary through
  sixteen, on all three maps; 2,019 insertion-family parameter-cutoff tests;
  all seven originals, five D15 witnesses and five controls at first-valuation
  insertion multiples 0,1,2, retaining full cumulative carry.
- L9744: complete small native fibres and the same-cutoff counterexample
  1055 -> 10151 -> 12197, with 12197=4*3049+1 and common next head 21991.
- L9745: every row in groups `four_targets` and `orbit_mergers`, with full
  completion required. In particular all four stated two-block and
  three-block fibres are empty at the full cutoff x<=z.
- L9746: every `common_heads` row, including the five exact one-block
  originals, their first descent at sixteen, and the empty full fibres at
  lengths 2,3,4. The proof separately handles all originals above the heads.
- L9747 and L9748: local and cumulative least-residue identities and exact
  rational clock bounds on all seventeen original, witness and control cases,
  with the clock bound used only for 3x+1.

The four complete outer fibres at cutoff 2^44-1 contain 39,58,11,15
native words, generated by 31,49,8,12 minimal representatives under the
valuation-insertion coordinates. The checker reconstructs those counts and
every represented source. This is finite compression, not a uniform bound
on symbolic cells.

The native replay checks its shortcut table against direct native replay
on all 131,071 odd sources 3 through 2^18-1. Complete small fibres at
endpoints 17,91,283,395 and lengths 1 through 4 are compared with Python
enumeration. The original 4934522710657 is recovered at its third boundary
despite its internal first-edge descent. Recompilation with a 64-bit fast
threshold forces a GMP fallback on that positive case and must return the
same full hit list. The source/target interface is restricted to 64-bit
integers; intermediate values are not. All retained full-cutoff queries
lie within that interface. A row containing only the largest odd 64-bit
value also checks that unsigned loop wraparound terminates the row.

## Limits

These are author checks, not independent adversarial verification. Finite
examples support the implementation of the elementary proofs, not their
universal quantifiers. The full run proves the specified finite exclusions,
not L9738 or a uniform original-source majorant below 1 within sixteen blocks.
The infinite arguments are retained on their claim proof pages. No cached
PASS record is used as an input or accepted as fresh evidence.

## Optional finite query

`query.py` retains the exact integer-linear two-boundary formulation and
source-reserve cuts. It uses the repository's `z3-solver` dependency, unlike
the solver-free proof checker. Its documented `--self-test` runs three small
native controls. A larger query prints SAT, UNSAT, or UNKNOWN with its exact
input; UNKNOWN exits 2 and supplies no exclusion. It writes no files and
is not part of the proof entry point. L9745's named full-cutoff questions
are settled by the source-window replay, independently of this solver.

## Internal floors, power crossings and discrete support

The same entry point also rebuilds L9749-L9756. To run precisely those
obligations from the repository root, use:

```sh
uv run --no-sync python wiki/theory/models_computation/moving_height_blocks/evidence/main.py --construction-only
```

This selection omits the earlier finite inverse claims; it does not replace
the default full run. It uses Python integers and Fractions plus the same
C11/GMP native replayer, rebuilt from source. The added suite normally takes
under a minute on a modern workstation. Its products are written only under
ignored `output/construction/` and `output/source_windows/`.

The modules under `util/` have these mathematical roles:

- `floor_windows.py` checks the signed cumulative carry bounds and source
  windows on all odd originals below 2^12 through five unpaid boundaries.
  Its `panel()` supplies the seven retained originals, five D15 witnesses,
  eight further ordinary integers, target-map 27, and five native controls.
  No record or completeness property of the eight additional integers is used.
- `floor_bellman.py` compares the compressed operator with full per-original
  histories for all odd originals below 1024, sixteen boundaries, the three
  native maps and R=1,2,4,16. It also checks the deep-valley formulas for
  s=1..64 and 189 exact R=16 panel window inclusions.
- `floor_queries.py` verifies 2,012 small native cover obligations and all
  twelve exact inputs in `assets/floor_queries.json`. Each row records the
  endpoint, full source cutoff, J, R=16, candidate count, additional small
  source count and expected fibre. The covers and full native fibres are
  recomputed. Completion counters must match every generated row and entry;
  no cached success or prebuilt executable is read as evidence.
- `log_bounds.py` supplies rational logarithm enclosures and checks the model
  entropy threshold I>1/20. This is a model statement, not a native count.
- `power_crossing_guard.py` checks both exact finite height bridges, their
  adjacent-fraction certificates, and all rational constants used to join
  them to the Matveev tail. It checks the specialization's arithmetic, not
  the published theorem's proof. The all-parameter proof is the argument on
  L9753's page; no independent-review status is claimed for it.
- `crossing_scan.py` compares the first ordinary descent and first power
  crossing on all 131071 odd 3x+1 originals below 2^18. The signed-map scan
  retains its cycles. The 5x+1 scan below 2^10 explicitly censors trajectories
  at 2000 odd edges, recording 179 such cases; censoring proves no exit.
- `crossing_panel.py` checks all 26 original/map inputs with the same original
  and full cumulative carry. The 21 target sources have matching first
  boundary power crossing and first boundary descent. The 5x+1 control
  sources have contracting first-block powers without boundary descent.
- `carry_support.py` constructs sixteen nonnative small-carry transfers,
  checks every forbidden support gap, and compares the displayed original's
  actual first block. It also checks all native b<=4 cases below 2^11 on
  the three maps and reconstructs all 437 one-extra-bit originals at the
  eight stated heights. Every member descends by boundary five in that
  finite panel. No all-height D5 conclusion is inferred.
- `native_floor_support.py` reconstructs every binomial-family member at
  m=2,4,...,16 and all 256 displayed closed-form prefixes. It checks their
  native valuations, full carry, unchanged-source floor and remaining clock.
  Actual block-completion counts are kept separate from the prefix theorem.

`--quick` reduces the floor-window source range to below 2^10 and the
first-crossing scans for d=3 to below 2^10, and omits all twelve large
floor queries. It still runs the exact height certificates, support
constructions, full one-extra-bit panels, controls and native binomial
families. Thus quick success does not establish L9752. All obligations use
explicit exceptions and the repository Checker; they remain active with
Python `-O`. These are author checks, not independent verification.

## Inverse envelopes and native paired sources

The L9757-L9762 obligations can be run separately with:

```sh
uv run --no-sync python wiki/theory/models_computation/moving_height_blocks/evidence/main.py --envelopes-only
```

This selection uses only Python integers and Fractions and the repository
Checker. It does not compile or invoke a solver. It normally finishes
within a few seconds. The six phases rebuild their summaries under ignored
`output/envelopes/`; none reads a generated summary as evidence.
The default full run includes these phases. `--construction-only` keeps
its precise L9749-L9756 selection. All selection flags are mutually
exclusive, including `--native-selection-only` below.

- `inverse_envelope.py` enumerates the complete bounded-valuation bases at
  depths 1,2,3,4,6, with 1,6,14,120,5460 nonempty words. Each depth is
  tested on 547 endpoints: all odd 3<=y<1024 and 36 explicit large
  endpoints at bit scales 40,80,128,512. Grouped carry predecessor cells
  and ungrouped minima agree with complete source-cutoff inverse queries.
  The depth-six basis has 3838 cells. The two-edge formula is checked on
  all 8192 positive odd y<2^14. There are 209 native block transfers,
  of which 190 are strict. An independent forward enumeration compares
  138384 source-cutoff inverse queries: all odd x from 3 through 63,
  depths 1,2,5, odd endpoints x<=y<1024, and the three native maps.
- `source_folds.py` checks every odd 3<=x<8192 under 3x+1 and 3x-1.
  Each sign has 3071 strict folds and 1024 first-run plateaux. It replays
  270 large signed cases, the seven original calibrations, target 27,
  and native 5x+1 controls. Every strict fold is propagated through the
  actual first block tail. Its paired-word check reads only the two
  explicit words in `assets/paired_inverse_words.json`: these are exact
  input witnesses, not a cached search trace. All affine coefficients,
  native prefixes, greedy choices, parameter slopes and ten large lifts
  are recomputed. The paired transitions and the failure of zero-deficit
  pruning are checked against these native paths.
- `residue_expanders.py` exhausts the entire modular proof obligations:
  256 pairs modulo 32 for the eight-lift lemma and 16384 pairs modulo
  256 for the sixty-four-lift lemma, testing every index in each case.
  These are complete finite premises of L9760, not random samples.
  It additionally constructs 4080 actual blocks over k=1..8, every odd
  source residue, heights at the theorem threshold and 64,128,512, and
  all three mod-three residues when required. It checks the exact
  original-affine residual rejecting the representative splice.
- `power_crossing_twenty_one.py` recomputes all four rational bridge rows,
  logarithm enclosures and adjacent-fraction conditions, and every integer
  constant of the unbounded-height tail. It consumes the published
  logarithm theorem through L9753; it does not independently prove that
  source theorem or crossing existence.
- `merger_panels.py` reconstructs all binomial support members at
  m=2,4,8,12,16, following each through its actual first block. At every
  odd point it checks ordinary descent before the complete depth-eight
  incoming query, stopping at first acceptance. The counts and explicit
  survivor 2413528481791 support the scope stated in the
  [[research/moving_height_block_potential/inverse_envelope|uniform-selection sketch]].

`--quick` omits depth six from the envelope panel, shortens its small
endpoint range to below 128, and checks the two-edge formula below 2^10.
The independent forward/inverse comparison uses x<32,y<128; signed fold
sources are below 1024; expander construction samples use k<=4; and
the binomial panels use m=2,4,8. Both complete modular proof lemmas,
the seven originals, all paired-word obligations, native controls and all
exact crossing certificates still run. Quick success does not establish
the full finite panel counts described above. The all-parameter arguments
are on the claim pages, not inferred from those counts.

## Native selection, fixed reserve and integer interfaces

Run the L9763-L9768 obligations alone with:

```sh
uv run --no-sync python wiki/theory/models_computation/moving_height_blocks/evidence/main.py --native-selection-only
```

The default full run includes this selection as well. It uses Python
integers and Fractions, normally finishes in a few seconds, and writes
only disposable summaries under ignored `output/native_selection/`.
`util/native_selection.py` contains the exact words, original sources,
native progression constants and exclusion queries as literal inputs.
It does not import scratch scripts or read generated summaries.

- L9763: all eligible odd sources below 2^15 under both 3x+1 and
  3x-1; the eight exact prefix-price rows; 360 large half-fold and
  336 large third-fold parameter instances, with actual shared tails;
  the unpaid-boundary witnesses 283,359,479835 and the price failure 239.
- L9764: all 62 binary expanding words through five letters at four
  lifts, including 2^128; all 976 binary valuation words through depth
  nine satisfying the guard, at three lifts; the exact invariant
  bounds and recovery of the L9759 counterexample. The independent
  numeric inverse query enumerates every native valuation allowed by
  an exact source bound, including coefficients above one.
- L9765: 134 family instances, including lifts 2^128 and 2^512,
  with 43 unpaid first boundaries; complete original-depth exclusions
  at 20391 and 29787; the seven originals' class guards; native controls
  3x-1 at 5,17 and 5x+1 at 5,13,17,27.
- L9766: all 211 smaller odd source orbits for endpoint 805, totaling
  4122 odd edges; complete reserve-four inverse exclusions at the named
  boundaries of 603 and 2215. The separate continuation panel includes
  all 32 native binary starts below 4096 and accepts each by boundary
  three. This last finite panel proves no uniform horizon.
- L9767: 504 native repetition cases over periods through six letters;
  both possible next letters for all 510 suffixes through eight letters;
  a native odd-endpoint collision and the exact shortcut-ratio witness
  1990154519345679494715849383. Odd-map examples use the full congruence
  modulo 256; shortcut bit words alone constrain only modulo 128.
- L9768: exact reconstruction of every cumulative native prefix through
  at most twenty-one actual boundaries of the seven originals, target
  27 and the native controls. Count, carry, total valuation, endpoint
  and the entire valuation word are recovered, including the 3000-bit
  Mersenne source.

`--quick` reduces the signed source range to below 2^10, the binary
minimality word length to three letters, generic reference depth to
six, periodic-word length to three, and suffix length to four. It
keeps all exact witnesses, large unit-fold and reserve-family tests,
control checks, finite exclusions and carry reconstructions. Full-panel
counts require the default selection. Both modes raise on exhausted
search limits; a failed obligation exits nonzero under `python -O` too.
The infinite native families and all-length guard are proved on their
claim pages. No mode proves D16, uniform merger or integer escape.

## Source-dependent carry lifts

Run the L9770 obligations alone with:

```sh
uv run --no-sync python wiki/theory/models_computation/moving_height_blocks/evidence/main.py --adaptive-reserve-only
```

The default full run includes these obligations. This selection uses
Python integers and the repository Checker, takes under a second on
a modern workstation, and writes no output files. It has no compiler,
solver or external-source dependency. The `--quick` flag does not
reduce this selection. Failures remain active under `python -O`.

`util/adaptive_reserve.py` checks the native 41-edge carry orbit of
27, with total valuation 70; 396 specified native binary-prefix
family instances, over both companion factors, carries 1 and 27,
ternary valuations through 96, and lifts 0,1,2^30; and 96 further
factor-four families without a binary-prefix guard. It checks the
exact native incoming words, strict original price and transport to
the actual first boundary. The local-price panel includes every
binary word through five letters, with 2322 integral local branches.
Both panels test the separate symbolic proof; neither proves a
uniform selector from finite examples.

The asset `assets/adaptive_closed_base.json` is an exact finite set
of 459 positive odd integers. It was constructed by closing all odd
sources below 603 under their native forward orbits. The checker
reads the set itself and verifies source coverage, positive odd
domain, forward closure and exclusion of 1291. These finite
obligations prove that no smaller odd source reaches 1291 at any
depth; there is no search cutoff in that deduction. The actual
boundaries of 603 are also reconstructed. The seven original
calibrations retain their full cumulative affine carries and first
boundary descent indices. All six native control inputs are queried
against their own map with initial reserve 2*v_d(x)+4.

This is author evidence at tier 0. It establishes the closed-set
exclusion and checks the stated construction; it does not establish
D16 or all-integer later-boundary coverage.

## Integer inverse-query regression checks

Run the implementation safeguards alone with:

```sh
uv run --no-sync python wiki/theory/models_computation/moving_height_blocks/evidence/main.py --exact-inverse-only
```

This phase also runs by default. It uses Python integers, the
repository Checker and floating heap priorities which never decide
exclusion. It writes no files and normally takes under a second.
The `--quick` flag does not reduce it. All checks remain active
under `python -O`.

`util/exact_inverse.py` implements the exact-depth modular bounds
and first-crossing integer inequalities described in the
[[research/moving_height_block_potential/native_selection|native selection note]].
`util/exact_inverse_checks.py` retains the literal one-edge rounding
counterexamples, the H_2(5)=5 witness, and the actual-boundary
29206175 counterexample as exact inputs. It compares500 queries
with the independent all-one-bound implementation, replays every
returned hit and checks that an exhausted cap reports undecided.
The asset `assets/adaptive_continuation_witnesses.json` retains42
source/word cases and one accepting incoming source for each, found
by the exact query. The checker reconstructs their actual boundaries,
unchanged reserves 2*v3(x)+4 and positive incoming witnesses at
boundary at most3. It asserts no minimality or exclusions at earlier
boundaries. These retained witnesses replace replaying their search.
These are implementation checks, not a global merger theorem or
an independent mathematical verification tier.

## Ternary credit, native selectors and the explicit graft model

Run L9771-L9776's finite obligations alone with:

```sh
uv run --no-sync python wiki/theory/models_computation/moving_height_blocks/evidence/main.py --credit-only
```

The default full run includes these phases. This selection uses exact
Python integers and Fractions and the repository Checker. It writes no
files, normally takes seconds, and has no compiler, solver or external
source dependency. The `--quick` flag does not reduce it. Every check
uses an explicit exception, so obligations remain active under `python -O`.

The literal inputs and parameter domains are in `util/credit_checks.py`:

- L9771: 97,553 native transfers from odd originals below 10000,
  through at most 24 edges each, with the full original affine carry,
  exact tied ternary valuation and shifted-carry recurrence. The
  counterexample 13 to 5 forbids assuming extra cancellation at ties.
- L9772: every odd source 3<=x<2^16 in the three-edge cover,
  including 3641 credit-one sources and exactly 227 exceptional ones.
  Exact first endpoint and prefix payment histograms are rebuilt,
  alongside the seven originals and all five specified native controls.
  The panel 2*3^r-1 for r=1,...,128 is finite calibration only.
- L9773: the paid cell at all odd h=5,...,127 and at h=255,511,1023;
  the unpaid cell at all odd k=1,...,127 and at k=255,511; and eight
  Mersenne reset parameters. Each native valuation, actual clock and
  original Phi comparison is reconstructed. The proof pages, not these
  examples, establish the unbounded quantifiers.
- L9774: every possible strict Phi payer at 161, bounded by
  properness to odd p<=321, and the thirteen-element forward-closed
  sublevel; the sixteen-element ordinary-source closure excluding 71
  from every p<27; all actual boundaries in the exclusions; and
  64 native counterexamples to the local expanding-pair charge.
  Closure and complete source coverage, rather than a depth cutoff,
  establish the two all-depth conclusions.
- L9775: the five explicit height-15 original paths, complete inverse
  exclusions at their first boundaries at depths T_1+6, and the
  strict one-edge non-spine payers at their second boundaries. A cap
  at an exclusion query is a failed obligation, never evidence of none.
- L9776: exact rational constants bounding the three-phase frontier
  weights and infinite-survival probability in G0. The probability
  argument itself is on the proof page. G0 is not a native counting
  theorem and does not provide an integer-to-model comparison.

No mode proves the residual Phi selector, D16, R16, R32 or Collatz.
All these checks are author evidence, with no tier promotion.

## Finite extra-language first tests

```sh
uv run --no-sync python wiki/theory/models_computation/moving_height_blocks/evidence/main.py --language-tests-only
```

This phase, also in the default run, reconstructs the explicit experiment
described in the [[research/moving_height_block_potential/native_selection|native selection note]].
The alphabets, maximum lengths 14 and 8, lift multiplier 10^6,
and 30000-node query cap are literal inputs in `util/language_checks.py`.
Every forward word and returned incoming word is replayed, retaining
its exact affine original price. At each length the experiment extends
only the prefixes whose previous chosen lift did not pay. This is a
test selection rule, not a lemma about all lifts or all extensions.

The 9/8 length-14 panel has 2048 complete depth-bounded exclusions.
For the 2187/2048 alphabet the two length-7 queries and four
length-8 queries are capped and remain undecided. A successful run
checks that these states are recorded as undecided; it certifies no
exclusion for them. The phase uses the same integer-certified inverse
query as the regression suite; floating priorities only order work.
It writes no files and does not use generated summaries as inputs.
The `--quick` flag does not reduce this specified experiment.

## Native weighted populations and periodic credit

```sh
uv run --no-sync python wiki/theory/models_computation/moving_height_blocks/evidence/main.py --weighted-only
```

This selection, also included in the default run, checks L9777-L9781's
finite obligations in `util/weighted_checks.py`. It uses Python integers,
exact square-root enclosures and explicit exceptions through the shared
Checker; it remains active under `python -O`. It reads the exact sources
and root certificates in `assets/weighted_witnesses.json`, writes no
files, and has no compiler, solver or outside-source dependency.

The seven phases cover:

- Exact integer comparisons for lambda<29/30, the 32-block carry
  reserve, the unbounded tail budget and the conditional integer-count
  threshold. The proof pages establish their use at every height.
- Complete native initial populations at h=1,...,16, reduced to
  h=1,...,10 with `--quick`. Each parity word is inverted to its original;
  binomial counts, the first-block weighted bound, first-word uniqueness,
  the integer geometric-prefix count and second-block CRT/source guards
  are checked. All survivor moments through 32 boundaries are computed;
  no universal later contraction is asserted from this finite population.
- The complete height-five failure and the four-source height-75
  conditional failure, with exact roots at scales 2^40 and 2^48;
  the h=k=11 fibre counterexample; and 41 to 161 to 155, which
  prohibits resetting the original threshold at the second block.
- All seven original calibration sources, the D15 witness
  493122600554790303, and the height-75 source
  60226439219176732679271, replayed to their respective first descents
  7,8,12,3,3,4,14,16,5. Full original affine carries are checked.
  The five native control seeds are replayed for 32 unpaid boundaries.
- Two specified partial-prefix cell families, at heights 75 and 90,
  with 2,4,6,8,10,12 free source bits. Each four-source cell fails
  conditional contraction; the five larger cells pass. Those finite
  successes do not prove any uniform source-averaging threshold.
- Complete extreme first-word strips at h=71,90,100: source counts
  1,1,100 and two-block survivor counts 1,1,98. Every surviving weight
  satisfies the stated pointwise tail bound. Two placements of each
  odd count satisfying the empty-region guard are also replayed.
- Eight specified positive valuation words, repeated 1,...,8 times
  with three exact positive source lifts each, checking every actual
  valuation, the shifted carry identity and both credit cases. The
  Mersenne instances m=2,...,128 check the initial all-one formula.

The unbounded tail and credit dichotomy follow from their written proofs,
not these finite domains. NW32, CORE2, D16 and Collatz remain open.

The optional diagnostic is separate from all proof obligations:

```sh
uv run --no-sync python wiki/theory/models_computation/moving_height_blocks/evidence/main.py --weighted-sample-only
```

It uses a fixed pseudorandom seed 28872083 and 50000 parity words at
each of heights 60,75,90, with odd-bit probability 1/log2(3). Each word
is inverted and its native endpoints replayed; source weights correct
the sampling tilt. The printed W_2/W_0 and core estimates are floating
diagnostics. No confidence bound, unseen-tail estimate, full-population
bound or independent verification tier is supplied. A successful return
means the specified diagnostic ran, not that CORE2 passed a proof test.
