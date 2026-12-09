---
name: research/g0_cycles/shared_integer_values/moment_closure
desc: >-
  Multiplier-power populations force recurrent means to be integers. Exact
  localized moment graphs, a terminal convex hull and its signed repair
  isolate the remaining unit-specific recurrence supplier.
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-12-09T06:46:49Z
---

# research/g0_cycles/shared_integer_values/moment_closure

[[research/g0_cycles/shared_integer_values/_index|..]]

[[research/g0_cycles/shared_integer_values/moment_closure/all_phase_residues|all_phase_residues]]: All-phase rational residues give an exact integer recurrence and shifted-gcd obstruction; arbitrary permitted finite prefixes remain realizable.

[[research/g0_cycles/shared_integer_values/moment_closure/evidence/_index|evidence/]]: Exact interval and collision certificates, all-mass moment graphs, literal population constructions and bounded all-phase residue comparisons.

[[research/g0_cycles/shared_integer_values/moment_closure/scope_limits|scope_limits]]: Exact finite strip bounds, a wide-strip word-growth barrier, and the denominator-only scope of the affine p-adic valuation invariant.

[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/_index|shifted_gcd/]]: An open global gcd bound, exact cell and pair reductions, a four-block exclusion, failed window bounds and the uniform block-count gap.

***

The target is [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|the
exclusion of every nontrivial positive integer cycle]]. Retain one ordered
finite set of ordinary odd integers y_i>1 and its actual connected successor
matching, with 3y_i+1=2^(e_i)y_(pi(i)). The same value is used in both incident
equations. Orbit order is used below only to simplify indices.

The [[research/g0_cycles/shared_integer_values/arithmetic_selection|arithmetic
selection argument]] supplies forced balanced zero relations and sharp
rational row propagation. Its remaining replacement condition splits into
two different questions: forcing ordinary integrality, and supplying a new
closed trajectory. The first has an exact solution for a specified family
of weights. The second is still open for literal positive forcing one.
All new claims below are author-recorded, without independent review.

## Whole argument

Choose a hypothetical nontrivial integer cycle with minimum diameter among
all such cycles. Write a=min Y, b=max Y, p_i=2^(e_i), and let F send u_i to
p_i u_(i+1). The construction and its standing are:

1. **Held:** use the moment points (y_i,p_i), with mass-one weights w and
   value w.Y. Balanced corrections d have sum(d)=d.Y=0. A proposed target
   row has multiplier moment sum p_i w_i=2^f. Its successor uses the very
   same mean; independent incident lifts are not allowed.
2. **Held:** [[theory/g0_cycles/L2175_population_integer_closure/_index|L2175]]
   identifies nonnegative corrected representations with the moment hull.
   Restricting to populations of fixed mass 3^h forces every recurrent
   mean to be an odd ordinary integer, even with signed counts. This is
   an actual divisibility identity, not an extra integrality assumption.
3. **Held:** [[theory/g0_cycles/L2176_localized_moment_fibres/_index|L2176]]
   represents every mass at once by a finite integer graph. Nonnegative
   weights use a localized lattice on each minimal face; signed weights
   use the full affine module and a separately specified mean interval.
4. **Open, decisive supplier:** prove that for literal m=3,c=1 every
   nontrivial ordinary integer source has a second recurrent component
   inside [a,b], or construct another nontrivial integer cycle with smaller
   maximum using the signed or fixed-clock variant. No uniform invariant
   subset or separating inequality supplies this implication here.
5. **Held consumer:** two distinct actual cycles cannot share a value,
   because the odd successor is deterministic. A second cycle in [a,b]
   is therefore disjoint from Y, lies strictly in (a,b), and has smaller
   diameter. This contradicts the minimum choice. A smaller maximum gives
   the analogous well-ordering contradiction if that is the chosen bound.

The supplier is a target-equivalent sufficient condition, not an
independently confirmed weaker keystone: if L526 holds there is no source to which
it applies, and the consumer proves L526 from it. The consumer needs no
decrease in period. The existing
[[research/g0_cycles/synchronous_mixing/_index|synchronous
mixing comparison]] also uses maximum descent; no novelty is claimed for
that well-ordering principle.

## Exact population construction

For r=m^h write n_i for integer counts of total r, S=sum n_i y_i and
z=S/r. The multiplier moment and shared successor row are

    sum_i 2^(e_i)n_i=r 2^f,
    m S+c r=2^f S'.

After h rows, 2^A S_h=m^h S_0+c r B, so r divides S_h. Every recurrent
mean is integral. The counts can be signed if positivity and boundedness of
z are imposed independently. Corrections lie in Z[1/(2m)], even when the
weights themselves lie in Z[1/m]. Pure populations r u_i always reproduce
the source. Thus nonemptiness does not imply descent.

For an integer candidate p=(z,2^v_2(mz+c)), the nonnegative all-mass test is
membership of (1,p) in the Z[1/m] module generated by (1,y_i,2^(e_i)) on
the minimal face containing p. Relative-interior approximation gives a
positive representation after increasing h. On a planar face the exact
test compares the gcds of two-column determinants before and after adjoining
p; only primes dividing m may disappear. No rank-width, coefficient or
population-mass cutoff is used.

The complete finite graph keeps the actual successor only when its endpoint
passes the same test. A locally feasible moment keeps the next value in the
scalar hull, but need not keep its next moment feasible. This is the precise
local-versus-recurrent gap.

## Controls and constructive calibration

The table gives complete localized graphs representing all masses m^h,
with one row for each stated literal source. The cycle lengths include the
source, which is always preserved.

| Source | Integer vertices | Recurrent cycle lengths |
| --- | ---: | --- |
| 3x+1 fixed odd point | 1 | 1 |
| 3x-1 through 5 | 2 | 2 |
| 3x-1 through 17 | 20 | 7 |
| 5x+1 through 13 | 9 | 3, 3 |
| 5x+1 through 17 | 3 | 3 |
| 3x+59 six-cycle | 35 | 6 |
| 3x+5 word (1,2,2) | 3 | 3 |
| 3x+5 seventeen-cycle | 902 | 17 |
| 3x+13 fifteen-cycle | 599 | 15 and seven 5-cycles |

The offset-59 exponent-one face excludes exactly 221,229,...,349 at every
mass: its source values are all 1 modulo eight, while these candidates are
5 modulo eight. This is a face condition, not a rejection of the source.

There are actual positive constructions. On

    Y=(179,275,419,635,959,1445,1087,1637,1231,1853,
       1393,131,203,311,473),  c=13,

the retained five populations of mass nine produce
(251,383,581,439,665), word (1,1,2,1,3). They have both exact moments
and a common shared mean on each row. For 5x+1, populations
(4,1,0),(0,4,1),(4,0,1) of mass five on (13,33,83) give the cycle
(17,43,27), word (1,3,3), even without corrections. Its period is unchanged
while its diameter decreases. The source through 17 has no further interior
cycle. These controls validate the construction and reject a supplier blind
to the sign or multiplier; they do not prove the unit-offset supplier.

## The geometric obstruction and its tested repair

[[theory/g0_cycles/L2177_terminal_positive_moment_hull/_index|L2177]] gives
an exact obstruction at every period. For the positive rational unit cycle
(85,151,125,211)/47, word (1,2,1,3), the only periodic real trajectory in
its moment hull is the source itself. Four exact inverse-image rounds prove
this after removing its forced top-section cycle. Nonnegative coefficients,
arbitrary balanced corrections and arbitrary periods cannot escape that hull.
The integer clearing has forcing 47, so this does not refute an
integer-specific unit supplier.

Signed weights with denominator nine on the integer clearing give the strict
interior target (101,175,143,119), word (1,2,2,2). All weights, moments and
corrections are retained. Hence the signed bounded-mean repair really escapes
the obstruction, and is not dismissed because its convex predecessor failed.

The finite same-clock test covers all 1035 rotation classes with
2<=K<=8 and 3^K<2^E<4^K. The balanced word
floor((t+1)E/K)-floor(t E/K) lies in the source hull in 983 classes and
fails in 52. Other same-cell targets of smaller maximum repair 23 failures;
29 remain terminal for that finite comparison. These are rational-word
calibrations. The all-period statement rests on L2177's interval proof.

For a fixed target clock K,E, L2175 also permits all coefficient denominators
coprime to D=2^E-m^K. The seventeen-state offset-five source contains its
balanced same-clock target in the hull, and the target lowers the maximum,
but its denominator is 1015513, with

    D=2^27-3^17=5077565=5*1015513.

Since the source values are integers, no representation of this target can
have every weight denominator coprime to D. This is an obstruction for every
such representation, not a particular choice of triangles. The source's
forcing is five, so the literal +1 supplier is still unproved.

## What signed weights and full collision rank leave open

[[theory/g0_cycles/L2179_index_eight_moment_lattice/_index|L2179]] proves
that a primitive integer source containing both exponent patterns (1,1)
and (1,2) has affine moment lattice of index eight. Its coset contains every
actual odd row of the same map. Signed integer weights already represent
them, so larger masses and larger coefficient rings add no integer candidates
in this family. The two pattern hypotheses are not claimed for all unit
countercycles. Exact small numerator clearings test 789 cases for multiplier
three and 60 for five, with either sign of the forcing.

[[theory/g0_cycles/L2178_full_collision_recurrence_control/_index|L2178]]
uses the actual offset-five seventeen-cycle. Equal eight-subset differences
span all fifteen dimensions of the balanced zero space. Nevertheless its
complete interval [187,2773] contains 1294 odd values and only the source
cycle. Even signed populations of every mass 3^h give no second recurrent
component there. This defeats a rank-only supplier without imposing a
coefficient cutoff. Its c=5 prevents transferring the conclusion to literal +1.

The signed graph tests also allow means in [3,b]:

| Source | Affine index | Cycles in [a,b] | Cycles in [3,b] |
| --- | ---: | --- | --- |
| 3x-1 through 5 | rank one | 2 | 2 |
| 3x-1 through 17 | 8 | 7 | 2, 7 |
| 5x+1 through 13 | 600 | 3, 3 | 3, 3 |
| 5x+1 through 17 | 96 | 3 | 3 |
| 3x+59 six-cycle | 16 | 6 | 1, 6 |
| 3x+5 seventeen-cycle | 8 | 17 | 1, 3, 3, 17 |
| 3x+13 fifteen-cycle | 8 | 15 and seven 5-cycles | also fixed point 13 |
| 3x+47 terminal-hull source | 16 | 4, 4 | 1, 4, 4, 7 |

Lowering the minimum repairs some controls, but a uniform nontrivial unit
descent remains open. Fixed points 5,13,47,59 use their respective forcing.
The unit fixed point one lies outside [3,b]. No other unit cycle is supplied.

## Remaining mathematical task

The proved integrality and exact all-mass reduction make the open step
sharper: construct a second recurrent component, or a different global
integer incompatibility, using ordinary shared values and literal positive
forcing one. Neither a larger mass census, maximal zero rank, nor local
affine feasibility is that input. A new nonlinear inequality would have to
control actual transitions or support geometry and survive the exact controls
above. No such inequality is asserted here.

The separate [[research/g0_cycles/shared_integer_values/moment_closure/all_phase_residues|all-phase
comparison]] gives a global shifted-gcd condition and proves that every finite
allowed prefix is realizable. It does not replace the whole-cycle target.
The [[research/g0_cycles/shared_integer_values/moment_closure/scope_limits|spread
and valuation limits]] preserve the exact scope of the other attempted routes.

Run the [[research/g0_cycles/shared_integer_values/moment_closure/evidence/_index|local
evidence entry point]] for the finite certificates, complete graphs and stated
small cells. The quantified proofs are on L2175-L2181; numerical calibration
does not upgrade them or prove the missing recurrence supplier.
