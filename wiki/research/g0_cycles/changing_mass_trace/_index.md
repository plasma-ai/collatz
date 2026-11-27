---
name: research/g0_cycles/changing_mass_trace
desc: "A conditional changing-mass trace descent, complete positive-mixture obstructions, and the remaining integer cycle supplier."
tags: []
sources: []
created: 2026-10-26T06:06:41Z
updated: 2026-10-26T09:02:55Z
---

# research/g0_cycles/changing_mass_trace

[[research/g0_cycles/_index|..]]

[[research/g0_cycles/changing_mass_trace/affine_repair|affine_repair]]: An explicit dyadic affine repair of the 918-letter obstruction succeeds rationally and retains the integer target-selection gap.

[[research/g0_cycles/changing_mass_trace/binary_targets|binary_targets]]: A whole-target binary reduction sketch, its rational counterexamples, and the remaining ordinary-integer core condition.

[[research/g0_cycles/changing_mass_trace/evidence/_index|evidence/]]: Exact trace cells, convex-cone certificates, rational counterwords, affine rows and complete bounded graphs.

***

## Target and warrant

The target is [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]]:
the only positive periodic points of the shortcut map T are 1 and 2. It
remains open. The results here are author-recorded, with exact finite checks;
none has independent examination or formal warrant.

The constructive result is [[theory/g0_cycles/L2900_changing_mass_trace_descent/_index|L2900]]: normalized multi-phase
traces can remain literal when their normalizing mass changes by powers of
two. A specific odd-common-divisor family admits actual integer descent
conditional on an integer source. The attempted extension to all positive
synchronous mixtures is obstructed by [[theory/g0_cycles/L2901_support_cover_obstruction/_index|L2901]], including
nonbinary rational cycles with unbounded minima. The alternative universal
rational binary-target supplier is recorded as the refuted claim
[[theory/g0_cycles/L2902_rational_binary_target_supplier/_index|L2902]], with its
explicit counterexample and complete bounded-graph certificate.

The hardest unrestricted link is equivalent to L526: every nontrivial
positive integer cycle admits a nontrivial positive integer cycle of strictly
smaller maximum. Such an operation contradicts a least-maximum countercycle;
L526 makes its source domain empty. Uniform period descent is a separate
sufficient route. A disjunction allowing different ranks on different sources
would not by itself justify either minimum argument. The tools tested on the
maximum-descent form
are source-based phase weights and clocks, denominator intersection,
and complete finite target graphs. They do not supply the operation.

## Whole argument and exact gaps

Suppose a nontrivial positive integer T-cycle exists. Extract its least odd
period K and accelerated exponents e_i>=1, with A=sum e_i. Put

    Delta=2^A-3^K,
    rho_i=sum_(0<=j<K) 3^(K-1-j) 2^(e_i+...+e_(i+j-1)).

Composing the affine steps and rotating gives

    Delta*x_i=rho_i,       2^e_i*x_(i+1)=3*x_i+1.

Every x_i is a positive odd integer. If one is 1, the entire cycle is trivial;
thus every x_i>=3. Multiplication gives

    3^K < 2^A = product_i(3+1/x_i) < 4^K,

so Delta>0 and A<2K. Conversely Delta|rho_0 gives all rotations integral;
their oddness gives the exact valuations, not merely prescribed branches.
This direct algebra is the encoding used here, consistent with
[[theory/g0_cycles/L2_cycle_equation_admissibility/_index|L2]] and
Lagarias's rational parametrization.

Choose a countercycle of least primitive odd period when applying a shortening
rule, or one of least largest odd state when applying a maximum rule. These
are separate valid well-founded choices; there is no need to assume that one
cycle simultaneously minimizes every proposed rank.

The routes to contradiction and their uncovered inputs are the following.

1. The one/two-block calibration gives m>=3 under its explicit [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]]/Rhin
   input. **[GAP 1: held source-qualified base]** The derivation using the published
   effective bound is held; this trace argument does not rederive Rhin's source proof.
   The period/maximum consumers and the trace fold do not need this base.
2. **[GAP 2: integer block supplier]** Construct an integral literal target
   with smaller primitive block count, preserving nontriviality. With item 1,
   this proves L526. The affine coefficient solver is held; target existence
   is not. The rational extension fails on
   (3,2,1,1,1,1,4,1,1), including all repeated presentations at its slope.
3. **[GAP 3: integer maximum supplier]** Construct a different nontrivial
   integer cycle with a smaller largest odd value. This alone proves L526.
   The rational extension fails on the denominator-2617 binary word
   (1,2,1,2,2,1,2,2,2), by the already-held complete bounded graph.
   The binary-target tests reject another attempted general supplier.
4. **[GAP 4: literal reconstruction through all cells]** Supply a decrease on
   every remaining primitive source. The half-coordinate branch still owes
   variable-height selection, large constant-height excursions, and coverage
   beyond small discrepancies. Odd common-divisor and coprime totals require
   their own treatment. The multiple-phase fold closes the construction
   on an explicit odd common-divisor family, not the union of these cells.
5. **[GAP 5: additive norm supplier]** In
   B=Z[1/2][z]/(z^K-2^A), find a regular element of
   I=(z-3,P) with odd norm strictly below Delta, where
   P=sum_j 2^E_j z^(K-1-j). [[theory/g0_cycles/L1122_additive_cycle_ideal_minimum/_index|L1122]] gives
   oddpart(|N(y)|)=G[I:yB], G=gcd(Delta,rho). On an integer source G=Delta,
   so the required strictness would contradict closure. The supplier at
   G=Delta is missing; constructions conditional on G<Delta do not supply it.
6. **[GAP 6: positive quartet supplier]** Under simultaneous failure of the
   smooth weighted-pair and literal-unit-offset certificates, force a positive
   four-sum z with |z||z|_2|z|_3<1. For an integer source every such nonzero
   Z[1/6] expression has norm at least one. The certificate consumer is held;
   the uniform match is missing. [[theory/g0_cycles/L1136_unit_offset_pair_supplier/_index|L1136]]'s word Z passes the joint failure
   premise and has a quartet, but [[theory/g0_cycles/L1137_quartet_forcing_barrier/_index|L1137]]-[[theory/g0_cycles/L1139_global_pair_capacity_obstruction/_index|L1139]] prevent the tested monotone
   exchange and support-majority arguments from making that uniform.
7. **[GAP 7: fixed-modulus strictness]** [[theory/g0_cycles/L1118_fixed_modulus_auxiliary_completeness/_index|L1118]] constructs complete strict
   auxiliaries once the reduced denominator q>1, with its stated source
   qualification for the uniform tail. It does not prove q>1. Its lower bound
   at q=1 is exactly the failed strict inequality. Together with [[theory/g0_cycles/L1117_phase_pair_separation/_index|L1117]]'s
   separated-word case, the uniform nonseparated supplier is target-equivalent.
8. **[GAP 8: admissible return or spacing supplier]** Smaller coordinates for
   the ternary return are held, but the bounded-clock rational charts of [[theory/g0_cycles/L1133_ternary_return_rational_chart_rigidity/_index|L1133]]
   recover the original cycle and maximum. The all-anchor real spacing and
   finite-power repairs have exact rational counterwords. A different cycle,
   with full integral closure and a proved decrease, is still unconstructed.
9. **[GAP 9: faithful operator or basin kernel]** Polynomial fixed-vector
   rigidity is equivalent to L526. The Hardy/Fredholm supplier and finite-depth
   quotients fail by [[theory/g0_cycles/L1130_hardy_cycle_transfer_obstruction/_index|L1130]]-[[theory/g0_cycles/L1131_finite_depth_cycle_quotient_obstruction/_index|L1131]]. The surviving one-dimensional observation
   quotient is not known faithful on the cycle span; that faithfulness is
   itself target-equivalent. Applying [[theory/g0_cycles/L975_periodic_basin_restriction_rigidity/_index|L975]] to the trivial basin would also
   prove convergence of every positive orbit, so ultimate periodicity of that
   restriction is not a smaller cycle-only input.
10. **[GAP 10: global digit separator]** Finite, simultaneously zero base-six
    boundary carries are exactly the integer-cycle condition at a sufficiently
    large height. [[theory/g0_cycles/L1120_base_six_boundary_law_obstruction/_index|L1120]]-[[theory/g0_cycles/L1121_base_six_two_column_law_obstruction/_index|L1121]] show that the specified one-digit and
    adjacent-column laws cannot detect it. A globally conditioned quantity outside those
    classes, with a proved nonzero sign on every nontrivial word, is missing.

Any one of the complete unrestricted contradiction routes would prove L526.
Combining several partial suppliers without covering their joint complement
does not. Every retained gap above has either an exact failed implementation
or an explicitly identified missing construction; none is silently assumed.

## What the trace result changes

L2900 supplies an explicit portion of GAP 4's odd-common-divisor branch.
For K=d*t,A=d*a, the normalized mass Q_i has to have constant odd part c,
and gcd(c,2^a-3^t)=1 must hold. The mass-nine family fulfills both conditions
and lowers rank below the original primitive source. No repetition or
enlargement is used to manufacture a rank decrease.

If Q_i changes odd part, its ratio cannot be absorbed by a dyadic clock.
Allowing arbitrary positive weights is fully characterized by the return
cone in L2901, not by a bounded coefficient search. That extension fails
on the support-cover family even with arbitrarily large real size guards.
The [[research/g0_cycles/changing_mass_trace/affine_repair|affine repair]] succeeds on its concrete
rational fixture but uses divisibility of the source denominator by the
target denominator. At source denominator 1 it again needs an integral
target already selected. Coprime totals admit no proper matching-slope
trace at all.

## Restricted selector scope

Let C(K,A) consist only of primitive positive integer words with both totals
even and nonconstant absolute half discrepancy. Let I(K,A) mean that a cell
contains a positive integral word. The half-size assertion H asks that each
source in C(K,A) has I(K/2,A/2). The formal shorter-size assertion F asks
for some I(jK/g,jA/g), where g=gcd(K,A) and 1<=j<g.
The implications L526 implies H implies F follow, but neither converse nor
strict weakness is established. F excludes a member of C only among
slope-minimal primitive countercycles. Constant heights, odd totals and
other uncovered cells remain. An enlarged source can return the original
cycle, so any enlargement bridge must force rank below the original cycle.
These restricted assertions must not be labeled equivalent or strictly
weaker merely because the unrestricted descent assertion is equivalent.

## Binary alternative and post-mortem

The [[research/g0_cycles/changing_mass_trace/binary_targets|binary-target sketch]] separates reduction
to exponents 1 and 2 from exclusion of integer cycles in that alphabet.
Both integer-specific steps remain open. Fixed-cell gcd compression fails
even on rational sources whose minima exceed 3. Allowing all target slopes
and periods still fails at denominator 59. The ordinary ternary-free cores
in the induced binary return are positive integers at least 5, but all local
identities, valuations and the same size bound hold on an exact nonintegral
306-letter model. Real size bounds do not replace ordinary membership.

A further coefficient search would not address these failures. A credible
replacement must either produce a full-conductor integer residual from the
actual source or specify an operation outside positive synchronous mixing
whose ordinary integrality and strict original-rank decrease can both be
proved. The trace formula remains available for any source subclass that
can be shown to satisfy its explicit hypotheses. No uniform selector is
constructed here.

## Evidence and controls

The [[research/g0_cycles/small_seed_return_composition/_index|small-seed composition argument]]
isolates another failure in GAP 4: arbitrarily many literal ordinary returns
can expand without an intermediate minimum decrease, and a second return
can reset their valuation clock arbitrarily high. Its primitive rational
closures have bounded nonconstant half height, integral differences and
unbounded minimum. Full ordinary conductor divisibility remains essential.
This does not remove the endpoint guard of the local small-reversal theorem.

[[theory/g0_cycles/L2905_ordinary_edge_projection_obstruction/_index|Exact ordinary edge balances]]
also rule out uniform strict pointwise drift for the specified quadratic and
residue-tagged valuation potentials. Their actual state boundary is nonzero;
they do not refute an argument retaining the complete integer matching.

Run `uv run --no-sync python -O wiki/research/g0_cycles/changing_mass_trace/evidence/main.py`. The [[research/g0_cycles/changing_mass_trace/evidence/_index|evidence package]]
retains exact inputs and checks their stated finite domains. It replays
3x-1, negative 3x+1, multiplier-five and trivial controls. The target
exclusion still depends on the orbit of one ordinary positive integer,
not on formal words, rational periodicity, densities or 2-adic membership.
The infinite conclusions rely on the written proofs, not on a finite census.
