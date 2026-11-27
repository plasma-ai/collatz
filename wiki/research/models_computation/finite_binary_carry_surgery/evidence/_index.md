---
name: research/models_computation/finite_binary_carry_surgery/evidence
desc: "Exact carry and seam checks, source-row coefficient transport, full-congruence winding lifts and complete native controls, with every finite scope declared."
tags: []
sources: []
created: 2026-10-26T12:16:17Z
updated: 2026-10-27T18:11:46Z
---

# research/models_computation/finite_binary_carry_surgery/evidence

[[research/models_computation/finite_binary_carry_surgery/_index|..]]

[[research/models_computation/finite_binary_carry_surgery/evidence/main.py|main.py]]: ...

***

From the repository root:

    uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/evidence/main.py

The default run includes the complete finite check described in
[[research/models_computation/finite_binary_carry_surgery/finite_tests|the coverage argument]].
It uses Python integers and fractions with embedded exact fixtures,
reconstructs every tested cycle, and rebuilds all finite searches.
The word enumeration has lengths at most 12 and offsets 1,3,...,59;
the larger functional graphs have bounds 8192 and 16384 with the exact
parameter ranges stated on that page. Runtime is normally a few minutes.

Named checks verify tile and reconstruction identities, the compensated
selector criterion, terminal signatures, both collision witnesses,
the digit-only descent, the failed parity-history walk, the complete
bounded classifications, all proper control arcs, the insertion formulas
and control bounds, and the rational-patch realizations.
Failure checks remain active under Python optimization.

The distributed-surgery checks in util/surgery.py rebuild the witnesses
and finite exclusions on
[[research/models_computation/finite_binary_carry_surgery/terminal_placements|terminal placements]],
[[research/models_computation/finite_binary_carry_surgery/coupled_exchanges|coupled exchanges]],
and [[research/models_computation/finite_binary_carry_surgery/selection_limits|selector failures]].
The inputs are parity words, offsets and exact expected labels or counts,
embedded in the checker. Literal parities and every phase of each cycle
are checked by rational arithmetic; integer witnesses also reconstruct
their complete finite carry diagrams.

Declared finite negative tests include all original-seam pure H/J
placements with one or two blocks for the two 16-letter witnesses;
all disjoint pairs or sets at every cyclic cut for the named exchange
failures; both layers on the four native controls; all feasible
two-exchange exponent pairs through displayed period 100; and 1502
concatenations of two or three full rotated copies of four source words.
Repeated output presentations are included. The native placement
controls cover every vector with R=1,2,3. No larger exploratory census
or cached search output is a retained premise.

The integer-seam helpers reconstruct all endpoints over arbitrary path
lengths by the proofs on L5208, then compute the entire finite graphs.
At offset 13 the pair graph has 24633 vertices and 35285 edges with
no positive-winding component; the all-balanced graph has 97406 edges
and constructs the displayed lower cycle without a supplied target.
The offset-5 obstruction and all four native graphs are rebuilt as well.
Every successful output is checked as a literal integer cycle, including
its complete finite carry rows. A negative-offset positivity check prevents
matching edges from leaving the positive integer domain.

The longer-block pair witnesses and strict-seam failure at offset 283
are reconstructed from finite functional graphs with caps 2786,2128 and
35078 respectively. These are particular exact witnesses, not estimates
of the frequency or existence of unit countercycles. Repeated presentations
and all balanced lengths are included in their graph decisions.

The endpoint formula is compared with direct enumeration on all 8194
word/phase inputs through length nine. The bounded integer endpoint
routine is compared for starts 1,...,79 on (m,s)=(3,1),(3,5),(3,-1),(5,1),
using native weights (2,1),(2,1),(1,1),(5,2). Each preperiod and period
is below cap 80; with maximum absolute letter weight at most ell, every
shortest zero-height representative lies below (ell+2)*80^2. Thus the
comparison horizon is justified rather than a constructor cutoff.
The last-visit normal form is checked on all 2401 positive-excess word
pairs through length six. The unit coboundary is reconstructed below
10000, including the explicit nonmonotone values and dead local seam.
Native rank identities and the literal plus-three contraction controls
are checked separately.

The full-height progression and primitive offset conductor are computed
for every row in
[[research/models_computation/finite_binary_carry_surgery/lattice_height_regions|the lattice calibration]],
with the numerical rows checked against the displayed values. Every
progression input is decoded by literal iteration. The transfer-modulus
check covers 163200 pairs with exponents 0,...,16, bases 3 and 5,
nonzero denominators and nonzero determinant. The coprime factor transfer,
repeated-word witness and shared-parity arc bounds are also rebuilt.
The general integer supplier is not part of this finite verification.

This is author evidence. It establishes only the explicitly finite
classifications and witnesses; it neither forces a universal seam nor
supplies a nonterminal positive integer 3x+1 cycle. The general identities
and conditional implications are proved on L5200--L5206, L5208--L5211
and L5213--L5217. L5218 is the exact finite offset-basin witness.
The unit suppliers L5207 and L5212 remain open. Successful offset
replacements and rational power cancellation do not verify either one.

The helpers `util/block_extraction.py`, `util/source_means.py` and
`util/offset_controls.py` check the following additional scopes. Their
inputs are embedded exact words, offsets and integer labels; their
failure guards remain active under optimization.

- The [[research/models_computation/finite_binary_carry_surgery/block_extraction|block tests]]
  check all 2457 base-word/rotation pairs through length eight (2434
  strict), 1079 deterministic multiblock samples, and all 574 prescribed
  opposite-swap pairs from heavy base necklaces through length nine.
  Exactly 545 pairs satisfy the transfer and height conditions. The
  nonunit-Lambda failure, nonproportional terminal bridge, literal control
  boundaries and rational-tail failures are reconstructed separately.
- The [[research/models_computation/finite_binary_carry_surgery/source_row_reassembly|row tests]]
  exhaust every factor at the proved H bound on the displayed fixtures,
  all denominator-31 convex and signed classes, and complete positive-convex
  saturation for sources of maximum at most 100000. The larger
  manufactured defect source is included in factor extraction but omitted
  from convex saturation. Complete literal graphs and all source pairs
  give the exact adaptive signed thresholds 91 and 81 at offsets 119
  and 283, with every row certificate replayed. Native controls and the
  complete stationary-mean counterexample are also checked.
- The [[research/models_computation/finite_binary_carry_surgery/offset_calibration|offset tests]]
  exhaust all states below each displayed control maximum and all cyclic
  equal-type rotation partitions for offsets 71,149,991. They check the
  full-modulus numerator gcds and exact bounded basin minima. For offset
  2617 the entire smaller-cycle list and inverse basin are reconstructed;
  no accelerated discovery search or saved search output is a premise.

The helper `util/source_transport_checks.py` adds the following scopes,
using the sibling modules `selection_probe.py`, `local_gap_checks.py`,
`size_gate_controls.py`, `corrected_gap_graphs.py`, `correction_costs.py`,
`coefficient_transport.py` and `row_rebasing.py`:

- The [[research/models_computation/finite_binary_carry_surgery/size_gate_tests|size tests]]
  reconstruct all integer states through the native 71 and 2617 maxima,
  verify all unit starts 1 through 56 reach 1, exhaust 2573 primitive
  positive-excess positive-denominator necklaces through length 16,
  and check 1261 near-critical mechanical words through length 2000.
  The explicit high-minimum width-below-four witness is constructed
  from its word and replayed; no broader exploratory search is a premise.
- The [[research/models_computation/finite_binary_carry_surgery/source_gap_transport|gap tests]]
  check matched-block deviations, actual-parity mean failures, all
  declared gap classes at correction bounds 0,1,2,4,8,16,32, and every
  sparse representation through absolute correction 64 for the named
  complete output-cost comparisons. Positivity supplies the exact
  finite exponent bound. The 43038 general branch-update tests include
  21919 switches. Local negative-template replacements and their failed
  closure are reconstructed at their unchanged unit offset.
- The [[research/models_computation/finite_binary_carry_surgery/source_coefficient_dynamics|coefficient tests]]
  check 7514 literal multirow updates, every basis vector and exact
  exceptional-kernel dimension for all 1004 mixed binary patterns of
  lengths 2 through 9, the saturated offset-119 kernel, and all four
  specified native integer controls. Every one of the 3323 admitted
  sparse output-phase/residue states has its full congruence and actual
  label checked. Their finite functional graphs test all windings within
  the declared bound, not all output cycles or all possible row rewrites.
- The bounded multirow offset-13 repair and capped coefficient-return
  nonclosure path are replayed. Canonical row-rebased lifts at offsets
  13 and 119 use respectively 3 and 3685 output traversals, or 24 and
  114235 literal steps. Each step solves the entire integer row equation,
  checks scalar compensation and every height cap, and the complete
  label, class and scalar must return. This is conditional construction
  evidence, not a universal existence argument.

L5219--L5221 give the corresponding general author proofs. L5222 records
the precise offset-uniform size-gate refutation. Neither changes the open
standing of the unit supplier. All checks use active failure guards and
read no disposable output or cached result.
