---
name: research/g0_cycles/dyadic_hole_lifting
desc: "An exact scale induction for positive integer cycles, with literal boundary gluing, nonlocal lowbit circuits and a refuted global arithmetic selector."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-12-04T02:00:45Z
---

# research/g0_cycles/dyadic_hole_lifting

[[research/g0_cycles/_index|..]]

[[research/g0_cycles/dyadic_hole_lifting/absolute_contexts|absolute_contexts]]: Absolute arithmetic cylinders retain real placement, glue at sufficient depth, and expose the remaining strict exclusion beyond shallow ordered and balanced paths.

[[research/g0_cycles/dyadic_hole_lifting/actual_transport/_index|actual_transport/]]: Actual affine transport, constant-scale cluster projection and scoped mixed-residual exclusions, with the integral supplier open.

[[research/g0_cycles/dyadic_hole_lifting/affine_lattice|affine_lattice]]: An exact gcd criterion for zero-sum norm certificates of every height, and a literal residue-restricted map whose cycles would defeat them all.

[[research/g0_cycles/dyadic_hole_lifting/complete_returns|complete_returns]]: Complete literal returns, fixed-division exclusion, an unguarded integer fold, and a uniform rotation-and-carry expansion with its exact remaining language gap.

[[research/g0_cycles/dyadic_hole_lifting/context_complexity|context_complexity]]: Integer context-spacing consumers, their block and decorated-return complexity bounds, and the missing uniform supplier.

[[research/g0_cycles/dyadic_hole_lifting/evidence/_index|evidence/]]: Exact annulus and context probes, nonlocal circuit witnesses and exchange traps, a deep minimum shadow and a literal affine-lattice first test.

[[research/g0_cycles/dyadic_hole_lifting/failed_suppliers|failed_suppliers]]: Exact failure points for gap forcing, local crossing information, forest ranks and extensions of short-return arithmetic.

[[research/g0_cycles/dyadic_hole_lifting/lowbit_circuits|lowbit_circuits]]: Canonical lowbit circuits, their exact identities and finite certificates, and the refutation of global selection by sparse rational cycles.

[[research/g0_cycles/dyadic_hole_lifting/minimum_shadows|minimum_shadows]]: An exact deep minimum-window counterexample and a rational completion construction separate local ordinary shadows from global ordinary closure.

[[research/g0_cycles/dyadic_hole_lifting/reset_height/_index|reset_height/]]: The complete reset budget does not control rational height; ordinary run divisibility excludes one family, while switching retains a full integer quotient system.

[[research/g0_cycles/dyadic_hole_lifting/rotation_and_contexts|rotation_and_contexts]]: Coprime rotation hypotheses, a noncoprime counterexample, height parametrization, and a uniform distinct top-chain bound with explicit context counts.

[[research/g0_cycles/dyadic_hole_lifting/unit_selection/_index|unit_selection/]]: Literal norm selection, exact-zero classes, conditional five-label rounding, refuted phase suppliers and the open interblock estimate.

***

The target is [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]],
the absence of nontrivial positive shortcut-Collatz cycles. The
construction retains every ordinary integer and its incident edges;
it is a uniform induction problem, with no finite-height inference.
The elementary reductions below are author-recorded. The main
induction step remains open.

The sufficient repair tried here, the
[[research/g0_cycles/dyadic_hole_lifting/lowbit_circuits|global lowbit-circuit selector]],
is false. Its exact three-point certificates go beyond the held
full-pair tests on dense words, but explicit near-critical rational
cycles that are sparse near their minimum carry no pair or canonical
triangle certificate at all. Both counterexamples do have checked
four-point certificates in the same constant-and-lowbit kernel.
The obstruction therefore concerns the stated family, not arbitrary
bounded support. A sparsity heuristic suggests a wider obstruction
but proves none. With unrestricted zero-sum coefficients, the exact
gcd criterion below supplies a strict norm only after Q<d is known;
its h=1 specialization uses d>1 and does not prove that inequality
for an ordinary cycle. The
[[research/g0_cycles/dyadic_hole_lifting/affine_lattice|literal affine-lattice map]]
asks whether some rational cycle defeats every height; no qualifying
cycle has been found. Uniform selection beyond three-point circuits
remains open; the four-point first test gives no forcing theorem.
The [[theory/g0_cycles/L2292_short_circuit_descent_traps/_index|short-addition traps]]
block nonincreasing canonical addition even from the unique global
minimum triangle. The
[[theory/g0_cycles/L2293_bounded_kernel_compression_barrier/_index|parameterized compression obstruction]]
blocks any fixed multiplier bound inferred only from literal dyadic
placement and a small value ideal. Its examples are explicitly not
closed, so global dynamical selection remains outside that obstruction.
The [[theory/g0_cycles/L2294_closed_cycle_lookahead_trap/_index|closed-cycle lookahead construction]]
also refutes strict local decrease of a short-neighborhood minimum on
all primitive kernel vectors. The
[[theory/g0_cycles/L2296_canonical_reachable_padding/_index|padded vector is also
canonically reachable]] without visiting a certificate, so bare reachability
does not repair that local decrease assertion. The
[[research/g0_cycles/dyadic_hole_lifting/unit_selection/_index|formal unit-selection
continuation]] supplies a valid fixed-cut normal form and two-register
arithmetic. Its size selection of two distinct small norms is
[[theory/g0_cycles/L2300_distinct_small_norm_supplier/_index|refuted]] on
exact near-critical rational words; every surviving selection is an
arithmetic condition at least as strong as the integer target.
The bounded pair-plus-triangle enlargement has explicit certificates
on all four refuting words and remains open as a sufficient supplier.
Another sufficient repair selects two distinct norms less than two
apart; its signed unit difference is strict, and it passes the four
refuting words. No uniform norm-gap or class-packing theorem is supplied.
The [[research/g0_cycles/dyadic_hole_lifting/minimum_shadows|deep minimum shadow]]
separately refutes a specified local logarithmic-window exclusion;
it does not refute all-boundary gluing. The
[[research/g0_cycles/dyadic_hole_lifting/rotation_and_contexts|rotation and context qualifications]]
retain the noncoprime cases and the exact remaining complexity gap.

The [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/_index|mixed one-drop source analysis]] controls canonical prime carriers and genuine matched-top norm gaps at author standing. It leaves strictness for the complete bounded family and gaps on different highest labels open. Its exact bounded-wrap aliases motivate local cluster projection. These rational-source estimates decide parts of the stronger supplier question; they do not provide the uniform integer exclusion below.

The [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/normalized_gaps/_index|normalized-gap argument]] gives exact mixed block
responses, a complete closing polynomial and an actual-unit synchronization
lemma at author standing. It pays genuine endpoint cancellations with two
upper labels in each triangle and excludes mixed crossing types. Lower
barycenter transport, long-terminal quiet residuals and unmatched aligned
forms remain open; the rational supplier decision and L526 are unresolved.

## Exact finite maps and the complete boundary

For b=2^H, let A_H be the integers in [b,2b), put
lowbit(u)=2^v_2(u), N=3u+lowbit(u), and
d=floor(log_2 N)-H. Here d is 1 or 2. Define F_H(u)=N/2^d
when this quotient is integral, and otherwise leave it undefined.
Its holes are exactly

\[
 J_H=\{h\in[b,2b):h\equiv3\pmod4,\ 3h+1\ge4b\}.
\]

Indeed, for u=2^v x with x odd, v_2(N)=v+v_2(3x+1).
Only v=0 and v_2(3x+1)=1 can fail the required division, and
they fail precisely when d=2.

Write S(x)=oddpart(3x+1). Sending each odd x<2^(H+1) to
x times 2^(H+1-bitlength(x)) is a bijection onto A_H. It
conjugates S to F_H whenever S(x)<2^(H+1); otherwise F_H is
undefined. This follows from oddpart(N)=S(x) and from the unique
power-of-two multiple of an odd integer in A_H. Also the bit length
grows by at most one: S(x)<2^(bitlength(x)+1). Thus cycles of F_H are
exactly ordinary odd cycles with maximum below 2^(H+1).
The only desired cycle is the fixed point b.

At the next scale, the old vertices are 2A_H and the new vertices
are the odd integers in [2b,4b). On a defined old edge,
F_(H+1)(2u)=2F_H(u). At an old hole,

\[
 F_{H+1}(2h)=(3h+1)/2,
\]

which is a new odd vertex. These statements follow by doubling
N and keeping the same normalization exponent d.

Assume the only old cycle is {b}. A new cycle either stays entirely
among the new odd vertices, or visits doubled old holes. The first
case is a single-binade S-cycle and is excluded by
[[theory/g0_cycles/L368_locked_block_exclusion/_index|L368(i), at its author-recorded standing]].
In the second case compress the paths between successive old holes.
This gives the exact return graph R_H: follow S from h in J_H
to the first subsequent old hole, retaining only paths below 4b.
Other paths can reach 1, exit, or enter a cycle avoiding the holes;
the latter possibilities are accounted for by the old and all-odd
cases just stated. Conversely a cycle of R_H expands to a cycle
of F_(H+1). No period or coprimality restriction is imposed on
the original cycle by this decomposition.

## A uniform elimination that keeps the integer edges

[[theory/g0_cycles/L2280_short_dyadic_return_exclusion/_index|L2280]]
excludes every cycle of R_H using only exponent words
P=(1,2) and Q=(1,1,3), at every H. Both directions occur:
27 maps through 41 to 31 at H=4, whereas 55 maps through
83 and 125 to 47 at H=5. The proof uses integer spacing,
rank rotation of a hypothetical closed set, and a whole-conductor
adjacent-swap argument. It does not require a rank decreasing on
each individual edge.

Since the finite P/Q subgraph is acyclic, its paths may be
eliminated exactly. Retain as boundary vertices holes whose
defined return has another exponent word. From such a vertex,
take its return and then follow P/Q returns until the next
retained vertex or a terminal outcome. Every cycle of R_H
corresponds to a cycle of this induced graph. The retained
affine label is the full concatenation, with every original
integer and first-return inequality still required.

[[theory/g0_cycles/L2281_sparse_decorated_return_exclusion/_index|L2281]]
provides a further conditional exclusion after adding R=(1,3,1).
For a hypothetical rank-rotating P/(Q,R) cycle, at most one minority
Q/R label forces repeated past contexts and exponential ordinary
integer spacing. With L328's published-source qualification, this
reduces the period to fewer than 64 returns; the complete exact
conductor remainder is excluded. Rank rotation and sparse labels
are not established for the full induced graph, so this result
does not justify eliminating every P/Q/R path.

## The remaining proof obligation

Uniform acyclicity of the induced graph would finish the scale
induction and hence L526. With the single-block result, it is
still target-equivalent; it is not a weaker keystone. No
decreasing complexity for repeated elimination is established.

One additional return type is (1,3,1), with affine map
(27h+31)/32. The [[research/g0_cycles/dyadic_hole_lifting/complete_returns|complete
short-return analysis]] also has D=(1,2,2), with carry 23 rather
than Q's 19 or R's 31. At H=8 the ordered ordinary sources 347,379,467
have literal return targets 391,427,395, with two circular descents.
Thus the full defined return map is not one increasing circle map.
This path witness does not refute a stronger ordering assertion
restricted to a closed cycle. The complete paths and failures of
forest-size and layer-count ranks are retained in
[[research/g0_cycles/dyadic_hole_lifting/failed_suppliers|the supplier tests]].

The [[research/g0_cycles/dyadic_hole_lifting/context_complexity|integer context-spacing argument]]
survives these failures: repeated complete exponent contexts force
large ordinary integer separation. Its missing input is a low enough
complexity bound for the complete induced graph, with an effective
finite remainder. Neither arbitrary rank rotation nor a suitable
entropy bound has been proved, even before extending beyond P/Q/R.

[[theory/g0_cycles/L2282_guarded_rational_return_controls/_index|L2282]]
retains rational controls with every literal valuation and first-return
guard, rank rotation, and large real spacing. They defeat a binary
commutator comparison that forgets Q/R placement and a proposed
geometric supplier of sufficient minority sparsity. They do not
refute an integer-only supplier. All cyclic full-conductor congruences
are equivalent by exact affine transport, so listing more of them
does not create independent constraints.

[[theory/g0_cycles/L2283_convex_return_completion/_index|L2283]]
refutes convex carry completion even at ordinary integer hole
endpoints. The true three-step completion test fails to extend to
four steps. Restoring the common integer difference lattice restores
the original integrality condition rather than a weaker replacement.

The full induced integer-source exclusion remains unknown. The
[[research/g0_cycles/dyadic_hole_lifting/absolute_contexts|absolute-context analysis]]
retains the joint arithmetic and real placement of complete labels.
[[theory/g0_cycles/L2284_guarded_boundary_gluing/_index|L2284]]
proves that mixed past/future cylinders transport exactly, and that
inhabited guarded hole cylinders glue when 12*3^m>=2^(H+1)+1.
The proof includes every old forest path and the next hole's first
exponent. It assumes no bounded alphabet or rank rotation.

This criterion reconstructs full integrality; it does not exclude the
nontrivial zero-defect case. Absolute prefix tests reject the retained
short rational controls, including one that passes all pairwise context
spacing tests. Those controls therefore do not establish exhaustion of
absolute context methods. A 34-step literal integer return also shows
that a future-only obstruction need not arise before one return ends.

[[theory/g0_cycles/L2285_ordered_balanced_return_paths/_index|L2285]]
refutes a stronger proposed substitute: five incoming odd steps, all
incoming and outgoing binades and hole guards, both integer endpoint
orders and equality of total source and target sums still permit
31361 unequal joins. Its edges are actual integer returns, but they
are a family of paths rather than one closed orbit. It neither passes
all long contexts nor refutes a depth growing with period or height.

The precise missing input is a strict inequality or complexity bound
for one closed ordinary integer orbit using the complete return
alphabet. A period-dependent context-count test remains concrete:
compare realized overlapping contexts with the exponential spacing
threshold, and seek a bound from shared integer closure. The restricted
all-ones old-suffix size interface and its missing uniform entropy
supplier are stated in the absolute-context note. Extending beyond
that suffix family and controlling a finite remainder remain gaps.
An effective stronger logarithmic measure would help a restricted
context consumer but would not supply those missing conditions.

The same [[research/g0_cycles/dyadic_hole_lifting/complete_returns|complete-return
analysis]] constructs arbitrarily deep ordinary returns with either
endpoint direction. Nevertheless
[[theory/g0_cycles/L2911_fixed_division_return_exclusion/_index|L2911]]
excludes every cycle of words (1,k,1^r) with one common k and
arbitrary r, at its qualified author standing. Its small-conductor
argument uses complete cyclic closure. Changing k destroys the common
affine centering, and general old suffixes remain uncovered.

[[theory/g0_cycles/L2912_fixed_division_path_bound/_index|The
complete fixed-k path bound]] limits each such run to 5H physical
steps. Together with ordinary endpoint integrality and the increasing
old-suffix size bound, it excludes cycles with exactly two cyclic
changes in k and gives K<512d log_2(4d) for any remaining cycle of
these forms. The number of changes and the missing complete-return
types remain unrestricted.

[[theory/g0_cycles/L2913_guarded_integral_domino_bound/_index|An
integral expansion of (1,3,1,1)]] supplies a further guarded
consumer. Together with P and R, that word expands to a rank
rotation with forced two-letter decorations when
4h_min-3h_max>=19. Its full decorated context count gives a
period bound and a separately source-qualified exclusion. The
retained rational control defeats an automatic geometric supplier
of that guard, including the real t>=1 and size relaxations.
Ordinary closure must still control nonrotating orders and the
remaining complete-return types.

The literal construction also preserves the positive 3x-1 cycles
through 5 and 17 and the 5x+1 cycles through 13 and 17 when
N is replaced by q*u+c*lowbit(u) with its own normalization.
L2280 identifies the precise positive unit-forcing arithmetic
used in its restricted exclusion; the reduction alone does
not distinguish the controls.

The [[research/g0_cycles/dyadic_hole_lifting/evidence/_index|finite representation check]]
reconstructs every annulus vertex and hole-return graph through H=12,
including 55→83→125→47 and the four normalized control cycles.
It is evidence for the implementation and concrete witnesses, not
a uniform induction argument.
