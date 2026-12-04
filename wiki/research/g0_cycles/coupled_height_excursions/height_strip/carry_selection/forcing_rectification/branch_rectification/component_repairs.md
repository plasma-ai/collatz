---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/branch_rectification/component_repairs
desc: "Attached repairs preserve the source component; detached cyclic projections and conductor-compatible ordinary seeds give exact native targets."
tags: []
sources: []
created: 2026-10-28T04:40:00Z
updated: 2026-10-28T04:40:00Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/branch_rectification/component_repairs

***

Use the [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/branch_rectification/_index|joint source and complete canonical target conventions]].
Stars denote actual ordinary forcing-d coordinates. Every construction
below selects its input from those source coordinates, without a
supplied target word. Auxiliary ordinary orbit segments need not lie
in the target's canonical envelope; every accepted cyclic target does.

## Keep integer coordinates, then repair forcing

For a positive ordinary periodic row B define
$$f_i=2^{\alpha_i}B_{i+1}-3B_i,\qquad
\delta_i=f_i-d\operatorname{low}(B_i).$$
The identity $DB_0=\sum c_if_i$ holds automatically. This is cyclic
compatibility for variable forcing, possibly signed, not literal
target integrality. The target condition is delta=0.

The actual maximum $B_i=\max(P_i^*,Q_i^*)$ uses both source paths.
[[theory/g0_cycles/L2128_maximum_selector_forcing_error/_index|The maximum-selector argument]]
gives legal heights q_i=nu_2(B_i) and
$$\delta_i=2^{\alpha_i}|U_{i+1}^*|$$
at a sign crossing of U*, with zero defect elsewhere. There are
an odd number of crossings over t steps. At a downward crossing
the formerly larger coordinate must have smaller forcing, hence
height zero. Thus min q=0. The cyclic literal projection for this
q is positive and strictly below B, but may be nonintegral.

Every positive ordinary literal predecessor of y at phase exponent
alpha is obtained by
$$x=(2^\alpha y-d2^q)/3,\qquad
0<x\leq C,\quad x\in\mathbb Z,\quad\nu_2(x)=q.$$
When gcd(d,3)=1, a periodic odd orbit cannot contain a multiple of
3, so those candidates may be excluded. Rebuild backward blocks
attached to unchanged endpoints and decrease the lexicographic score
(number of nonzero defects, sum of absolute defects). On all five
main controls, widths 1,2,3 stop with one defective edge. None of
their source maximum seeds requires clipping to the complete envelope.

Examples are B=(643,506,818), delta=(36,0,0) at forcing 59;
the width-one terminal row
(14017,23474,40274,32737,51637,79987,30628) at 5063 with only
delta_0=-166; and the width-two terminal row
(38165,14639,20650,33592,30428,50876,40774,63778,24571)
at 2617 with only delta_1=-5234.

This failure has an exact explanation beyond the chosen score.
[[theory/g0_cycles/L7923_attached_literal_component_obstruction/_index|The attached-component theorem]]
shows that all literal predecessor paths anchored to the source stay
in its weak functional component. That component already contains
the primitive 2t-cycle and cannot contain a t-cycle. New predecessor
vertices, larger boxes and arbitrary proper block lengths do not
repair this. A single coordinate escaping the component must break
both incident edges while its neighbors remain there. Detached or
global replacements are outside the theorem.

A local unit monotonicity substitute also fails. At alpha=2 the
ordinary crossing (329,328) maps to (247,248). Their physical odd
cores 329,41,247,31 exceed 1 and are prime to 3. The complete literal
predecessors of 248 are 330 and 328. The first is divisible by 3;
the only cycle-eligible one, 328, is below the old maximum 329.
In contrast, 247 has the sole eligible predecessor 329. The
filtered maximum inverse is not monotone. The two-edge path
874 to 328 to 248 at exponents (3,2) is ordinary but stays
attached to the old component. No closed unit source is asserted
in this finite local test.

## Legalize every height and permit detachment

Put beta_i=alpha_i-1. Let dist(i,j) be the sum of beta on the
forward cyclic arc from i to j, with dist(i,i)=0. For an integer
height vector b set
$$Q^+_j=\max_i(b_i-\operatorname{dist}(i,j)),\qquad
Q^-_i=\min_j(b_j+\operatorname{dist}(i,j)).$$
The first is the least coordinatewise legal majorant of b and the
second the greatest legal minorant, for legality
$q_i-q_{i+1}\leq\beta_i$. Indeed the inequalities along every arc
force these bounds for any legal majorant or minorant. The displayed
vectors satisfy the adjacent inequalities by the cyclic triangle
inequality. Subtracting their respective minima gives canonical
vectors with maximum at most sum beta=a-t. This supplies legal
whole-phase forcing choices directly, without enumerating target words.

Solve the full cyclic row Z for each resulting forcing d2^q. At
phase j, replace a coordinate by 2^q_j times an adjacent positive
odd integer about Z_j/2^q_j, within C_j. Both incident edges may
fail. Apply the preceding width-two block descent and repeat on
the resulting local minima.

This particular detached-and-greedy rule fails on inhabited native
controls. Its complete graphs at 5063 and 2617 each have six
minima and no target. Every terminal coordinate's odd orbit returns
to the original source cycle. Greedy attachment has erased the
attempted escape. The 59 graph closes at three minima without a
target. The 2741 and 4371895 tests reach their 300-processed-state
guard with 819 and 1400 generated states; they are incomplete.
These results refute universal native coverage by this rule, not
arbitrary detached repairs or the conditional unit supplier.

## Preserve the generated ordinary orbit

Use the actual source maximum's legal canonical q and its cyclic
projection Z. At every phase, select adjacent odd cores, then
follow the actual ordinary 3x+d map. Accept a reached cycle only
if its primitive odd period p divides t and its exponent total E
satisfies Et/p=a. Repeat and rotate its word into the original
alpha phases; solve for canonical q and R. Check positivity,
exact valuations, full D, all finite carry columns through the
upper zero boundary, complete C bounds, the actual source seam,
nonzero signed charge and both original primitive ranks.

There is a necessary arithmetic correction to the seed selection.
Let g=gcd(d,D) and k=d/g. Every ordinary native target coordinate
and odd value is divisible by k. For R_0=dN/D, the full D condition
gives D/g dividing N, hence $R_0=k(N/(D/g))$. Rotation gives
the same statement in every phase; division by powers of 2
preserves the odd factor k. When gcd(d,6)=1, the ordinary 3x+d
map preserves gcd(n,d). A seed outside kZ cannot reach such a target.

The repaired seed is therefore
$$n=k\cdot\text{an adjacent positive odd integer to }
\frac{Z_j}{2^{q_j}k},\qquad 2^{q_j}n\leq C_j.$$
Seeds divisible by 3 are excluded when gcd(d,3)=1. Duplicate seeds
retain their first phase in the deterministic phase order. The
ordinary paths are auxiliary, not asserted to be canonical target
rows during their transient. Every proposed final row is checked
inside C. Guards are 3000 odd steps and 2048 bits; every retained
seed closes before either guard.

| d | k | Seeds | Seeds reaching a required half cycle | Observed (period,total) types |
|---:|---:|---:|---:|---|
| 59 | 59 | 3 | 0 | (1,2) |
| 2741 | 2741 | 3 | 0 | (1,2) |
| 5063 | 61 | 10 | 5 | (1,2),(7,12),(14,24) |
| 2617 | 1 | 13 | 2 | (9,15),(18,30),(27,45),(36,60) |
| 4371895 | 150755 | 11 | 11 | (9,17) |
| 125 | 1 | 53 | 0 | (3,5),(4,8),(8,16),(19,33),(74,118) |
| 251 | 1 | 32 | 0 | (40,74),(50,80) |

Counts concern seeds, not distinct target cycles. The last two sources
have ordinary unit-normalized U and nonordinary S; the starts are
899 and 1445. Their zero counts concern this seed set alone.
Without the k projection, 5063 and 4371895 produce 10 and 13 seeds
with no accepted target; 2617 has the same two successes because k=1.
The corresponding unprojected cycle types are (14,24),(28,48) at
5063 and (18,34),(54,102),(72,136) at 4371895. At unit forcing
k=1 identically: this arithmetic repair adds no new unit premise.

## Explicit constructed outputs

For d=5063, the source maximum has q=(0,0,1,0,0,0,0), and
Z_0=200507/23. Dividing its phase-zero core by k=61 gives
3287/23; the upper odd neighbor 143 supplies seed 8723. Its
ordinary path is
$$8723,61,2623,3233,7381,13603,2867,427,793,3721,8113,
14701,24583,19703,16043,6649,12505,21289,34465,54229,83875.$$
The final seven values form the cycle, with preperiod 14. In source
phases the target is
$$v=(3,1,1,1,1,1,4),\qquad q=(1,3,3,2,2,2,0),$$
$$R=(32086,53192,100040,85156,137860,216916,83875).$$
Here D=1909, N=12098 and the signed correction charge is 37821108.
The ranks decrease from (14,24) to (7,12). Every R_i exceeds S_i*,
while R remains within C; S_0*=26291 and C_0=114809. The unit
residual is 644, so this is a native target only.

For d=2617, the source maximum q=(0,0,0,0,2,2,1,1,0) gives
Z_6=167006/5. Its physical core 83503/5 has lower odd neighbor
16699, at phase 6. The path begins 16699,26357 and enters
$$10211,16625,13123,20993,16399,25907,40169,30781,5935.$$
The source-aligned target is
$$v=(2,1,2,1,1,2,4,1,1),\qquad q=(1,0,0,1,0,0,0,3,1),$$
$$R=(33250,13123,20993,32798,25907,40169,30781,47480,20422).$$
Here D=13085, N=166250 and the signed charge is -64312775.
The ranks decrease from (18,30) to (9,15); every R_i is below S_i*.
Its unit residual is 9230. In particular the correction charge
need not be positive and must not be replaced by an absolute value.

For d=4371895, the source maximum has q=(0,1,1,3,0,0,0,0,2)
and Z_8=169708521620/3841. The relevant neighboring odd multiple
uses k=150755 and odd factor 73, giving seed 11005115 at phase 8.
One ordinary step reaches the cycle
$$4673405,9196055,7990015,7085485,12814175,10703605,
18241355,7386995,1658305.$$
The source-aligned target is
$$v=(1,2,2,1,2,1,3,4,1),\qquad q=(4,2,2,3,0,1,1,3,6),$$
$$R=(74774480,36784220,31960060,56683880,12814175,
21407210,36482710,59095960,106131520).$$
Here D=111389, M=150755, N=1905136 and charge 6178910569329.
The ranks decrease from (18,34) to (9,17). Every R_i exceeds S_i*,
with S_0*=31507795 and C_0=1380483434. Its unit residual is 11523.
These examples explicitly require the complete envelope beyond R<S.

## Unit specialization and controls

The retained negative 3x+1 cycles through -1,-5,-17 have ranks
(1,1),(2,3),(7,11). The positive 3x-1 cycles through 5,17 have
(2,3),(7,11); the 5x+1 cycles through 13,17 have (3,7). None has
the original odd-half even-total antecedent. This absence is a scope
check, not evidence of a unit distinction. The component obstruction
is generic to deterministic maps; the constructive formulas use
actual ordinary 3x+d edges. Their unproved unit reachability must
use more than the absence of those antecedents.

For odd t there is no ordinary integer cyclic word with multiplier
-3, positive exponents and literal forcing signs in {1,-1}.
A zero coordinate would force its next coordinate to be a noninteger
power-of-two fraction. For every nonzero integer y, -3y+epsilon
has the opposite sign to y. Oddly many such flips cannot close.
This excludes a signed odd-period unit intermediary; it says
nothing about the source's variable signed forcing.

The [[theory/g0_cycles/L7920_large_ordinary_sum_control/_index|large ordinary-S control]]
keeps its native signed target: at (t,a)=(559,886), the word
v=(1^554,4,1,1,2,324) has
$$\rho^-(v)=(3^{559}-238\cdot2^{554})/5,\qquad
\gcd(\rho^-(v),M)=247.$$
It closes at d=M/247 and fails at unit forcing. It is not a
refutation of the positive unit supplier.

At d=1 both full ordinary source modes must enter the missing
reachability argument. The seed projection becomes the identity,
and neither the finite native successes nor the signed exclusion
forces a positive unit half cycle. The
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/branch_rectification/_index|open link]] is component and rank selection using full
source closure, not another acceptance check. The separate
[[theory/g0_cycles/L7921_source_denominator_seam_lattice/_index|denominator-seam analysis]]
does not exclude its d=1,z=0 source case.
