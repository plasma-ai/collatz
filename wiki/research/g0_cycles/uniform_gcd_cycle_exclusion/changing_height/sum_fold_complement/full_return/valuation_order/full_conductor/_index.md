---
name: research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor
desc: "One exact ordinary kernel conductor, exponentially many variable columns in repeated sums, and the actual-source cancellation gaps."
tags: []
sources: []
created: 2026-10-27T02:00:00Z
updated: 2026-10-27T11:57:28Z
---

# research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/_index|..]]

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/controls|controls]]: Exact failures of coarse guards, composite-height order, residue counting and the unexcepted width bound, with literal changed-map controls.

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/evidence/_index|evidence/]]: Exact full-conductor identities, the compact balanced witness and bounded sum-cycle searches, with ordinary and changed-map controls.

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/_index|source_transport/]]: Full-source conductors, uniform repeated-row packing and the two-copy mean-cylinder gap.

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/sum_height|sum_height]]: The conditional sum-height exclusion, its unbounded cancellation gap, bounded diagnostic domains and changed-multiplier controls.

***

The target is the constant-height residual $E_{\min}$: a globally least
primitive nontrivial positive ordinary integer $3x+1$ cycle with original
period $2t$, exponent total $2a$, $|h_i|=H\ge21$,
$D=2^a-3^t>0$, $M=2^a+3^t$, and

$$\gcd(D,2^H+1)>1,\qquad \gcd(M,2^H-1)>3.$$

The target is open. The [valuation/order argument](../_index.md) remains
an alternative; its uniform eligible-output and seed-return comparisons
are not supplied by this conductor reduction. Even a successful residual
exclusion, combined with the changing-height part, covers only globally
least even-even sources. The odd-gcd and coprime primitive cases require
separate arguments. No keystone strength classification is asserted.

## Exact ordinary arithmetic

At a reversal cut write $l>\sigma>0$, $B=2^H$,
$S=l+B\sigma$, $W=l-B\sigma$. The normalized sum follows $3x+1$;
the normalized difference follows the signed $3x-1$ equation. A block
contains normal exponents and a terminal reversal exponent $\ell_i>H$.
Its length, exponent total and affine numerator are $m_i,A_i,R_i$;
put $T_i=A_i-H$. The number $r$ of blocks is odd.

[[theory/g0_cycles/L2338_reversal_unit_conductor_criterion/_index|The closed unit criterion]]
uses $\rho=1+\nu_3(H)$, $C=(B^2-1)/3^\rho$ and
$u_i=(l_i-\sigma_i)/(3^\rho2^{T_i})$. Its skip-two positive kernel
$K_i$ gives $u_i=CK_i/(DM)$. It requires both full divisibility
$DM\mid CK_i$ and the propagated grid
$2^{T_i}u_i+3^{m_{i-1}}u_{i-1}=0\pmod C$.

[[theory/g0_cycles/L2339_full_ordinary_kernel_conductor/_index|The complete scalar criterion]]
combines those two requirements exactly. Define

$$g_D=\gcd(D,B+1),\quad g_M=\gcd(M,B-1),\quad
q_D=D/g_D,\quad q_M=M/g_M,\quad g=g_Dg_M,\quad Q=q_Dq_M.$$

Then

$$v_i=\frac gC u_i=\frac{K_i}Q,\qquad
\operatorname{den}(\hbox{original phase})=\frac Q{\gcd(Q,K_i)}.$$

Ordinary reconstruction holds if and only if $Q\mid K_i$. The two
actual plane denominators are

$$\operatorname{den}(S_i)=\frac{q_D}{\gcd(q_D,K_i)},\qquad
\operatorname{den}(W_i)=\frac{q_M}{\gcd(q_M,K_i)}.$$

The grid was absorbed into this equality, not omitted. All planes,
inverse phases and the original literal word must remain those of one
closed source. The criterion does not imply that the reconstructed
length $2t$ is primitive or globally least.

**Open link.** Exclude $Q\mid K_i$ on the actual guarded, primitive,
globally least source domain. On exactly that domain this is an equivalent
arithmetic interface to the target. A theorem on a larger rational domain
would be a sufficient supplier, but broader quantification alone proves
no strict-strength relationship.

## Why a real ceiling needs the actual difference condition

[[theory/g0_cycles/L2340_rational_normalized_unit_ceiling/_index|The broad normalized-unit ceiling is false]].
Its explicit $H=42$ rational return has both coarse guards, primitive
original rank and every original phase above one, yet every $v_i>5$.
The construction uses balanced block lengths 71 and 72 and
$r=2^{127}-1$ blocks. It is not a hypothetical ordinary counterexample:
its complete difference plane fails modulo 79, and its complete sum is
nonintegral by a short prefix congruence and a global real upper bound.

The two successful arithmetic tests on this family are reusable mechanisms:
look for a noncancelling factor of a full conductor, or compare an exact
prefix residue with a real upper bound for the same complete sum. Their
success on balanced blocks is not a classification of admissible source
words. An ordinary source passes every such prefix identity; no theorem
forces an obstructing cut at unbounded period.

[[theory/g0_cycles/L2342_difference_conditioned_unit_ceiling/_index|SC is the source-conditioned repair]]:
for $H\ge21$, on a primitive positive rational return satisfying the
entire actual difference condition $q_M\mid K_i$, some
$J_i=K_i/q_M$ is less than $q_D$. Thus some $v_i<1$, contradicting
ordinary integrality. The coarse guards are not assumptions of this
stronger proposed supplier. Its comparison with $E_{\min}$, U, SD and
SH is unknown. The balanced counterexample is outside SC because of 79.

The [[theory/g0_cycles/L1083_uniform_constant_height_plus_exclusion/_refutation|held complete height-31 difference return]]
is inside SC's declared domain. It has

$$t=11545611,\quad a=23091106,\quad g_D=1,\quad
 g_M=2^{31}-1,\quad K=q_M=\frac M{2^{31}-1}.$$

Hence $J=1$ and $v=1/D<1$. The long trajectory and kernel identity are
held premises; the short test only recomputes the new normalization and
guard arithmetic. The inequality $D>1$ follows from
$3^t=27^{t/3}<32^{t/3}$ and $a>5t/3$. This source fails the residual
sum guard and provides no classification within the guarded domain.

The next SC step is to bound some $J_i$ after the *whole* $q_M$
cancellation on the same closed difference source. The
[local-lift obstruction](../source_clocks/local_lifts.md) permits arbitrary
finite ordinary inverse histories and therefore does not provide this
missing global bound. No SC exclusion is proved.

## A separate actual-sum supplier

[[theory/g0_cycles/L2341_sum_denominator_height_bound/_index|SH asks for a sum-height bound]]
on every actual rational $3x+1$ cycle above one with nontrivial reduced
denominator dividing $B+1$. Its [conditional implication and exact gap](sum_height.md)
use the full sum of an assumed ordinary source, including its leastness.
SH remains open after its first tests. It avoids an assumption that every
seed orbit is finite, but replaces that problem by unbounded complete
sum cancellation. No reduction identifies that input with an
equidistribution conjecture or proves it inaccessible.

[[theory/g0_cycles/L2343_fixed_sum_pairing_graph/_index|The fixed-sum graph criterion]]
handles all possible repetitions of any one specified integral sum cycle.
It has a finite complete state set and literal ordinary transitions. It
does not enumerate all sum cycles or imply a uniform graph contraction.

A joint-residue test over the recorded sum loops checks 1574 signed
patterns, of which 1566 have primitive original words, with both coarse
guards and the complete sum condition. None passes the complete difference
condition. This is inconclusive: all eight parameter rows have minimum
$S=1$, below the ordinary-source range, and their independent-residue
expectations are below one. They do not sample the range SH addresses.
The [controls](controls.md) retain the precise failed inferences.

## Repetition and cyclic correction

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/_index|The complete source-transport sketch]] retains the same source and splits its normalized sum word as $\beta=\gamma^k$. [[theory/g0_cycles/L2345_cyclic_quotient_correction/_index|Cyclic quotients preserve both actual plane denominators]]; they do not automatically produce a new ordinary source or a negative corrected sum. [[theory/g0_cycles/L2349_antiperiodic_repeated_row_packing/_index|Complete signed closure and lattice packing]] force more than $2^H$ variable columns in every repeated sum, without a power-separation premise. Primitive sums still have the qualified $h\ge19$ bound. [[theory/g0_cycles/L2350_two_copy_mean_exchange/_index|The two-copy mean exchange]] leaves arbitrary mixed normal cores and common-reversal groups as explicit arithmetic gaps. The sufficient $\mathrm{SH}_{10}$ and $\mathrm{SH}_{18}$ suppliers remain open; neither a uniform upper count nor complete conductor exclusion has been established.

## Standing and next move

The scalar criterion, the fixed-loop graph and the broad-ceiling refutation
are author-recorded. SH, SC, the full-conductor exclusion and $E_{\min}$
are open. The [evidence](evidence/_index.md) replays exact inputs and
checks the named finite domains; its success is not independent review.

The best source-conditioned continuation is SC after complete difference
cancellation. If that inequality fails, its witness must retain the
actual denominator and primitive original source; merely positive rational
units or coarse guards are insufficient. Full-conductor noncancellation
and the actual-sum SH route remain distinct live alternatives.
