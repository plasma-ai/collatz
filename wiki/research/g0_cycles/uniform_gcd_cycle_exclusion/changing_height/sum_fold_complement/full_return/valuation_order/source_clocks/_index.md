---
name: research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/source_clocks
desc: "Joint excursion clocks, their local obstructions, and the full positive reversal-unit kernel left by ordinary closure."
tags: []
sources: []
created: 2026-10-26T23:00:00Z
updated: 2026-10-27T02:28:26Z
---

# research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/source_clocks

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/_index|..]]

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/source_clocks/cone|cone]]: Exact binary and ternary cylinders for a single normal two, and the failures of scalar and neighboring-height substitutes.

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/source_clocks/evidence/_index|evidence/]]: Exact cylinder, clock, local-history, closed-kernel and changed-map checks with retained rational countercontrols.

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/source_clocks/local_lifts|local_lifts]]: Exact ordinary local lifts, the limits of shadow size bounds, and arbitrary finite inverse histories with actual height divisibility.

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/source_clocks/references|references]]: The telescoping defect retained by changing minus-map references, and why mean exponent two does not bound the rational reference.

***

The target remains the guarded ordinary-source exclusion $E_{\min}$
defined in the [valuation/order sketch](../_index.md). Neither the uniform
eligible-valuation bound nor the seed-return comparison is proved here.
The single-two clocks give an exact obstruction to one proposed induction;
the source-conditioned continuation replaces independent local lifts by the
one closed return's positive kernel.

## The argument with its remaining gap

The held first-large-event reduction forces $H<\Lambda(d)$ for an
actual ordinary source, with $d\mid2^H-1$ the actual three-free
difference denominator. Proving the open uniform bound would contradict
this directly. Its unrestricted core arithmetic remains open.
The [single-two calculation](cone.md) refines one family of cores without
covering arbitrary mixed words. Its high-event hypothesis fails at both
neighbors of the proposed induction, by
[[theory/g0_cycles/L2337_single_two_joint_clocks/_index|the joint-clock isolation law]].

A source-conditioned replacement has to use closure. The [local-lift
construction](local_lifts.md) supplies positive odd ordinary windows and
arbitrarily long finite inverse histories through explicit high events.
It therefore prevents those local conditions from substituting for the
full ordinary sum conductor. These examples have small outputs and do not
refute the stronger event comparison or the target.

For a closed pattern with an odd number $r$ of reversals, let block $i$
contain $m_i-1$ normal letters and one reversal $\ell_i>H$.
Write $A_i$ for its exponent total, $T_i=A_i-H$, $R_i$ for its
usual affine numerator, and

$$B=2^H,\quad \rho=1+\nu_3(H),\quad
C=\frac{B^2-1}{3^\rho},\quad a=\sum_iA_i,\quad t=\sum_i m_i.$$

[[theory/g0_cycles/L2338_reversal_unit_conductor_criterion/_index|The closed reversal-unit criterion]]
proves that the positive units
$u_i=(l_i-\sigma_i)/(3^\rho2^{T_i})$ satisfy

$$B^2 2^{T_i+T_{i+1}}u_{i+1}
 =3^{m_i+m_{i-1}}u_{i-1}+CR_i.$$

Odd reversal parity makes this one cycle under stepping by two. Its
positive kernel $K$ gives

$$u_0=\frac{CK}{DM},\qquad
D=2^a-3^t>0,\qquad M=2^a+3^t.$$

All units have the same denominator. The ordinary integrality conditions
are exactly the complete divisibility $DM\mid CK$ and one congruence

$$2^{T_i}u_i+3^{m_{i-1}}u_{i-1}\equiv0\pmod C.$$

The latter propagates around every reversal phase. Together the two
conditions reconstruct every positive odd ordinary phase. They retain
both conductors; no selected collection of primes replaces either test.

[[theory/g0_cycles/L2339_full_ordinary_kernel_conductor/_index|The complete scalar refinement]]
combines both requirements exactly into $Q\mid K$, where
$Q=(D/\gcd(D,B+1))(M/\gcd(M,B-1))$. It also identifies the
actual full and separate-plane denominators. The propagated grid is
included in this conductor, not discarded.

**[GAP SUM]** Exclude the simultaneous full divisibility and grid congruence
on the actual difference grid of a nontrivial primitive source in
$E_{\min}$. Its original rank, $S=l+B\sigma$, un-oriented difference
$U$, every inverse phase, and the two residual gcd guards must remain
coupled to the same ordinary word. The reconstruction alone supplies no
primitive-rank or global-minimality conclusion. No claim that this gap is
strictly weaker than $E_{\min}$ is made.

This is an alternative to the open uniform valuation route, not a
deduction of that route. Solving GAP SUM would exclude the surviving
ordinary sources directly. Together with the changing-height consumer it
would still cover only globally least even-even sources; the odd-gcd and
coprime primitive cases remain separate.

## The real-valued replacements fail

The recurrence is positive, but its individual coefficients need not be
less than one. At $H=3$, use blocks
$(1^{19},14),(4),(4)$. The unique closed positive rational pair has
coefficients

$$\frac{10460353203}{137438953472},\quad
\frac{10460353203}{256},\quad
\frac9{137438953472}.$$

The second exceeds one. All displayed oriented differences $W$ have
denominator $2230404315161$, so this witness is outside the actual
integer-difference grid. It refutes unconditional pointwise contraction,
not a statement retaining that missing grid.

Even a minimum-unit bound $\min_i u_i<1$ is false for closed positive
rational patterns. At $H=1$, use four blocks $(1,1,1,2)$ followed by
thirteen blocks $(2)$. Then $r=17$, $t=29$, $a=46$, and

$$\min_i u_i=
\frac{343436469931192651088296457}
 {241631459895276264674893207}>1.$$

Every unit is nonintegral. The base difference $W$ has denominator
$138999121542547$. This again lies outside the actual difference grid;
it is not a counterexample to $E_{\min}$. It shows why positivity,
exact clocks, odd reversal parity, and rational closure cannot by themselves
prove a real minimum-unit ceiling.

The [[theory/g0_cycles/L1083_uniform_constant_height_plus_exclusion/_refutation|retained height-31 difference return]]
supplies the complementary control. With $A=23091106$, $m=11545611$, $B=2^{31}$ and
$D=2^A-3^m$, its reversal unit is
$u=(B+1)/(3D)<1$, nonintegral. It obeys the clock laws and actual
difference divisibility, but fails the ordinary sum conductor and the
required sum-gcd guard. Its large difference-side cancellation also rules
out treating blanket coprimality of the positive kernel as an evident
repair: its single block has $K=R=M/(B-1)$, since the seed and output
are both one. Therefore $CK=M(B+1)/3$ cancels the entire $M$ factor,
while ordinary integrality would still require $D\mid(B+1)/3$.

## Next mathematical test and controls

The remaining cancellation question and the explicit actual-difference
and actual-sum suppliers are developed in
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/_index|the full-conductor continuation]].
It retains the actual difference divisor and original primitive word;
the broad normalized rational ceiling fails even at a residual height. The first test of this
interface constructs and replays 106 closed positive rational paired
returns: 60 for $3x+1$, one for $3x-1$, and 45 for $5x+1$.
It verifies the reset, binary clocks, recurrence, common denominator,
kernel and grid transport. The two countercontrols above are also replayed.
These are identity tests, not an exclusion census.

For prime multiplier $p=3$ or $5$ and forcing $f=\pm1$, the natural
analogue has $\rho_p=\nu_p(B^2-1)$, $C_p=(B^2-1)/p^{\rho_p}$
and inhomogeneous term $fC_pR_i$. Thus the bare recurrence alone does
not separate the controls. The literal cycles through $5,17$ for
$3x-1$, through $13,17$ for $5x+1$, and the negative $3x+1$
cycles are retained in the evidence. Their primitive totals are coprime,
so their exclusion from this even-even target is a scope fact, not
evidence of a new arithmetic separation. The local
$(213,35)\mapsto(5,53)$ transition remains valid.

The [evidence entry point](evidence/_index.md) needs no scratch files.
All new statements have author standing only. The complete two-conductor
cancellation problem, arbitrary-core comparison, and $E_{\min}$ remain open.
