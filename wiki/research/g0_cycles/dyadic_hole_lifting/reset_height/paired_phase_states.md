---
name: research/g0_cycles/dyadic_hole_lifting/reset_height/paired_phase_states
desc: "An ordinary paired-source descent with changing affine phase, its complete fixed-phase limit, and the remaining source-coverage gap."
tags: []
sources: []
created: 2026-10-27T13:03:44Z
updated: 2026-10-27T16:55:22Z
---

# research/g0_cycles/dyadic_hole_lifting/reset_height/paired_phase_states

***

L526 remains open. The
[[theory/g0_cycles/L2930_paired_phase_state_descent/_index|phase-state theorem]]
constructs ordinary targets for an explicit language of paired binary words.
It strengthens the
[[research/g0_cycles/dyadic_hole_lifting/reset_height/paired_integer_selection|integer rotation construction]]
at its target-existence link on that language. The full ordinary-source
coverage implication remains unproved. All new results have author standing.

## A choice on the two nonzero run lengths

Write R_s=(1^s,2,2), s=0,1,2. At every ordinary source boundary,
x=1 modulo 18, so w=(x-1)/18 is an integer. A nontrivial positive source
has w>=2, since both x=1 and x=19 reach the fixed cycle. Its rows are

    2^(s+4) w' = 3^(s+2)w + (3^s-2^s).          (1)

The common map H(x)=(29x-65)/18 intertwines R_1 with (1,1,3) and R_2
with (3,1,1,1). Thus every mixture of these two source words has a literal
same-count target losing one block per macro. Its boundary coefficients
have only factors two and three in their denominators, which full ordinary
closure cancels. No seven-normalizer condition is needed.

This cannot be extended to all three source letters while retaining one
fixed affine phase and each macro's own counts. The complete comparison
in L2930 leaves only identity and the two rotations moving the final one
or two twos to the front. None loses a block. This rules out exactly that
fixed-phase family, not every affine state construction.

## Letting the phases change

Use states (h,j,b) with boundary value

    Z=29*2^h*3^j*w+b.

At a source R_s edge, an output word may change the local odd count by
j'-j and the local exponent total by h-h'. The exact numerator equation
in L2930 makes the edge an affine identity. Both count changes telescope
on a closed state path. The declared ranges are -1<=h<=4, -1<=j<=1 and
-64<=b<=64; the condition 2*29*2^h*3^j+b>0 retains ordinary positivity.
The component of (0,0,-2) has 182 states and 681 edges, all reconstructed
by the evidence from the declared finite ranges.

Every accepted one-turn source has a target with the same K,A. Since
A-K is twice the source macro count, any output exponent at least three
makes the target block count strictly smaller. Primitive reduction either
preserves that loss or lowers A-K already. This is the
[[theory/g0_cycles/L2928_least_excess_paired_admission/_index|common excess/block rank]],
not an exchange of unrelated least-period and least-block hypotheses.

A six-state part gives the source generators 1,2,102111,202111, where the
digits are s labels. Their block losses are respectively 1,1,6,5. Arbitrary
cyclic concatenations of these generators are covered. The zero labels
are genuine bare (2,2) source blocks; local target phases change across
them, and the final phases match. The full graph also permits local odd-count
changes while preserving the full period presentation.

## A successful mixed source and an exact limit

For the source runs

    (1,0,2,1,1,1,2,1,2,2,1,2,2,1,2,2,1),

the primitive rational word has K=58,A=92, full cancellation seven, and
minimum between 185 and 186. Its denominator is
34518779985039466382127601. The original normalizer fold introduces a
factor seven in the reduced denominator. The phase construction instead
has that same original denominator and seventeen blocks instead of
thirty-four. Its minimum is
3816888905125001245968611663/34518779985039466382127601.
These exact literal rows test the construction beyond the cancelled
normalizer case. The source is rational, not an ordinary countercycle.

The
[[theory/g0_cycles/L2929_rational_binary_rotation_supplier/_index|rational counterexample to the binary supplier]]
has no accepted closed path in this graph. A complete cyclic relation
calculation checks every starting state and every permitted edge. Allowing
the stated odd-count changes does not repair that failure, although its
larger one-block dictionary has the separately retained successful target.
Thus the two constructions have distinct coverage limits. Neither the
binary counterexample nor the graph rejection refutes a unit-source theorem.

## A minimum consumer allowing arbitrary powers

[[theory/g0_cycles/L2931_powered_phase_minimum_descent/_index|L2931]]
uses the least odd value as a separate rank. Every closed graph path coding
any positive power of an ordinary nontrivial source reconstructs an ordinary
nontrivial target of smaller minimum. The target period may increase and no
output-exponent marker is required. This conclusion uses the same finite
graph but a different strictness argument.

Put W=min w, so the source minimum is 18W+1. Assuming every target value
is at least that minimum, each affine output prefix gives a lower bound on
w/W. Propagating those bounds through every incoming and outgoing edge,
with exact downward rounding, puts every state above one after 94 updates.
The minimum lower bound is 4151/4096. This certifies all closed paths when
W>=100, independently of their length. Exact ordinary descents through
1801 exclude the smaller source minima. Full closure cancels the target's
two- and three-primary denominators for every power.

This repairs the primitive-one-turn restriction of the block consumer on
this graph. It does not establish that an arbitrary source has a closed
coding at some power. A finite product relation decides that question for
one specified source word; uniform ordinary-source coverage is separate.

## Grouped zero runs and the role of integrality

For a maximal ordinary run of L zero labels, the source boundary coordinates
have the exact form

    w_i=16^(L-i)*9^i*t,  0<=i<=L,  gcd(t,6)=1.

The preceding nonzero image is prime to three and the following nonzero
input is odd. Thus these are the exact source valuations, not height
parameters freely assigned to a rational word.

For a grouped word 2^M 0^L, closure gives

    t=5*(81^M-64^M)/(17*(16^L*64^M-9^L*81^M)).

[[theory/g0_cycles/L2932_grouped_paired_zero_exclusion/_index|L2932]]
excludes this entire ordinary source family. Its minimum is at least
18*9^L+1, while K<12L. The explicit minimum bound L2921 excludes
L>=8192; the exact remainder checks the largest positive-conductor M
for each of 8191 lengths and always gives t<1. The infinite input and
the resulting exclusion both retain author standing.

The same formula admits rational sources of unbounded minimum, so a
height-only repair that drops integrality still fails. The ordinary
exclusion covers the grouped family, not arbitrary switching of the
three labels. The source valuations suggest unbounded phase changes;
their literal output seams must still close on one unit source.

## Unrestricted offsets and strict target selection

[[theory/g0_cycles/L2933_unbounded_paired_offset_envelopes/_index|L2933]]
replaces the bounded offset test by a complete cyclic interval calculation.
Group each nonzero label s with the L following zeros. At its boundary set
Y=Cw+3^l q-1, where l is the preceding zero-run length, C is positive odd
and q is odd. Require a main target of length s+2+L and sum s+4+3L,
followed by L ones. Its numerator is

    rho=2^(s+4+4L)*q'-3^(s+2+l+L)*q
        -2^(s+4+3L)+3^(s+2+L)+C*3^L*d_s.

The full range of composition numerators gives an interval of width
strictly below two for q'. There is at most one odd candidate, which
still requires literal decoding. These partial maps are nondecreasing,
so any powered closed assignment already closes in one source lap.
The cyclic affine contraction gives finite rational bounds on every q.
Enumeration inside these derived intervals has no preset offset cutoff.

All three stated rational guards fail this complete test. The two shorter
guards also fail all positive odd slopes below 18, clock zero with every
positive local composition, and all 62 fixed-size groupings of two or
three consecutive nonzero returns. The long-zero guard fails the narrow
construction at those slopes. These are scoped rational failures, not
ordinary-source counterexamples or a bound on arbitrary groupings.

On ordinary sources, changing C to another odd C' translates q by
(C-C')w/3^l, an even integer. This preserves every target value and every
literal word. Thus a small slope gives no minimum advantage. When every
zero run is isolated, rotating the actual source by one odd step supplies
Y=27w+2 and q=((27-C)w+3)/3^l. It closes, with the original minimum.
Nearby offsets can fail even on explicit positive ordinary open paths;
other displacements can work locally, so no uniqueness follows.

Allowing a group to end with any m ones, 0<=m<=2L, also has an exact
limit. After writing u=3^(previous m)q, all these modes are included in
clock zero with every positive composition of the full local counts.
Since m=0 is allowed, that union equals clock zero. Its ordinary identity
assignment is u=(18-C)w+2, Y=x. Existence in this enlarged family is
therefore automatic; strict descent is the missing condition.

## Full target routes and remaining gaps

Assume a nontrivial positive ordinary cycle and choose a primitive source
of least (A-K,m). The isolated-one and cancelled-normalizer folds already
contradict that choice on their source classes. L2930 now does so on its
accepted paired phase language, including the displayed mixed generators.
L2928 admits seven remaining paired parameter families to the ordinary
changing-height domain, where an actual half target would lower A-K.

The exact gap is still to force a qualifying closed phase path or a half
target from an arbitrary ordinary source, with every omitted grammar and
normalizer case covered. Merely enlarging a finite table does not establish
that implication. The rational rejection prevents a forcing-independent
coverage argument for this table; it leaves a unit-specific argument open.
The unrestricted ordinary descent supplier remains equivalent to L526,
and the strict strength of these restricted coverage suppliers is unknown.

Alternatively choose a globally least-minimum countercycle. L2931 excludes
every paired source with a powered closed graph path, and L2932 excludes
the grouped two-label source family directly. The complementary paired
language and arbitrary exponent grammars remain open. This assembly keeps
minimum rank throughout; it does not import half-target or block descents
without a separate minimum comparison.

The post-mortem favors compatible phase selection over a universal fixed
macro map: the latter has a complete negative classification, while the
former produces actual ordinary descents. The next construction must use
the integer source rows and the full conductor to select a target with
strict rank, or change the allowed transformations. Complete offset
intervals now decide the specified source dictionary, but neither
unrestricted odd slopes nor variable zero clocks force a different
ordinary cycle. The rational guards and ordinary neighboring holes are
exact tests of that distinction. No uniform source-language bound or
strict target supplier follows.
