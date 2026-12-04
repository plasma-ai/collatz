---
name: research/record_depth_duality/annular_cycles
desc: |
  Native annular induction, failed carry relaxations and spatial compatibility of ordered cycle gaps.
tags: []
sources: []
created: 2026-10-27T21:14:19Z
updated: 2026-10-28T06:07:33Z
---

# research/record_depth_duality/annular_cycles

[[research/record_depth_duality/_index|..]]

[[research/record_depth_duality/annular_cycles/anchored_windows|anchored_windows]]: An exact signed-cut supplier for anchored annular termination, complete
finite native cylinders, zero-growth plateaus and first-disagreement
normal forms. Its all-scale original-input estimate remains open.

[[research/record_depth_duality/annular_cycles/carry_kernels|carry_kernels]]: Complete fixed-return carry kernels, exact open-endpoint tuple transport,
and the unpriced boundary defect in mixed characteristic blocks.

[[research/record_depth_duality/annular_cycles/characteristic_composition|characteristic_composition]]: The exact characteristic phase repairs continued-fraction word recursion.
Full native source cylinders and coherent relative relations compose
without restarting the endpoint; their all-scale growth law is open.

[[research/record_depth_duality/annular_cycles/correction_memory|correction_memory]]: Finite phase memory gives boundedness; signed correction defects retain the original-source obstruction to a native lifetime estimate.

[[research/record_depth_duality/annular_cycles/digit_graphs|digit_graphs]]: Balanced native U/V digits and their exact two-endpoint graph share one integer parameter; marginal densities cannot price the last original source.

[[research/record_depth_duality/annular_cycles/induced_returns|induced_returns]]: Exact deterministic A-return gaps, full triple masks, the unconfined lifetime supplier, and failed local repairs.

[[research/record_depth_duality/annular_cycles/relative_paths|relative_paths]]: Exact common-base three-point relations, complete finite phase tests,
relative-cycle counterexamples and the open diameter-dependent
compatibility estimate needed by anchored cut windows.

[[research/record_depth_duality/annular_cycles/return_rank|return_rank]]: Finite ordered return-word rank loss, exact native first tests, and the open arithmetic rate for unconfined survival.

[[research/record_depth_duality/annular_cycles/source_descent|source_descent]]: Shortened native rank certificates, exact quotient carries, and counterexamples to halving, rounded division and uniform diagonal lifetime.

***

The author-recorded
[[theory/models_computation/L7965_balanced_gap_annular_reduction/_index|annular reduction]]
places every positive primitive circularly balanced G cycle of length
p>1 inside [m,2m), with even minimum m and one fixed cut. The B
fixed point 1 is separate. Its first and second native return maps
preserve cycles; the second has floor((m+13)/16) states for m>=4.

This is cycle equivalence between F_m and its induced maps. Excluding
all those F_m cycles only sufficiently strengthens
[[theory/models_computation/L7967_critical_square_gap_cycles/_index|critical-square acyclicity]];
it is not an equivalence with that statement or with boundedness.

## First compression and the halving failure

A direct halving of states is not a graph homomorphism. The native F_8
edge 15->10 would project to 7->5 in F_4, where the A guard fails.
Retaining d=2q+r repairs the exact edge formulas: for F_(2m), the
A guard is 3 dividing 2q+r and the result is 2(2q+r)/3. At B,
the output is floor((8q+4r+1)/3). Its projected quotient differs from
G_B(q) by +1 at (q mod3,r)=(1,1), -1 at (2,0), and zero otherwise.
The complete 2112-case test checks these carries. This encoding alone
does not reduce the number of states. The genuine smaller native
first returns, with all formulas and masks, are in the
[[theory/models_computation/L7965_balanced_gap_annular_reduction/_proof|reduction proof]].

Below U,V,R_m and t_m have the meanings defined there. The full
[[research/record_depth_duality/evidence/_index|finite evidence]]
includes every stated counterexample and spatial compatibility test.

## The true cut cannot be removed

For the same integer input z=16,

    R_30(16)=15, using V(16)=19, U(19)=17, U(17)=15;
    R_32(16)=17, using V(16)=19, U(19)=17.

The first cut is 17 and the second 18. All displayed steps are native.
Consequently the residue masks alone do not define the second return
map as a function of z. Nor do they identify which affine branch to
iterate. This is a direct counterexample to deleting the moving cut.

## Bounded carry errors do not imply acyclicity

Even retaining the true cut and integer-valued intermediate states is
insufficient if the masks are replaced by their error bounds. At m=30,
K_m={15,16} and t_m=17. Native V(15) is undefined, since

    B(30)=40, B(40)=53, 3 does not divide 53.

The relaxed rule (32z+c)/27, |c|<=7, permits the false step

    15 -> 18, with c=6.

The correction 6 is absent from the native mask. Following it with
the genuine U(18)=16 creates the relaxed return 15->16. The reverse
return 16->15 is native, as above. Every value lies in the required
interval, and the cut selects one U on the first return and two on
the reverse return. Thus this relaxed induced family has the exact
two-cycle 15,16.

At the composite level its increasing correction is 48, within 83;
its decreasing correction is 37, within 907. Therefore shrinking the
state interval, the signs of the two drifts, bounded correction errors,
and the correct cut together still do not prove acyclicity. This does
not refute the native R_m claim; its missing ingredient is precisely
the deleted arithmetic mask.

**Post-mortem.** Native induction succeeds as an exact compression.
It does not close in the original family: new slopes, new residue
moduli and parameter-dependent offsets appear. A uniform theorem must
control those masks through successive inductions, including the
terminal integer fixed-point equation. Neither the number of states
nor the coarse error envelope supplies that theorem. The specific
envelope repair is false, while induction with full masks remains open.

## A different repair: descend through ordered adjacent gaps

The order theorem supplies a whole sorted configuration, so it is
reasonable to try reducing its arithmetic size through its adjacent
gaps instead of through the number of retained vertices. This repair
was tested with the base residues included and omitted.

### Exact gap rules and a false unlabelled descent

For two B inputs x<x+d, define delta(x)=0,-1,+1 according as
x=0,1,2 modulo three. Their new gap is

    d' = [4d+delta(x+d)-delta(x)]/3
       in {floor(4d/3), ceil(4d/3)}.                       (P5)

For two native A inputs, 3 divides d and the gap becomes 2d/3.
Thus forgetting the lower input residue gives the partial multivalued
maps

    H_A(d)={2d/3} if 3 divides d, otherwise empty;
    H_B(d)={floor(4d/3),ceil(4d/3)}.

A termination or logarithmic-survival claim for this relaxed family
is false. On any infinite driver with no AA, assign the entering
value 3 at A and 2 at B. Then A sends 3 to 2; B sends 2 to 3 if
the next letter is A and to 2 if the next letter is B. This is a
bounded positive trajectory for every such driver, including every
critical driver. In particular the troublesome B self-loop 2->2
is not an impossible local difference: B(4)-B(2)=5-3=2.

The first test checks all 984 no-AA words of lengths one through
twelve, with 10,252 selected edges, and checks (P5) on 5,000 exact
integer pairs. The infinite counterexample is the explicit selector
just given, not an inference from the finite test.

The lower residues for different adjacent pairs cannot be chosen
independently. Losing that spatial compatibility is exactly where
this descent failed; the counterexample is not a native G cycle.

### Retaining spatial carries has a nontrivial first test

For any ordered block of B inputs x_0<...<x_r, put
g_i=x_i-x_(i-1) and g'_i=B(x_i)-B(x_(i-1)). Then

    sum_(u<i<=v) (3g'_i-4g_i)
      = delta(x_v)-delta(x_u), with absolute value <=2.     (P6)

This is exact telescoping along a spatial interval. It does not bound
the temporal correction walk W in the return-spacing argument: the sums and weights
there are different. The check verifies (P6) on 1,024 blocks of five
gaps, in addition to the pair checks.

Spatial compatibility already excludes the smallest bounded-gap
models. In the ordered-cycle equations of L7965 let g_i=x_i-x_(i-1), 1<=i<p, and let D be their
maximum. Recall b>=a: an A output lies below the next A input range,
so a cycle cannot contain AA.

If D<=5, the gaps between successive A inputs, at indices
b+1,...,p-1, must all be 3. Their B preimages are the consecutive
gaps at indices b+1-a,...,b-1. A B output gap of 3 has input gap
2, so these are a-1 consecutive input gaps of 2 whose output gaps
would all be 3. Three such gaps are impossible:

    B(x+6)-B(x)=8, not 9.

Hence D<=5 forces a<=3.

There is one further exact constraint. If D<=8, the successive A
input gaps are 3 or 6 and the successive A output gaps are 2 or 4.
For the overlapping B input indices

    b+1-a <= i <= a-1,

the input gaps must therefore be 2 or 4 and their B output gaps 3
or 6. There are 2a-b-1 such indices when this number is positive.
Their allowed lower-residue transitions modulo three are only

    residue 0, gap 2 -> residue 2;
    residue 1, gap 2 -> residue 0;
    residue 1, gap 4 -> residue 2.

There is no continuation from residue 2. Thus three consecutive
overlap gaps are impossible, and D<=8 forces 2a-b<=3. All 24
choices of an initial residue and three gaps in {2,4} check this
transition obstruction exactly.

These statements are first tests of a residue-decorated spatial
argument. They show why the bounded selector above cannot simply
be installed independently at every adjacent pair. They do not give
an all-scale average-gap bound: a lower bound on the largest gap
does not force enough other gaps to be large. No period bound or
cycle exclusion is inferred from these small constraints.

**Post-mortem and retained repair.** The unlabelled gap cocycle is
false as a termination supplier. Retaining the common base residues
and the spatial telescoping identity is a credible repair with a
nontrivial first test, but it needs a bound for nonuniform gap
configurations. The missing step is to accumulate the constraints on
overlapping spatial intervals into a lower bound for the *sum* of
the gaps, not merely their maximum. Since that sum is less than m,
such a bound could be compared with the exact return ceiling. No
adequate cumulative inequality has been proved here.

For precision, at the minimum-starting word v of length p, let
s_j be the sum of its first j exponents and s=s_p. Its elementary
integer return ceiling is

    C_v = floor[ sum_(j with v_j=B) 3^(j-1) 2^(s-s_j)
                 / |3^p-2^s| ].

A candidate cycle has m<=C_v and sum g_i<=m-1. Thus one sufficient
spatial certificate would force sum g_i>=C_v for every candidate
with m>=4. This states the exact size of the missing charge; the
small maximum-gap obstructions do not approach it. No strict-weakness
or K claim is attached to this proposed certificate.

## Zero total spatial correction still loses the baseline

Include the dyadic boundary gap g_0=2m-x_(p-1), as well as
g_i=x_i-x_(i-1), 1<=i<p. Their sum is m. With a A inputs
and b B inputs, the gap permutation is i->i+a modulo p, with
slope 4/3 for 1<=i<=b and 2/3 elsewhere. The exact defects are

    eta_0=delta(m),
    eta_i=delta(x_i)-delta(x_(i-1)), 1<=i<b,
    eta_b=-delta(x_(b-1)),
    eta_i=0, b<i<p,
    3g_(i+a)-2^e_i g_i=eta_i,  sum eta_i=0.

Here the lowest A input x_b=3m/2 has delta zero. This completes
the spatial telescope; the boundary correction is fixed by m.
Retaining only zero total correction, the cut, exact A edges and
bounded B errors remains insufficient. The array

    x=(12,14,16,18,21), a=2, b=3,
    g=(3,2,2,2,3), eta=(0,-2,1,1,0)

satisfies those constraints. But B(14)=19 whereas the proposed
cycle needs 18. Its required absolute B residuals (0,-2,-1)
have range two but the wrong baseline; -2 is not native. Keeping
the actual labels delta(m+sum_(1<=r<=i)g_r) rejects it. The
[[research/record_depth_duality/evidence/_index|exact checker]]
also preserves the true small cycle 2,3 with defects (1,-1).

The [[theory/models_computation/L7969_common_cut_pair_survival/_index|common-cut pair obstruction]]
shows that retaining a base residue for just two paths still cannot
give a lifetime bound independent of the original minimum. The
[[research/record_depth_duality/annular_cycles/relative_paths|three-point relation]]
retains overlapping residues and supplies exact finite tests, while
allowing native relative cycles. A positive charge per block is
also false; the retained attempt uses the actual mixture of
[[research/record_depth_duality/annular_cycles/characteristic_composition|characteristic blocks]].

## Remaining arithmetic input

Native mask induction and spatial carry compatibility are tested
continuations, not cycle exclusions. The former must retain the
original minimum and cut while excluding a positive integer at the
terminal fixed-point equation. The latter must charge a sum of
nonuniform adjacent gaps, not only the largest gap. No adequate
all-scale estimate is held. Neither route removes the separate
long-return, quantitative survival, all-wide coverage or FAST gaps.
The [[research/record_depth_duality/annular_cycles/anchored_windows|anchored signed-cut route]]
narrows the original-input window without claiming all-scale exclusion.
Its next input is a cumulative compatibility estimate that retains
the original minimum and permits the exhibited relative returns.
