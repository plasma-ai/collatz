---
name: research/models_computation/non_well_founded_loop_exclusion/reducible_couplings
desc: "Observable carry slack, the contracting-remainder obstruction, and the remaining critical coupled components."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T10:50:33Z
---

# research/models_computation/non_well_founded_loop_exclusion/reducible_couplings

***

The target remains exclusion of every nonterminal positive integer cycle.
The [[research/models_computation/non_well_founded_loop_exclusion/_index|canonical-loop sketch]]
reduces that target to a context-compatible strict certificate. One
sufficient construction uses nonnegative matrices and positive states:

    AF>=FA, BF>=TA, CF>=FB, AT>=TB, BT>=FC, CT>=TC;
    Aa>=Ta, Ba>=F^2a, Ca>=TFa;
    rF-r>=0, rT-rC>=0, (rF-r)+(rT-rC) != 0.

Here a>0, r>=0 is nonzero, and F,T have positive row sums. A solution
would provide strictness on every occurrence of one dynamic parity.
No such solution is known here.

## Slack and observability

For 0<q<1, s>0, t>=0 and s+t>=q, the matrices

    F=T=diag(1,q), A=B=C=((1,0),(s,t)), a=(1,1), r=(1,0)

satisfy all weak inequalities. Each carry has positive entry s(1-q)
in its lower left corner. The second state coordinate tends to zero,
but the output does not see it. Giving that coordinate positive output
weight makes the even row negative there. A useful construction must
change the binary action or its coupling as well as the output.

The natural repair is a rate-one accumulator with arbitrary nonnegative
coupling to a jointly contracting block. This repair is excluded by
[[theory/models_computation/non_well_founded_loop_exclusion/L5368_contracting_remainder_obstruction/_index|L5368 in every dimension and with a general nonnegative output row]].
Its proof uses the original ternary inequalities: they force exact
semantics on every coordinate observable from the accumulator. This is
stronger information than a signed binary deficit alone supplies.
The theorem also covers a remainder with rho(U0)<1 and
rho(U0+U1)<2, even if some individual products expand. An integrable
boundary limit replaces the uniform limit in that larger case.

Indeed, a putative accumulator has a constant boundary limit and can be
written H(n)=c-Q(n), where Q(n) is a signed linear output of the
contracting block. The necessary binary conditions are Q(n)>0,
Q(2n)<Q(n), and Q((3n+1)/2)>=Q(n) for odd n>=3. These conditions do not
by themselves provide a ternary completion. Their feasibility remains
unresolved here, but it no longer keeps this accumulator supplier open.

## Uncoupled binary components

[[theory/models_computation/non_well_founded_loop_exclusion/L5379_exact_carry_measure_rigidity/_index|L5379 turns exact carries into a jointly invariant positive-entropy circle measure]],
and [[theory/models_computation/non_well_founded_loop_exclusion/L5380_bounded_martingale_reset/_index|L5380 gives a finite reset for the resulting bounded normalized products]].
Together they exclude every irreducible binary aggregate in
[[theory/models_computation/non_well_founded_loop_exclusion/L5381_irreducible_binary_union_obstruction/_index|L5381]],
without a positive-product, nonzero-column, or support-partition hypothesis.
The finite-mixture and observable-component argument in
[[theory/models_computation/non_well_founded_loop_exclusion/L5382_completely_reducible_binary_obstruction/_index|L5382 extends this to every completely reducible binary aggregate]],
allowing arbitrary ternary coupling between its binary blocks.

These are author arguments, with focused review still needed for the
carry-to-measure, reset and finite-component interfaces. They do not
supply an independent exclusion warrant or a strict loop certificate.
Their construction consequence is to retain genuine binary coupling
as an open obligation, rather than revisit uncoupled supports.
The [[research/models_computation/non_well_founded_loop_exclusion/coupling_interfaces|component and growth calculations]]
record the exact initial-block identities and failures of stronger
rate-only claims.

## A common block structure

[[theory/models_computation/non_well_founded_loop_exclusion/L5369_joint_component_carry_structure/_index|L5369 decomposes every proposed system using S+V]],
where S=F+T and V=A+B+C. All letters share the resulting block
triangular form. Carries are exact inside each diagonal block, and S
there has no coupling between its own irreducible classes. Consequently
binary coupling and carry slack must be analyzed between joint blocks.

The component rates alone do not orient all slack. For example,

    F=T=((1,1/4),(0,1)), A=B=C=diag(2,1), a=(1,1), r=(0,1)

is a weak certificate with positive carry slack and two equal binary
rates. It has no strict dynamic row. A rate comparison based on left
and right eigenvectors applies only when those are eigenvectors of the
whole aggregate; isolated class eigenvectors need not have that property
in the presence of coupling.

## Remaining construction

The general critical or noncontracting coupled case remains open. A useful
candidate must preserve each boundary comparison while making some
nonnegative dynamic row nonzero. Internally vanishing binary rows are
a particularly sharp case: the full row can remain positive because
of coupling to a later block, so positivity arguments for the diagonal
block alone are unavailable.

A phase component driven by one scalar coordinate is excluded whenever
the phase output row is invariant under both binary letters:
[[theory/models_computation/non_well_founded_loop_exclusion/L5370_scalar_driven_output_obstruction/_index|L5370 projects it onto a scalar accumulator and treats every positive pair of driven rates]].
The invariant-row condition follows automatically when the first phase
letter is a single cyclic permutation and the second is any permutation.
For an arbitrary subcritical remainder,
[[theory/models_computation/non_well_founded_loop_exclusion/L5375_irreducible_stochastic_phase_obstruction/_index|L5375 excludes every stochastic phase whose binary aggregate is irreducible]].
The remainder cannot feed that phase when rho(U0)<1 and
rho(U0+U1)<2. Both individual phase letters may be reducible.
Different stationary rows, periodicity, and absence of a positive
product are allowed.

The proof uses an exact unit-offset identity. If sP=s, all ternary
offsets coprime to three have the same observed weight, because
multiplication by two visits all units modulo each power of three.
Their sum bounds the ternary phase rate by three. The binary Perron
martingale then satisfies a ternary average inequality, which makes
its boundary limit invariant under the irrational mantissa rotation.
This avoids requiring the observed output to converge. The smaller
[[theory/models_computation/non_well_founded_loop_exclusion/L5372_stochastic_phase_remainder_obstruction/_index|irreducible-even-letter case]]
also has a direct proof using fixed even suffixes.

A remaining construction can use a reducible aggregate phase, an
action without the required positive common fixed column, or a
critical or noncontracting mean remainder.
Exact ternary completion is a linear problem for fixed binary matrices
and output, but finite infeasibility tests cannot decide its continuous
parameters. A universal repair needs either an explicit completion or a
parameter-dependent argument on that coupling.

A distinct weak calibration uses a source with F11=1 and T11=0:

    F=diag(1,1,q), T=((0,2,0),(0,1,0),(0,0,q)),
    A=B=C=((0,2,0),(0,1,0),(0,s,t)), a=(1,1,1), r=(1,0,0),

where 0<q<1, s>0, t>=0, and s+t>=q. The output is 1 on powers
of two and 2 on all other integers. There is positive carry slack
in the clock row, observable coupling through the reset, and no strict
dynamic row. The leading source has a zero internal odd row, so the
rate-one source theorem does not cover it.

[[theory/models_computation/non_well_founded_loop_exclusion/L5371_detector_scalar_clock_obstruction/_index|L5371 excludes coupling this detector to a single contracting scalar clock]],
even with different even and odd clock rates and a general nonnegative
output. The arbitrary finite vector-clock extension is excluded by
[[theory/models_computation/non_well_founded_loop_exclusion/L5374_detector_vector_clock_obstruction/_index|L5374 whenever rho(U0)<1 and rho(U0+U1)<2]].
The ternary comparisons first force the middle accumulator to have
no clock coupling. The remaining odd output has the form C+W Z(p),
with W>=0, and exact inverse integer trajectories force W=0.

The input for that second step is
[[theory/models_computation/non_well_founded_loop_exclusion/L5373_contracting_inverse_periods/_index|L5373's contracting-period construction]].
Mean contraction need not make the binary period for 1/3 contract.
Instead, the periods for y/3^m visit all unit residues and become
uniform over every fixed block length. For sufficiently large m
their products contract. Explicit predecessors

    n_t=2^m*(2^e*y+1)/3^m-1, 2^e*y=-1 mod 3^m,

have m odd steps followed by e even steps to y. Their clock states
tend to zero along a suitable arithmetic progression of e. This
avoids an unsupported inference from signs on an orbit cone to an
entrywise sign. It also permits some periodic products to expand.

The negative logarithmic block condition in L5373 also gives contracting
inverse periods without a subcritical mean. If the clock aggregate is
irreducible with radius at least two, that condition excludes both
the accumulator and detector by
[[theory/models_computation/non_well_founded_loop_exclusion/L5376_negative_block_mean_clock_obstruction/_index|L5376]].
Their finite boundary limits become constant using convergence in
probability; positive accumulation would nevertheless have a divergent
mean. This contradiction does not require a finite expected clock sum.

A balanced critical clock needs a different argument.
[[theory/models_computation/non_well_founded_loop_exclusion/L5377_critical_stochastic_clock_obstruction/_index|L5377 excludes a scalar accumulator over a stochastic clock with irreducible aggregate]].
The coupled rate comparison forces both ternary rates to three.
The clock then has exact binary and ternary semantics, and bounded
rational regular coordinates have finite range. The entire output
has a finite weighted-automaton representation, so the author-level
L5355 uniform-drop obstruction applies. That last premise retains
its independent-review qualification.

The zero observed C row in the unit-offset rate lemma is a real
algebraic exception: exact phase carries alone allow a rate above
three when that observed weight vanishes. It cannot be repaired by
funding the missing boundary from a bounded clock.
[[theory/models_computation/non_well_founded_loop_exclusion/L5378_bounded_remainder_zero_phase_obstruction/_index|L5378 excludes every such completion]].
Normalization bounds the output on integers congruent to two modulo
three, while the phase supplies a uniform drop on arbitrarily long
odd segments starting at 3*2^k-1.

The remaining construction includes coupled critical components with
a nonzero observed C phase row and a phase more general than a scalar
accumulator. The
[[research/models_computation/non_well_founded_loop_exclusion/coupling_interfaces|positive two-state phase calculation]]
excludes one continuous candidate family by an exact mixed-sign odd
defect; a different phase algebra is still needed. It also includes remainders with no negative logarithmic
block average outside the stochastic-clock hypotheses, and actions
without a positive common fixed phase column. A finite solver failure
does not settle these continuous classes. None of the obstructions
above produces the strict context-compatible order required by the sketch.

The loop transfer still uses one positive integer, a finite numeral with
leading unit, and an exact return to the same string. The 3x-1 and 5x+1
control cycles still defeat every sound strict certificate by telescoping.
The class obstructions above do not prove cycle exclusion for any of
those maps or for 3x+1 itself.
