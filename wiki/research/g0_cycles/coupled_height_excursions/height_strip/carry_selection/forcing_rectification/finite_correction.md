---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/finite_correction
desc: "A complete finite correction procedure keeps both source modes, all carry boundaries and a nonzero quotient; unit-source nonemptiness remains open."
tags: []
sources: []
created: 2026-10-27T12:05:14Z
updated: 2026-10-27T18:54:03Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/finite_correction

***

The input is one ordinary positive 3x+d source, d positive and
odd, with the primitive odd-half-period and changing-height
conditions of [[theory/g0_cycles/L7902_ordinary_unit_rectification_supplier/_index|L7902]].
The target here has the same forcing d. Only the specialization
d=1 is a proposed operation for L7902; a successful changed-forcing
test is not relabeled as a unit target.

All source coordinates P,Q,S,U below are at the actual forcing d.
Every source phase and both ordinary modes are checked. No
independent sign row or rationally reconstructed coordinate is
substituted for this input.

## A finite partial operation

The source box below defines a restricted partial operation. The
[[theory/g0_cycles/L7915_forcing_general_source_box_completeness/_index|forcing-general completeness implication is false]] even when the half cell
is inhabited. For a complete finite operation, replace its upper bounds by
the inclusive integer bounds from
[[theory/g0_cycles/L7914_complete_canonical_target_envelope/_index|the extreme-word envelope]],
and retain every ordinary edge, closure, canonical-height and rank check.
This repairs completeness of the range without supplying nonemptiness.

Use alpha, ell, A_i, c_i and D from
[[theory/g0_cycles/L7900_cyclic_unit_rectification_identity/_index|the exact reconstruction]].
For every integer R_0 from 1 through S_0-1, propagate
$$q_i=\nu_2(R_i),\qquad
R_{i+1}=\frac{3R_i+d2^{q_i}}{2^{\alpha_i}}.$$
Reject a nonintegral edge, a row outside 1<=R_i<S_i, or a failed
return R_t=R_0. Equivalently, enumerate the controlled integer
quotient k=Q_0-R_0 in [1-P_0,Q_0-1]. Every starting value fixes
all later choices, so this tests simultaneous closure, not a
sequence of choices whose seam is assumed later.

For E_i=R_i-P_i the same test reads
$$1-P_i\le E_i\le Q_i-1,\qquad
2^{\alpha_i}E_{i+1}=3E_i+d(2^{q_i}-2^{\ell_i}),\qquad
E_t=E_0+U_0.$$
All heights have the finite row bound
q_i<=floor(log2(S_i-1)). This exhausts the stated positive box;
it is not asserted to exhaust all targets in L7902.

Divide an accepted row by its largest common power of two.
Homogeneity of R mapped to 3R+d low(R) keeps every recurrence,
closure and positive box condition. Thus retaining only
min q=0 loses no target cycle represented in this box.
Among these canonical rows, prefer boundary choices q_i in
{0,H_i} when available; otherwise allow all canonical choices.
Within that pool choose the minimum of
(max_i|E_i|, sum_i|E_i|, R_0). This is a specified deterministic
partial operation. The score uses the actual source P, hence S
and U jointly; this does not prove that the feasible set is nonempty.

## Full closure, exact charge and ranks

For each accepted row, unrolling gives the full conductor equation
$$dN(q)=D R_0,\qquad N(q)=\sum_{i<t}c_i2^{q_i}.$$
Define
$$I(q)=D Q_0-dN(q)=Dk,\qquad
D E_0=d\sum_{i<t}c_i(2^{q_i}-2^{\ell_i})-2^aU_0.$$
These are exact integer equalities. At d=1 the first is precisely
D|N; no proper divisor of D is substituted. At general d it
remains D|dN. Since k=0 would anchor R_0 at Q_0 and the target
at the original odd value x_t, determinism and primitive period
2t imply k is nonzero. For boundary choices,
[[theory/g0_cycles/L7903_nonzero_boundary_switch_charge/_index|L7903 identifies I with the full nonzero switch lift]].

Let y_i=R_i/2^q_i and
v_i=alpha_i+q_(i+1)-q_i. Every y_i is a positive odd integer.
The exact recurrence makes
$$3y_i+d=2^{v_i}y_{i+1}.$$
The left side is positive and even, so v_i>=1 and is its exact
valuation. The word has total a. If p is its primitive odd
period, p|t and its primitive shortcut period is ap/t<=a.
Both ranks are strictly below the primitive source ranks 2t
and 2a, and no target odd value is a source odd value. At d=1,
a<2t also excludes the fixed cycle through 1.

## Finite upper boundaries

If W_i is the larger bit length of P_i,Q_i, then R_i<S_i gives
at most W_i+1 target bits. Verify every multiplication through
the highest input and output bit, followed by a zero column:
$$R_i+2R_i+d2^{q_i}=2^{\alpha_i}R_{i+1}.$$
The unit case has binary carries in {0,1}. At changed forcing
all digits of d are retained. The final carry is zero. Negative
corrections E are differences of these finite positive arrays;
they are not represented as terminating binary negative integers.

The extra upper bit is necessary. At phase 3 of the retained
forcing-5063 source, P=32737 and Q=29666 each have 15 bits,
whereas the accepted R=34465 has 16. Restricting R to the
larger source bit length discards that legitimate target. The
sum bound retains it while keeping a finite upper boundary.

## Complete tests of the stated box

The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/evidence/_index|evidence]]
enumerates every initial R_0 in the specified interval and checks
all accepted equations, binary columns, signs, valuations and ranks.

| forcing d | initial rows | closed rows | canonical rows | boundary canonical rows |
|---:|---:|---:|---:|---:|
| 59 | 1238 | 0 | 0 | 0 |
| 2741 | 24668 | 0 | 0 | 0 |
| 149 | 5512 | 0 | 0 | 0 |
| 49 | 2400 | 0 | 0 | 0 |
| 151 | 1056 | 0 | 0 | 0 |
| 125 | 109472 | 0 | 0 | 0 |
| 251 | 101776 | 0 | 0 | 0 |
| 5063 | 26290 | 7 | 7 | 0 |
| 2617 | 68478 | 393 | 337 | 1 |

At forcing 5063 the selected row is the
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/binary_repairs|interior-height target that changes donor agreement bits]]:
q=(1,1,1,0,0,0,1), R_0=13298, k=719, I=1372571.
The boundary-only attempt fails in this box, and the interior
repair supplies an actual target. The discarded row S-R is
permitted to change forcing.

At forcing 2617 the boundary selector gives
q=(0,0,0,0,0,0,0,1,0), R_0=19733, k=10581,
I=138452385 and Phi_d=46150795/6561. Both ends of the
internal switch interval are retained.

Unit rationalizations of the first five sources fail the ordinary-U
input. The denominator-125 and denominator-251 rationalizations
fail the ordinary-S input. They are rejected before this procedure
is interpreted as an ordinary unit construction.

## Exact remaining link

The construction is proved and exhausts its stated finite class.
Its missing input is a proof that every eligible ordinary unit
source supplies a surviving nonzero k, or a repair showing how
to enlarge the positive box when necessary. The box is sufficient,
not known to be necessary for unrestricted target existence.

Feasibility can still be written using S and alpha alone. Merely
minimizing a score involving U does not make an empty set nonempty.
The source provides a cycle lasting two traversals of the phase
graph; that alone does not force one lasting one traversal.
The ordinary forcing-59 and forcing-2741 sources refute that
forcing-independent inference.

A unit-specific exchange of finite carry paths, using both
source rows and their final zero carries to force a surviving
nonzero quotient, is the open mathematical step. The exact
bounded procedure gives the acceptance test for such an exchange.
The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/exchanged_seam|exchanged-seam exclusion question]]
is a separate tested route to source exclusion and does not fill
this construction's nonemptiness gap.

## Canonical targets and source-bit edits

The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/carry_rounding|complete canonical edit construction]]
enumerates all positive t-words of total a, solves their rational
targets, and tests full D divisibility before scoring them. Its
canonical heights satisfy q_i<=K=a-t, giving the sharper bound
$$R_i\le d\,2^K\rho(\operatorname{rot}_i(\alpha))/D.$$
This follows by bounding each shifted forcing by d*2^K in the
positive cyclic sum. It permits targets outside R<S.

Its lexicographic score counts changed source agreement bits, then
new complete adder tuples, then R_0. This is a different score from
the boundary-preferring correction norm above. It gives the same
5063 choice and a 2617 choice with R_0=37397, k=-7083 and
I=-92681055. Both minima lie inside the source box; neither creates
a literal unit target on the changed-forcing controls.

The [[theory/g0_cycles/L7910_normalized_source_flow_obstruction/_index|source-face flow obstruction]]
rules out generic normalized-flow rounding restricted to existing
source rows. It does not rule out introducing the new rows permitted
here. No theorem forces the finite corrected set to be nonempty
for an ordinary unit source, and no completeness claim is made for
the positive-box restriction.
