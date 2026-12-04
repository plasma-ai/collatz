---
name: research/g0_cycles/uniform_gcd_cycle_exclusion
desc: "An editable uniform cycle-exclusion sketch using admissible carry operations, signed residuals and full conductor divisibility, with the height-specialization limits retained."
tags: []
sources: []
created: 2026-10-24T10:53:50Z
updated: 2026-12-04T02:53:16Z
---

# research/g0_cycles/uniform_gcd_cycle_exclusion

[[research/g0_cycles/_index|..]]

[[research/g0_cycles/uniform_gcd_cycle_exclusion/additive_norm_representatives/_index|additive_norm_representatives/]]: Exact additive norm certificates, the original-order ideal minimum, a repeated-word obstruction, and the open uniform primitive-word selector.

[[research/g0_cycles/uniform_gcd_cycle_exclusion/block_norms_and_family_census|block_norms_and_family_census]]: Two reports, not derived here. A norm bound for the denominator of a
word made of blocks of one cell is positive only when the numerators
of the blocks lie in a narrow band, and a word of unequal blocks that
is a cycle in the positive integers lies outside that band, by L7899
and by a direct argument. A census of 7,894 cycles of the maps 3x + q
with q <= 4999 separates the cycles with least element below q from
those above. The census was not rerun.

[[research/g0_cycles/uniform_gcd_cycle_exclusion/certificates|certificates]]: S-integer cycle certificates: weighted-pair and bounded-positive-mass obstructions, exact repeat packing, and the missing arithmetic covering input.

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/_index|changing_height/]]: Literal corrections at changing half discrepancies, exact affine reachability and its integer-selection gap, with full inverse lifts and scoped counterexamples.

[[research/g0_cycles/uniform_gcd_cycle_exclusion/complementary_transfer/_index|complementary_transfer/]]: Local residues, one global height scale and an exact lifted minimum transfer construct finite complementary certificates. Uniform coverage remains open; scale ranks, local quartet descent, global support majority and the pair-or-unit-offset supplier fail.

[[research/g0_cycles/uniform_gcd_cycle_exclusion/evidence/_index|evidence/]]: Exact density, fixed-norm, equal-window and raw-triple limitations, signed certificates, and literal coprime carry fixtures.

[[research/g0_cycles/uniform_gcd_cycle_exclusion/shift_crossings/_index|shift_crossings/]]: Rational shift crossings, exact half-factor reconstruction, and the coprime and quadratic obstructions to a literal integer descent.

[[research/g0_cycles/uniform_gcd_cycle_exclusion/signed_carry_residuals|signed_carry_residuals]]: Signed full-conductor residuals, adaptive binary-carry cancellation and admissible descent, and the remaining arbitrary-word decomposition problem.

[[research/g0_cycles/uniform_gcd_cycle_exclusion/source_audit|source_audit]]: The exact fixed-polynomial hypotheses, exceptional loci and effectivity gaps for a uniform cycle-denominator specialization, with scoped counting and repair limitations.

***

The target is
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526: every positive periodic point of the shortcut map is 1 or 2]].
It remains open. The proposed mechanism is to turn the exact closure
$x=\rho/(2^A-3^K)$ of one positive integer orbit into a nonzero
divisibility certificate smaller than its divisor, uniformly in the
number of odd/even blocks.

The retained results are author-recorded at tier 0. They do not bound the
number of blocks, establish a complete proof of L526, or refute every
Diophantine cycle method. The small-block and motif exclusions import
L328's qualified effective logarithm estimate; the proper-prefix theorem
imports Levin's published theorem with its stated noneffective constant.

[[research/g0_cycles/uniform_gcd_cycle_exclusion/block_norms_and_family_census|A page of reports, not derived here, has a norm certificate on words made of blocks of one cell with the place where it stops, and a census of the cycles of the maps `3x + q`]].
Those reports are not author-recorded results of this folder and have
no tier.

[[research/g0_cycles/uniform_gcd_cycle_exclusion/additive_norm_representatives/_index|The
additive-norm argument]] constructs exact original-order representatives
on the reducible $(6,10)$ and two-prefix $(41,65)$ fixtures. L1122
identifies the extra ideal-index obligation beyond the conductor gcd;
L1123 refutes the all-word small-norm equivalence on a repeated rational
word. Primitive-word selection remains open.

[[research/g0_cycles/uniform_gcd_cycle_exclusion/certificates|The S-integer certificate analysis]]
identifies pair differences with the splitting expression, gives an exact
repeat-packing inequality, and derives the remaining flat-word threshold.
[[theory/g0_cycles/L1057_uniform_weighted_pair_certificate/_index|L1057 refutes universal coverage even by unrestricted S-unit weighted pairs]],
using effective p-adic and real logarithm bounds to close every exponent tail.
This closes that specific supplier; it does not refute L526.
[[theory/g0_cycles/L1058_bounded_positive_certificate_obstruction/_index|L1058 rules out every fixed positive coefficient-mass repair]],
with primitive nonintegral counterwords for every prescribed block count
$m\ge2$. The pair-or-positive-sum union is a distinct open hypothesis;
the two counterfamilies do not refute it jointly.

[[research/g0_cycles/uniform_gcd_cycle_exclusion/signed_carry_residuals|The
signed-residual argument]] supplies a different construction:
[[theory/g0_cycles/L1062_five_term_decorated_cycle_certificate/_index|L1062
gives an explicit five-term certificate on the near-critical decorated
family]], including the regime where every block quotient exceeds one.
[[theory/g0_cycles/L1063_binary_carry_residual_or_descent/_index|L1063
supplies an adaptive three-coordinate residual for every binary copy-end
decoration]], under an explicit base-size bound, or an admissible
integer descent for the constant and alternating exceptions. Mechanical
bases are thereby excluded completely except for the trivial cycle.
[[theory/g0_cycles/L1064_one_carry_mechanical_cycle_exclusion/_index|L1064
excludes one admissible carry defect of any coprime mechanical word]]
by an explicit three-term norm certificate and an effective finite
remainder. [[theory/g0_cycles/L1065_intercept_run_cycle_exclusion/_index|L1065
extends the norm construction to one interval of raised intercepts]],
uniformly in its length, with 4,347,724 exact pairs in the complete
finite remainder. It still has a three-term polynomial, so these
operations do not supply a descent for arbitrary carry patterns or a
uniform replacement for the repeated-base hypothesis.
[[theory/g0_cycles/L1061_bounded_forcing_carry_residual/_index|L1061
controls changing copy numerators from one positive interior carry per
copy]], under a stronger size bound. Its exceptional alternating case
reduces to two copy types.
[[theory/g0_cycles/L1066_alternating_binary_prefix_crossing/_index|L1066
excludes that two-type remainder by a sign-crossing residual]], even with
arbitrarily many binary prefix carries inside either copy. This still
requires the stated two-copy representation.
[[theory/g0_cycles/L1067_height_two_unit_fold_supplier/_index|L1067
refutes the bounded affine-fold repair of its height-two unit exception]].
A unit crossing cancels the plus conductor factor but does not construct
an admissible shorter word or exclude the remaining minus factor.
[[theory/g0_cycles/L1068_rational_shift_crossing_exclusion/_index|L1068
extends crossing exclusion to every non-invariant cyclic shift with
integral average exponent and discrepancy at most two]], including
splits of odd order. [[theory/g0_cycles/L1069_half_arc_conductor_split/_index|L1069
reconstructs the half-factor quotient exactly]], with a twisted
affine return rather than a shorter Collatz cycle.
[[theory/g0_cycles/L1070_positive_conductor_split_crossing_obstruction/_index|L1070
rules out every transported two-point crossing throughout the coprime
cell $(K,A)=(306,485)$]]. The
[[research/g0_cycles/uniform_gcd_cycle_exclusion/shift_crossings/_index|reconstruction
analysis]] retains the quadratic local obstruction and a four-point
certificate on the triple-swapped fixture. No uniform multipoint
selection rule follows from that example.
[[theory/g0_cycles/L1071_constant_magnitude_half_sum_fold/_index|L1071
constructs a literal half-length positive integer cycle]] when the
absolute half discrepancy is constant and its averaging denominator
is coprime to the smaller conductor. Its positivity argument excludes
nontrivial lifts from 1. Changing-height normalization and its unit
stripping repair have exact map-preservation failures; a uniform
correction remains open.

The [[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/_index|changing-height
reconstruction]] gives an explicit globally closed padded excursion
and two literal dyadic quotient repairs, with primitive-period and
integer-lift conditions retained. L1072--L1074 describe the formal
linear systems and their exact scope; L1075--L1078 separate successful
padding from its forcing and local obstructions. L1079 constructs
the quotient carry tables. L1080 classifies affine reconstruction
over $\mathbb Z[1/6]$ by denominator divisibility. The counterexample
refuting L1081 rules out target selection from an integral sum coordinate alone. Selection
using both coordinates and the inverse lifts of one fully integral
cycle remains open.

[[theory/g0_cycles/L1082_constant_magnitude_twisted_graph_exclusion/_index|L1082 excludes constant absolute half discrepancies from one through twenty]],
uniformly in period, using a finite transition graph for integral twisted
differences. It includes the cases where both elementary gcd tests fail.
The [[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/twisted_differences|twisted-coordinate analysis]]
retains the general height-lattice bound and the precise failures of direct
coordinate splicing and the first second-fold divisibility test.
[[theory/g0_cycles/L1083_uniform_constant_height_plus_exclusion/_index|L1083 refutes the unrestricted difference graph exclusion at height 31]],
with a primitive positive rational counterword satisfying the entire plus
conductor condition. The sum coordinate rejects it.
[[theory/g0_cycles/L1084_constant_height_small_return_exclusion/_index|L1084 gives a uniform ordinary-source decrease between returns to crossing seeds]],
so an integer constant-height cycle must have a large positive reversal
output. Excluding such large returns and correcting changing heights
remain open.

[[theory/g0_cycles/L1059_s_local_cycle_transfer/_index|L1059 separates
polynomial transfer from integer-only word surgery]], giving the exact
correction for the three-block forcing $-17$ and counterexamples to
its all-rational-word extension.
[[theory/g0_cycles/L1060_signed_block_and_motif_calibration/_index|L1060
provides signed-residual calibrations for one/two blocks and repeated
motifs]], with complete effective remainders. These support the operation
at its stated scope; none supplies a bound on arbitrary block count.

## Exact starting point

For an odd-step word $w=(e_0,\ldots,e_{K-1})$, $e_i\ge1$, put
$E_j=\sum_{i<j}e_i$, $A=E_K$,

$$
\rho=\sum_{j<K}3^{K-1-j}2^{E_j},\qquad \Delta=2^A-3^K.
$$

The rotation identity $2^{e_0}\rho(\sigma w)=3\rho(w)+\Delta$
preserves $\gcd(\Delta,\rho)$ and the reduced denominator.
$\Delta>0$ and $\Delta\mid\rho$ give positive odd integers at every
rotation with exactly the prescribed valuations. Conversely every positive
integer cycle gives those conditions. The number $A$ is the number of
shortcut steps and $K$ the number of odd shortcut steps in the closure formula.

Write each cyclic odd/even block as $(1^{k_i-1},\ell_i+1)$ with
$k_i,\ell_i\ge1$. Its first odd value satisfies
$x_i+1=2^{k_i}a_i$, where $a_i$ is a positive odd integer.
The identity holds for rational candidates as well, but their $a_i$
need not be integers. Replacing full integrality by $a_i\ge1$ loses
the crucial arithmetic restriction.

## End-to-end sketch

1. **Proved.** Pass from a hypothetical nontrivial primitive positive
   integer cycle to $\Delta>0$, $\Delta\mid\rho$, all rotations integral.
2. **Proved algebra; open uniform size.** Form an explicit identity
   $M\rho-\Delta Q=C N$. A pivot $M$ need not be a unit for the
   forward implication. Cancel $C$ only after proving it a unit or retaining
   its exact conductor gcd. Prove $N\ne0$ separately.
3. **Proved on stated strata.** [[theory/g0_cycles/L1050_small_block_divisor_certificate/_index|L1050 closes one and two blocks]]
   and [[theory/g0_cycles/L1051_repeated_motif_divisor_exclusion/_index|L1051 closes the repeated-motif family with unbounded block count]]
   by exponential size bounds, the effective two-logarithm estimate, and
   exact finite remainders. These strata do not exhaust words.
4. **[GAP 1] Open; two proposed suppliers false.** Obtain a residual estimate or structural carry rule for
   arbitrary word order that uses full integer solutionhood before compression.
   The normalized norm inequality in [[theory/g0_cycles/L1053_coprime_cycle_norm_interface/_index|L1053 supplies one coprime-cell interface]],
   but a nonzero representative below its threshold is not supplied.
   L1057 rules out unrestricted weighted pairs alone. L1058 rules out
   positive combinations with any fixed total coefficient bound alone.
   Signed second differences supply L1062's five-term grid construction
   and L1063's adaptive binary-carry residual or admissible descent.
   The latter removes the grid hypothesis, but a suitable repeated base,
   copy-end decoration and size bound are not supplied for arbitrary
   word order. A general descent must also exclude nontrivial lifts from
   the trivial cycle; L1063 does this for its mechanical bases.
   L1064 supplies three-term norm compression for one elementary carry
   of a coprime mechanical word, including its effective exceptions.
   L1065 permits an unbounded interval of changed intercepts but keeps
   three terms. Uniformity in arbitrary staircase complexity remains
   open; a ladder of fixed complexities would not complete the implication.
   L1061 controls a variable-forcing class; L1066 excludes its alternating
   two-type instance. The height-two extension has exact unit crossings;
   L1067 defeats the proposed folds of dyadic scale at most eight.
   L1068 replaces the fixed two-copy representation by a rational
   cyclic shift, but still needs a common divisor of the totals and
   a small discrepancy. L1069's exact factor split leaves a twisted
   affine return with variable forcing, not a closed descent in the
   original class. Even positive integer unit affine returns exist:
   a literal 17-step word takes 83 to $2\cdot83+1$ with positive
   remaining conductor. The coupled complementary arc cannot be dropped.
   L1071 closes the literal-target and trivial-lift obligations for
   constant absolute half discrepancy under its gcd condition. It
   excludes that profile for a nontrivial cycle of globally least
   odd period. The unmodified normalized sum is a literal single
   step exactly when the discrepancy magnitude does not change;
   dividing out factors 2 and 3 fails as a local map correction.
   L1077 supplies an admissible correction on a padded changing-height
   family, and L1079 gives exact quotient repairs of the two larger
   rational witnesses. L1080 solves affine coefficient transport
   after a compatible target is chosen. The missing uniform step is
   selecting that target using full integer closure; integral sum
   data alone do not suffice, as the counterexample refuting L1081 shows.
   L1070 excludes the two-point crossing mechanism on the entire
   $(306,485)$ cell. A uniform multipoint forcing principle or an
   actual integer-only operation remains open there.
   L1059's rational counterwords rule out a
   stronger polynomial descent, not conditional integer-only surgery.
5. **[GAP 2] Proved interface; open nonzero small representative.** For
   arbitrary totals use the finite free algebra
   $B=\mathbb Z[1/2][z]/(z^K-2^A)$, $\beta=z-3$, and
   $P=\sum_j2^{E_j}z^{K-1-j}$. Then
   $B/(\beta)\cong\mathbb Z/\Delta\mathbb Z$ and
   $|N_B(\beta)|=\Delta$, so closure is exactly $P\in\beta B$.
   A nonzero determinant norm of $hP+\beta g$ retains the full
   conductor. Its smallness remains open. Nonzero elements may have
   zero norm: $P=z+4$ for $(K,A)=(2,4)$ in $z^2=16$ is
   an example. Among $P+c\beta$, $0\le c\le K$, at least one
   norm is nonzero, since this norm is a degree-$K$ polynomial in $c$
   with nonzero leading coefficient. This supplies no size bound.
6. **[GAP 3] Open if the height route is used.** Exhibit fixed coprime
   polynomials, fixed group, dimension, degrees and coefficient heights;
   classify all exceptional translates meeting integral word points and
   provide effective finite-remainder data. [The source audit](source_audit.md)
   separates these obligations. Naming Levin's theorem does not discharge them.
7. **Proved conditional implication.** A uniform certificate
   $\Delta\mid N$ and $0<|N|<\Delta$ for every nontrivial candidate
   contradicts closure and proves L526. Its uniform antecedent remains open.

No referee has confirmed that the proposed remaining supplier is strictly
weaker than L526. Its strength relative to the whole target is unknown;
the certificate requirement itself could encode the entire exclusion.

## Failures that constrain the next attempt

[[theory/g0_cycles/L1052_large_minimum_nearfull_conductor_gcd/_index|L1052 gives a primitive rational counterfamily with almost full conductor gcd]].
Its minima grow faster than word length, its spread is below 16, all its
block quotients exceed one eventually, and its whole-word logarithmic margin
tends to zero. Its reduced denominator is nevertheless always greater than one.
This defeats a small-gcd estimate based on those conditions alone, in
noncoprime cells.

[[theory/g0_cycles/L1056_small_raw_cycle_norm/_index|L1056 refutes a small raw norm bound in a coprime first positive cell]].
For its explicit $(61,97)$ word, arbitrary multiplicative transforms in
$\mathbb Z[1/2][\alpha]$ cannot lower the odd norm. After the unit
transform $\alpha-1$, corrections with at most six basis coefficients
cannot meet the necessary energy threshold. Unrestricted additive
correction, division by a nonunit factor, and integer-only rules remain open.

[[theory/g0_cycles/L1054_additive_congruence_compression_obstruction/_index|L1054 bounds the number of words covered by literal congruence compression]]
even when arbitrary additive multiples of $\Delta$ are permitted.
Polynomial multiplier and residual choice counts with polynomial gcd loss
cannot cover its exponential family of primitive coprime words. This does
not count only integer cycles and is not an impossibility theorem for an
integrality-specific rule.

[[theory/g0_cycles/L1055_proper_prefix_conductor_gcd/_index|L1055 controls all independent proper-prefix conductor pivots]]
by $C_\eta 2^{\eta A}$. For a fixed number $s$ of prefix factors,
there are polynomially many choices and the same subexponential gcd bound.
On L1054's family take $\eta=1/8$ and use $A<2K$: the allowed loss is
at most a fixed constant times $2^{K/4}$, whereas the family exceeds
$2^{K/2}$. Thus a fixed product of proper-prefix conductors cannot
repair that all-word compression by supplying a sufficiently large gcd loss.
The constant is not effective, so this is an asymptotic obstruction.

The counting obstruction also has a source-qualified first-positive-cell
version. Use coprime upper convergents $(A,K)$ of $\log_2 3$ in the same
bit construction. [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328's effective two-logarithm measure]] gives
$z-1>1/(540K^{143/10})$, hence $\rho/\Delta<360K^{143/10}$.
Replace the fiber factor $K$ by $1+360K^{143/10}$ in L1054's count.
The family still has exponentially many words. This extension imports
L328; the prime-cell claim itself does not.

## Repair and next test

Weighted differences have automatic nonvanishing but fail the universal
size requirement, as L1057 shows. Allowing arbitrary positive combinations
does give a complete certificate family, but its minimum norm is exactly
the reciprocal of the orbit's reduced denominator. Mere existence then
restates integrality. The missing input is a constraint on those
coefficients, or a different operation, that forces a strict norm decrease
on a hypothesized integer cycle. The flat-word packing calculation retains
an open quantitative gap and does not supply that full-target repair.
A positive four-term sum certifies the weighted-pair counterexample and
admits the complete smooth-modulus test described in the certificate
analysis, but its proposed coverage for $m\ge3$ is false. L1058 supplies
both a finite three-block counterexample and a structural obstruction to
every fixed positive coefficient-mass bound, for arbitrarily many blocks.
Increasing that fixed bound does not repair the supplier.

Allowing a weighted pair *or* a positive four-sum remains an open question.
It needs a structural implication between the failure of one family and
the success of the other. The tested pair-sum density criterion fails even
on L1057's word, where a four-sum certificate is known. The exact failure
and its narrow scope are recorded in the certificate analysis. No such
uniform structural implication or integer-only operation is supplied here;
the union alone is a reformulated missing lemma, not a proof mechanism.

The successful repair is to allow nonunit pivots while preserving forward
divisibility and cancelling only verified units. It works when the remaining
occurrences collapse into a geometric run. For arbitrary interleaving of
letters 1 and 2, the telescope merely gives
$S_1=(\rho-\Delta)/2=\Delta(x-1)/2$, which is at least $\Delta$
on an integer candidate $x\ge3$. It supplies no new small residual.

The quotient formulation has the same limitation:
$F/\beta=\sum_i x_i\alpha^{KE_i-Ai}$ in L1053. Positive coefficients
hold for rational candidates; integer normalized coefficients are exactly
full orbit integrality. They are not an additional height constraint.

The live carry attempt must extend the constructed operations to arbitrary
words. Its concrete norm test is the mechanical $(41,65)$ word with
prefixes 12 and 13 raised: the fixed five-term representative has norm
570974888453669833, exceeding its conductor 420491770248316829.
Try an additive $(\alpha^{65}-3)g$ correction or an actual admissible
word operation with a proved decrease; a new integral multiplicative
factor alone cannot lower the odd norm. The target is a rule uniform in
the carry count, not merely exclusion of this one word.

The variable-forcing alternative must overcome the coprime parsing
obstruction. L1066 handles L1061's two-type alternating exception by
comparing the two actual trajectories, without a norm bound. The three exact coprime
bridge fixtures and the relevant failed identities are retained in the
[signed-residual sketch](signed_carry_residuals.md). Variable-length copy
maps could bypass fixed-base parsing, but then their multipliers vary
and require a new cancellation or contraction estimate. The same original
obligations remain: one integer orbit, admissibility, inverse congruences,
positivity, full conductor, and a strict decrease or a nonzero residual
below its divisor. No uniform completion is established.

At height two, the precise local stall is literal reconstruction after
the plus factor $2^a+3^t$ cancels. L1067 is refuted by a primitive word
at $(t,a)=(23,37)$ with every state above five that defeats all
signed dyadic affine folds of scale at most eight, with arbitrary
integral translation. Increasing the scale again supplies no uniform
selection principle. A successor operation must use additional
integer-only structure, such as conditional quotients or different
target totals, and prove positivity, exact valuations and a
well-founded decrease. Its first stress input is that retained unit
word; the coprime fixtures still require a separate coverage bridge.

The [[research/g0_cycles/uniform_gcd_cycle_exclusion/shift_crossings/_index|exact
shift and quotient analysis]] gives the current boundary of this test.
The quotient's inverse coordinates are explicit, but its target has
variable forcing and a twisted endpoint. Iteration on a tower of
two-power factors therefore needs a new closure proof. The quadratic
half-shift comparison is forced in odd-total cells, but the Pell pairs
$(27+19\sqrt2)(3+2\sqrt2)^j$ satisfy its local integer crossing
conditions. A unit reduction decreases coordinates while changing a
$+1$ forcing to $-1$. Correcting that defect within an admissible
integer word, or proving a global multipoint residual supplier, is
the missing construction. The exact four-point certificate on the
triple-swapped fixture supplies a diagnostic for the latter, without
settling its uniformity.

## Controls and integrality

| Map and start | Odd-step word | Conductor | Normalized odd norm |
| --- | --- | --- | --- |
| $3x+1$, $-1$ | $(1)$ | $-1$ | $1$ |
| $3x+1$, $-5$ | $(1,2)$ | $-1$ | $1$ |
| $3x+1$, $-17$ | $(1,1,1,2,1,1,4)$ | $-139$ | $54905$ |
| $5x+1$, $13$ | $(1,1,5)$ | $3$ | $225$ |
| $5x+1$, $17$ | $(1,3,3)$ | $3$ | $9$ |

Negating the first three orbits gives the $3x-1$ controls through 1, 5
and 17 with the same conductors and norms. They violate $\Delta>0$ in
the positive multiplier-3 exclusions; the one-letter word also has no even
block. The multiplier-5 controls violate the multiplier-3 premise and use
the different block coordinate $(3x+1)/2^k$. Every norm remains divisible
by the absolute conductor, so the sign-insensitive norm interface excludes
none of these cycles.

The decisive positive-integer input is always $\Delta\mid\rho$ for
one orbit. The rational counterfamilies, density-style counts, and
positive block-quotient inequalities do not supply that input.

The [[research/g0_cycles/uniform_gcd_cycle_exclusion/complementary_transfer/_index|lifted residue and global-height construction]]
produces the finite complementary certificates without a density premise.
It retains the exact failure of coarsened transfer and the open compatible-scale
covering rule. [[theory/g0_cycles/L1134_adjacent_modulus_descent/_index|L1134
refutes adjacent-modulus scalar descent]], with its published logarithm
premises stated; a simultaneous dyadic/ternary exchange survives that test.
This does not settle the pair-or-four-sum union.
