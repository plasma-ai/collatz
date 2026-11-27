---
name: research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/evidence
title: "Exact evidence for cyclic shifted-gcd arguments"
desc: "Exact closed counterexamples, complete residue-cover certificates, digit-potential duals, control cycles and the qualified class checks."
tags: []
sources: []
created: 2026-10-27T10:24:13Z
updated: 2026-10-28T03:26:10Z
---

# Exact evidence for cyclic shifted-gcd arguments

[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/_index|..]]

[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/evidence/main.py
```

The entry point uses Python integers and `fractions.Fraction`, plus the shared
`tools.Checker` and `evidence_parser`. It performs the full declared check by
default; there is no reduced mode. Expected runtime is a few minutes.
It writes no success cache and reads its retained inputs relative to its own
path. Every failed obligation raises or returns nonzero, also under `python -O`.

The checked clauses and domains are:

- The fixed primitive 15601-letter word with E=24727,H=2,tau=1:
  exact integer numerator recurrence, closing row, distinct phases, reduced
  denominator and minimum greater than one. Every point and every raw or
  normalized difference is above D/M. The exact residue/window covering
  reduction is proved in L2739's refutation; it covers all pairs by testing
  282874 raw and 328273 normalized exceptional pairs, with possible repeats.
  The retained exponent word is the required input, not a cached success.
- Complete four-core repairs on that word: all sums of two distinct cores
  among the least 40,80,160 distinct stripped cores, followed by the same
  complete difference cover. No nonzero candidate is at most D/M. Larger
  ranks, arities and arbitrary coefficients are not covered.
- Complete input-cylinder partitions for the pairs (u,8u-2) and (v,8v-4),
  with one retained class each and all other classes rejected by exact
  forbidden valuations. The checker reconstructs each recorded affine
  state from the original numerator, checks every prefix, pairwise leaf
  disjointness and total dyadic measure one. It checks the full affine
  return on each retained class, not only the rational fixed point.
- Seven complete one-leaf partitions reject (u,64u-a), a=16,...,22.
  A complete 27-leaf partition rejects (u,4096u-1440). No original vertex
  height or exponent cutoff is imposed. The reductions in L2748 supply
  the infinite-path conclusions; the checker is an author replay of the
  finite covers, not an independent review of those reductions.
- Ordinary paired CRT prefixes at lengths 1,2,5,10,100,500, with all exact
  rows positive and coprime to five. L2749's CRT proof supplies all lengths.
- Ten exact rational dual balances for additive digit features: widths
  one through four in u and n coordinates, and width-three features
  periodic in position modulo three in both coordinates. Every retained
  edge is checked in the exact ratio-5/7 domain with starting u<=8192.
  These are witness checks and use no floating solver or search dependency.
- The inverse-chain formula of L2745 on six (delta,q) pairs, five
  prescribed binary patterns and each length one through fifteen: 450
  complete ordinary positive chains. The proof, not these samples,
  supplies the all-width and unbounded-length result.
- Three exact signed-subset zeros, including balanced primitive H=2 and
  H=3 controls; the H=18 one-block prime-power counterexample, with
  exact factor product and elementary primality checks; the proper-modulus
  near-control 1^19,13; and the no-crossing tau=13 cycle, testing every
  potentially crossing level and its exact height decoration.
- Exact cyclic identities and controls: the unit cycle, the q=5 word (1,1,3),
  denominator-13 and denominator-47 near-controls, offset-five and offset-59
  clearings, and sign- and multiplier-changed cycles.
- A 400-term rational logarithm enclosure and certified continued-fraction
  extraction through the first denominator at least 10^99; all needed next
  partial quotients are at most 55. The 96-case one-block base and the exact
  integer-power base and monotonicity comparisons for its qualified tail run
  afresh. This does not re-prove L328's published transcendence input.
- Every two-block quadruple with K<=35, H>=2 and 3^K<2^E<4^K: 40,807 cases,
  including repeats. The denominator bound, elimination equations, equality
  cases, and tail comparisons are checked. The proof supplies the infinite
  reduction. A separate cyclic bound test covers 1623 words of length at most
  ten over {1,3,5} in that mean range.
- For one to four blocks, the (K,E) cases left open by L2732's block bound
  after L328's qualified tail: 0, 4, 19 and 72 cases, the last with K<=46.
  Rational upper bounds for S_m and exact integer-power comparisons select
  every pair and certify the tail K>=2048. Every m-block word with drops of
  gcd at least two at those pairs, 36+60734+4783023 words in all rotations ending in a drop, has exact
  d>=2^H-1 and d>=2^(H+1)-3. The six sharp equality words (3), (1,1,3), (4),
  (1,1,1,1,4), (5) and (6) have d=2^(H+1)-3 exactly. This supplies L2762 and
  the finite evidence for the open L2764. It does not cover five or more blocks.
- Window and two-defect identities on 1224 primitive binary-exponent words
  of length at most fourteen and H in {2,3,4,5}, modulo cyclic rotation, in the
  live mean range. Thirty-four have an adjacent-swap rotation witness. The
  coprime floor-coded test covers 9129 choices with K<=100 and H in {2,3,7}.
- The two fixed primitive 41-letter rational cycles: all ordinary numerator
  equations including the closing row, reduction, minimum, primitivity and
  exhaustive pair minima. `assets/witnesses.json` holds their exact exponent
  words and the separate difficult union-certificate sample. The two recipes
  fail separately and their union succeeds on all three retained words.
- The common-ratio growing family at N=1,2,3,5,10,30,100, checking every
  ordinary denominator-five row. The formula's proof supplies arbitrary N;
  no closing equality is asserted for these prefixes.
- The ordinary-successor prefix dictionary on 63,168 odd-u edges starting
  below or at 20,000; complete successor sets and terminal vertices are checked.
  Graph acyclicity is tested only for cycles wholly within u<=20000, with
  H=1,2,3,4. Changed-multiplier and relaxed-ratio cycles are required to survive.
- Every branch above its initial seed in each of 42 specified first-descent
  cases: 169,729,4782969 and (2^t-1)/3 for even t=4,...,80. No height limit is
  used. A reached node cap is a failure of this finite certificate, not a
  successful termination inference. Prefix-augmented graphs distinguish
  prefixes of u from prefixes of n=2u-1.
- Complete arbitrary-height fixed-period tests at K=3,5,10,17 using the
  whole-word core bound. At K=17 all 443469 permitted anchored words are
  covered; 527 need 719 odd-core trials. Domain counts and no closing paths
  are checked. These do not imply global acyclicity.
- Pair compression versus exhaustive pairs on the 156 retained short block
  inputs; 21 prescribed longer profiles; and six fixed 15601-letter inputs
  whose normalized recipe fails but whose raw recipe has an exact certificate.
  Their retained block vectors and phase indices are mathematical witnesses.
  All normalized pairs and each recorded raw pair are recomputed; the search
  which discovered those pairs is not needed for verification.

`util/` holds local implementations; the two failure words also appear explicitly
in the fixed-identity check, and the entry point independently reads their retained
asset words. The mathematical owner pages specify every theorem reduction and
qualification. Counts describe coverage, not evidence strength. This is author
computation, not independent review. The union inequality is refuted by its
fixed witness. The global bound, graph acyclicity, all-level crossing
exclusion and height bridge remain open.

`util/closure_checks.py` checks the new closed witnesses and covers.
`assets/union_failure_word.json` is the union counterexample;
`pair_return_partitions.json`, `pair_level_two_partitions.json` and
`pair_level_four_partition.json` hold the complete covers. The other
named JSON assets hold exact signed-zero, cancellation and digit-dual
witnesses. The replay reads each input afresh and writes no tracked file.
The observed full replay reports the two union exceptional-pair counts,
the ten digit balances, 450 inverse chains, all pair covers, all qualified
class domains and `ALL CHECKS PASS`. This records the author's replay
scope and is not a substitute for rerunning the entry point.

## Cell, window and mixed-return coverage

The shared entry point also replays L2753--L2760 and L2762, and the bounded first tests for the open L2761 and L2764. The default command above runs the entire check; expected runtime is about three minutes, using Python integers and rational fractions. No Lean or external service is needed. Every obligation uses the shared Checker and remains active under Python optimization.

- `assets/pair_levels_three_four.json` is a complete dyadic certificate constructed by exact subdivision of affine physical numerator rows. `util/pair_level_replay.py` reads its 24 states, 597 leaves and 30 transitions, verifies every leaf and target, and checks every recurrent-component rank. It also recomputes all 548 strict offsets at levels three and four, including their uniform high-path rejections.
- `assets/pair_level_five_subset.json` similarly holds 59 complete states, 2118 leaves and nine terminal leaves. `util/pair_subset_replay.py` verifies the physical rows, the two terminal rules and all twelve recurrent edges. Its 32 specified fifth-level roots are cycle-pair exclusions, not exclusions of unrelated paths allowed to merge. `util/return_witness_checks.py` recomputes the 51 shadow survivors and identifies the nineteen remaining offsets.
- `assets/aligned_window_word.json` is the 41-phase closed witness. `assets/union_failure_word.json` is reused for the 15601-phase witness. `util/aligned_window_checks.py` reconstructs both cycles, checks crossing-freeness and every aligned core, then checks the complete exceptional-pair cover for the double-defect failure. No large derived integer table is needed. `assets/crossing_free_test_words.json` contains the 360 exact first-test words; its replay checks their stated properties and the mechanical minimum comparison. This asset is a specified finite test set, not the basis of an unbounded inference.
- `assets/first_crossing_growth.json` contains the two exact exponent words for simultaneous growth at the first next crossing. Its literal numerator replay checks that no earlier strict crossing occurs. The witness refutes a local descent supplier, not the global bound.
- `assets/mixed_return_controls.json` contains the explicit 27- and 82-phase rational cycles, sample return words and twelve expanding-repeat witnesses. `util/return_family_checks.py` regenerates the return samples for every t from 11 through 100, checks twelve repeat lengths, and reconstructs the saved controls. `util/closed_return_replay.py` separately verifies the saved common-denominator numerator words, all valuations and closing rows, primitivity, minimum greater than one and G=6. These are two author programs, not independent verification records. The arbitrary-t and arbitrary-repeat arguments are the separate proof of L2759.
- `util/mixed_closure_checks.py` checks all 84371 ordered words of lengths one through six permitted by the positivity condition D>0, and requires nonintegral closure in every case. There is no arbitrary cutoff on an individual t within those lengths. Arbitrary length remains open.
- `util/cell_control_checks.py` replays the original unit, q5, q13, q47, offset-five, offset-59, changed-sign and changed-multiplier controls, the nonclosing 169-to-243 prefix, and 11949 sibling-lift tests. These finite tests accompany the exact general cell and sibling proofs.
- `util/shadow_return_checks.py` checks the zero-shadow construction's five forbidden negative paths at the remaining fifth-level offsets divisible by five. It tests the necessary one-drop/two-drop valuation for every j from one through 1024, with no tail-length or drop-size cutoff after the prose reduction; 293 j require its second valuation test. It checks 720 instances of the exact affine-constant identity independently by rational composition. The separate two-drop/two-drop first test covers l=2,...,8, j=1,...,min(2,l-1), both P drop sizes in {1,2}, drop separation one through five, zero through three trailing letters one, and every two-drop Q of the matching length and total drop. Its 52920 templates give 17 integral offsets and no crossing offset. These are template-construction limits, not positive-orbit exclusions or a complete pair cover.

The certificates are retained mathematical inputs, not cached success summaries. Their replays do not import their search generators and write no tracked files. The theorem arguments explain the complete-cover reduction, the finite graph ranks, the exceptional-pair reduction and the places where ordinary integrality is indispensable. The global bound, all-cell crossing exclusion, crossing-free lattice bound and unbounded mixed-return nondivisibility are open.

## Mixed-closing and shadow-boundary refinements

`util/closing_shadow_checks.py` is called by the same entry point. It verifies
L2765's exact 80-term rational logarithm certificate, the first passing
aggregate pair (460,6291), and the limitation for every m>=212581. It replays
the repeated-return primitive-period control and the prime-seven control that
retains denominator 47. These necessary conditions do not prove L2761.

`assets/nonzero_shadow_returns.json` retains the two rational entry prefixes,
the five-row loop, and its nonzero shadows. The replay recomputes every rational
row and ordinary positive lifts for N=1,2,5,10,100, with both paths nonzero modulo
five. The congruence argument, rather than those samples, supplies every finite
N. The existing 59-state certificate supplies the complete S(4,2586) cover and
supports L2766's eventual-coalescence interface; it is replayed before that
interface is applied.

`assets/partial_pair_covers.json` contains complete disjoint partitions at
S(5,11176), S(5,8048), S(5,10472), including the 100 unresolved 90-bit cylinders.
The replay checks total mass one, all forced forbidden rows, all equal-clock
transitions, every residual prefix, and every possible sibling reduction at
every synchronous prefix. Exactly two cylinders reach the certified base
S(5,12583) through S(7,805327). `assets/residual_pair_frontier.json` contains
exactly the remaining 37+36+25=98 cylinders, checked against the full partitions.
These are finite symbolic certificates, not claims about all fifth-level or
higher states. The same program checks the ordinary prefix refuting rowwise
canonical-level descent. The [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/shadow_boundary_rank|boundary-rank approach]] explains the exact remaining implication.

## Guarded returns and signed-shadow bounds

The same `main.py` calls `util/guarded_return_checks.py` for L2767--L2774
and the [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/guarded_returns|guarded whole-return sketch]]. This is exact author computation with Python integers and rational fractions, using the existing repository environment and the shared optimization-immune Checker. It imports no discovery producer and writes no tracked file. The finite replay takes seconds; the complete shared entry point, including its earlier word domains, takes about three minutes.

The retained inputs were constructed by exact affine dyadic subdivision,
composition of allowed words and, for the partial row graph, the signed-shadow
bound of L2769. Their role is to permit replay from the original physical
numerators, not to preserve a successful search log. Every compressed asset
is lossless JSON in gzip format, read with the Python standard library.

| Input in `assets/` | Mathematical coverage |
|---|---|
| `forced_return_covers.json` | Twenty-one complete funnel covers and the two complete expanding-component covers. Every ordinary row, exact valuation, input partition, exit and weighted integer gain is checked. |
| `relaxed_height_witness.json` | The exact rational 959-row twisted countermodel, its retained high prefix, and the compressed closing-divisor identity. |
| `first_crossing_expansion.json` | Both full words and an ordinary input for the 2281-row maximum-increasing first crossing. Every intermediate signature is replayed. |
| `single_crossing_cycle.json` | The complete nonordinary rational cycle with exactly one geometric crossing. |
| `first_boundary_entries.json.gz` | All 579 selected first low-level entrances, their original residual-cylinder indices, shared domains and paired words. The replay checks exact physical valuations and absence of earlier low entrance. This is not a complete cover of the 98 initial cylinders. |
| `guarded_crossing_returns.json` | Five ordinary first-crossing witnesses, four with new targets, including no earlier named guard and strict physical-maximum decrease on each full cylinder. |
| `small_boundary_graph.json` | Twenty-five complete input partitions for the finite boundary grammar, including the two transitions needed for the new strong crossing exclusions. |
| `boundary_transition_graph.json.gz` | The 240-state partial boundary construction. All input partitions are complete; their explicitly open leaves are retained as open. A finite induction proves bounded coalescence for exactly 155 of these states by the named consumers. |
| `additional_crossing_covers.json` | The complete four- and seventeen-leaf covers at S(6,92583) and S(6,89738), with strong exclusion exits. |
| `crossing_funnels.json` | Four complete reductions from the two remaining new crossings to two unresolved heads. |
| `signed_shadow_samples.json` | Explicit positive and negative signed odd-carry shadows for 249 selected signatures; every recorded first forbidden row is replayed. |
| `signed_shadow_graph.json.gz` | A 1500-state partial graph, 1059 complete conditional row lists, 441 consumers, all 1056 requested shadow records, and 270 unexpanded targets. The replay independently derives each finite exponent list and its common-input congruence and checks the consumer interfaces and exact frontier. |
| `contracting_circuit.json` | The 33 exact edges of one circuit, with their domains and affine maps. The replay connects them to the checked row graph and verifies strict return descent above the ordinary minimum 17. External excursions are not excluded. |
| `predecessor_covers.json` | Four complete covers of the necessary predecessor boundary states, each retaining a branch back to an original root. |
| `predecessor_witnesses.json` | The twelve modulo-27 predecessor classes and two strengthened ordinary first-crossing counterexamples, lying in A throughout and coprime to five. Their words and domains are matched to the earlier first-crossing witnesses. |
| `split_shadow_samples.json` | Seventy-three level-zero differences, their complete finite lists of odd split parameters, and all eighty required signed-shadow rejections. |

`util/forced_return_replay.py`, `return_obstruction_checks.py`,
`first_boundary_checks.py` and `signed_return_checks.py` carry the separate
physical replays. `guarded_return_checks.py` additionally validates the
bounded-consumer induction, the two strong crossing-exclusion interfaces,
the graph frontier and circuit connectivity. The paired partition replay
covers 275 complete or explicitly-open input partitions; an open leaf never
counts as an exclusion. The negative permitted fixed shadow -5 is required
to remain a nonrejection. The original sign, multiplier, denominator and
nonclosing-prefix controls run through the shared entry point as well.

The infinite conclusions come only from the separately written complete-cover
reductions, ordinary ranks, and signed-shadow lemma. The partial graph does
not prove global closure, a uniform return rank, universal shadow termination,
the shifted-gcd bound, or a whole cycle-exclusion theorem.


## Complete components and closing repairs

The same `main.py` runs `util/closing_repair_checks.py` and its helpers.
The retained inputs are mathematical certificates, not success logs.

- `assets/component_certificate.json` contains two complete local row lists
  with 834 and five states, including external exits, exact potentials and
  830 signed shadows. `util/complete_component_checks.py` reconstructs
  each shadow's first forbidden row and every possible local exponent pair,
  verifies the potentials and eliminates all 12320 and twelve ordinary
  vertices. It also composes the 118-row return and full 280-bit cylinder
  in `assets/root_loop.json`. L2775 supplies the periodic-orbit reduction;
  excursions outside the two graphs are not covered.
- `assets/template_bound.json` and `template_parity_hinge.json` hold eight
  and thirteen exact edge inequalities and nonnegative rational weights.
  The same checker reconstructs the edges and verifies coefficient
  cancellation and the negative right side. These refute only the twelve-
  and 44-coefficient templates specified in the complete-component page.
- `util/two_run_checks.py` checks all 9705 triples left by L2777's tail:
  a=11,12,13; k=1,14<=b<=255; or k>=2,b>=14,bk<=1023. Integer geometric
  composition and separate rational logarithm intervals exclude the least
  positive-closing h. Exact integer-power comparisons check the tail
  cutoffs and monotonicity. This does not re-prove L328 or Rhin's input.
- `assets/grouped_residue_counterexample.json` holds the length-eight
  attaining word and length-eleven counterexample for L2776. Its checker
  replays the latter's full ordinary domains and proves the former's
  lower bound by a complete 476849-prefix traversal over the entire
  positive-closing alphabet. It proves no minimum at length eleven and
  no general residue-growth theorem.
- `util/run_gap_control_checks.py` and `product_gap_control_checks.py`
  construct the exact 300- and 864-phase controls directly from their
  displayed words. They check every literal row and valuation, closure,
  distinct phases, reduced common denominator, minimum greater than one,
  common-factor failures and shifted gcd six. No stored numerator list
  or discovery computation is required. L2778 gives the separate argument
  defeating every fixed multiplier.
- `util/paired_block_checks.py` checks the two centers and physical lower
  bound, all 510 pair words through eight blocks, and the geometric-factor
  and physical-spacing identities at n=1,...,32. L2779's convex-weight
  proof gives arbitrary block count. The finite checks do not assert an
  exhaustive grammar for all returns.
- `util/closing_repair_checks.py` checks the rational endpoint counterexample
  R_11^100 R_16^115 and the exact cyclic product identity. The correct
  minimum bound is proved on the mixed-closing repair page.

All arithmetic is integral or rational, with no optimizer or discovery graph
dependency. Failures remain nonzero under Python -O. The checks are author
replays and confer no independent tier. The global bound, unrestricted mixed
closing and external-excursion problems remain open.
