---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/integer_ceiling
desc: Integer carry ceilings under H1, with complete cofactor and transport interfaces and an open unbounded primitive-gain supplier.
tags: []
sources: []
created: 2026-10-26T20:10:00Z
updated: 2026-10-26T22:55:56Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/integer_ceiling

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/integer_ceiling/cofactor_selection|cofactor_selection]]: Exact cofactor embedding, reciprocal failures, full-content two-sided windows and the remaining circuit height estimate.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/integer_ceiling/evidence/_index|evidence/]]: Exact reproducible checks of grouped pd gaps, sparse integer exclusions, corrected transport and full-prefix cofactor geometry.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/integer_ceiling/limits|limits]]: Precise remaining inputs for individual-entry, analytic-radius and two-place alternatives to the primitive-height supplier.

***

The target is [[theory/spine_potential/L527_g1_tower_kill/_index|L527]].
The independent
[[theory/g1_tower/L3195_h1_subpolynomial_carry/_index|subpolynomial carry ceiling]]
includes arbitrary shallow bursts. The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/automatic_interpolation/ceiling|uniform transfer from a finite reciprocal-sum bound]]
gives a stronger constant ceiling, conditional on the author-recorded
L6000 input retained with its focused reading. Under that input a cofinal
unbounded nonzero gain supplier suffices. It remains open. All own results
are author-recorded, tier 0; no whole-pillar proof or strictly weaker
keystone is claimed.

## Complete sketch and standing

1. Assume one positive integer $M$ has H1 and keep $Y=M+1$ fixed.
   [[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577 supplies recurrent pd anchors and tending clearance]],
   while [[theory/g1_tower/L601_tape_infinitude_form/_index|L601 gives divergence on this integer slice]].
   [[theory/g1_tower/L1453_pd_exit_mass_uniformity/_index|L1453 bounds each complete gap before the next pd anchor]].
   These are held inputs; shallow runs inside a gap are not omitted.
2. Form the complete carry kernel. If $E_j$ counts even steps before odd
   time $t_j=j+E_j$, set $c_j=2^{E_j}-2^{E_{j-1}}$, $E_{-1}=0$,
   $f=\sum c_jq^j$, $K_{n,N}=\{P:\deg P\le n,[Pf]_j=0\ (n<j<N)\}$,
   and $B_P=[Pf]_{\le n}$. Its image is
   $\pi_n(P)=3^n(P(2/3),B_P(2/3))$, with weight
   $D_n(P)=\sum_i|p_i|2^i3^{n-i}$.
   [[theory/g1_tower/L3184_primitive_quotient_width/_index|L3184 proves that the full coefficient-gcd optimum is its rational quotient gauge $h_{n,N}$]].
   [[theory/g1_tower/L3187_cofinal_rank_two_returns/_index|L3187 gives cofinal rank-two availability]].
3. Use $N(n)=\lfloor(19n+5)/10\rfloor$ and exactly
   $H_n=t_{N(n)}+1$ letters. Let $T_{n,H_n}(Y)$ be
   [[theory/g1_tower/L3190_prefix_capped_primitive_selection/_index|L3190's complete capped optimum excluding the actual line $Yz_1+z_2=0$]].
   Exact valuations below $H_n$ are determined; a frontier vector needs
   only the guaranteed precision $H_n$ plus a separate nonvanishing check.
4. [[theory/g1_tower/L3195_h1_subpolynomial_carry/_index|L3195 proves]], for every $\epsilon>0$,

   $$
   T_{n,H_n}(Y)\le b_{Y,n,N(n)}
       \le Y C_{M,\epsilon}(n+2)^\epsilon.
   $$

   The same bound holds for every nonzero exact primitive gain, uniformly
   in $N>n$. The constants depend on the fixed integer and its H1 cutoffs.
   This is an upper bound, not a matching asymptotic formula for width.
   The stronger conditional bound is
   $b_{Y,n,N}\le C_M=2M\exp(K/3)$ with
   $K=8/(1-2^{-1/40})$, uniformly in both indices. The
   [[theory/g1_tower/L3195_h1_subpolynomial_carry/evidence/verify/carry_width_reading|focused reading]]
   checks the original-source conversion and full-content transfer,
   without awarding a tier to L6000.
5. **[GAP: unbounded useful-gain supplier]** Find cofinal rank-two levels
   with $T_{n,H_n}(Y)\to\infty$, or a sufficient different
   original-integer primitive-height construction. This would contradict
   the constant ceiling. If using L3195 alone, a fixed positive polynomial
   power would suffice, but is unnecessary under the reciprocal-sum input.
   No lower supplier is proved. Its difficulty is primitive projected
   height and nonzero selection through actual-root capture, not rank
   or the existence of a finite selector.

On the actual-integer H1 domain this full supplier has the force of L527
by the implication just given and converse vacuity. No independent
referee has classified it as strictly weaker.

## Why the ceiling includes shallow bursts

At consecutive pd anchors $c_i,c_{i+1}$ with depths $d_i,d_{i+1}$,
write $G_i=c_{i+1}-(c_i+d_i)$. Positive clearance gives
$G_i<3d_{i+1}/2$. The entire intervening word has affine offset

$$
0<B_i\le\tfrac13(3/2)^{G_i},\qquad
B_i/2^{d_{i+1}}<\tfrac13 2^{-\lfloor d_{i+1}/10\rfloor}.
$$

The strict discount follows from $3^{15}<2^{24}$. If
$y_{c_{i+1}}=2^{d_{i+1}}m_{i+1}$, the increase of normalized carry
$\Omega_t=(x_t+1)/(Y3^{\#\text{odd before }t}/2^t)$ is bounded by

$$
\log(\Omega_{c_{i+1}}/\Omega_{c_i})
 \le \frac{2^{-\lfloor d_{i+1}/10\rfloor}}{2m_{i+1}}.
$$

At each fixed depth the odd parts are distinct positive integers.
Their reciprocal sum over $R$ selected endpoints is at most
$1+\log R$. H1 lets the minimum depth tend to infinity, making the
summed depth weight arbitrarily small. This is the arithmetic step
that formal words and auxiliary real orbits cannot replace.
The [[theory/g1_tower/L3195_h1_subpolynomial_carry/_proof|full proof]]
gives the exact constants and the passage to the odd-time index.

[[theory/g1_tower/L3196_slow_h1_no_integer_realizer/_index|L3196 excludes the slow balanced formal H1 word from integer realization]].
More generally the pd-anchor prefix multiplier cannot be
$O(i^\alpha)$ eventually for any $\alpha<1$. This leaves fast and
irregular H1 schedules. The increasing one-even-gap ramp is not
excluded by this consequence.

## Repairs and next quantitative task

[[theory/g1_tower/L3192_integer_gain_saturation/_index|L3192 constructs primitive exact-bit gain approaching integer evaluation width]].
It gives no independent lower growth of that width.
[[theory/g1_tower/L3193_balanced_capture_transport/_index|L3193 gives the balanced-capture dichotomy and the corrected transport threshold]].
Its area-normalized charge is
$\chi\sqrt{A_1/A_0}$; release needs a separate growth estimate.
Actual-root persistence is permitted by that theorem.

[[theory/g1_tower/L3194_hankel_carry_embedding/_index|L3194 embeds every square deposit cofactor into the original carry kernel]].
[[theory/g1_tower/L3197_weighted_kernel_circuits/_index|L3197 describes the complete weighted kernel ball by support-minimal dependencies]].
The [cofactor tests](cofactor_selection.md) show that one contiguous
cofactor can be nonzero with nearly maximal observed valuation and
still have extremely small gain, even in the complete quotient norm.
The tested replacement is to use the complete circuit image, with
transport charges and actual-root exclusion, and seek unbounded nonzero gain. A quantitative depth/content/height estimate on that
complete family remains needed. The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/automatic_interpolation/_index|automatic interpolation account]]
tests alternative forms after the original prefix, proves the obstruction
to finite linear compression and retains the remaining growing-system
height gap. Larger finite samples cannot substitute for the supplier.

## Failure log

| Proposed link | Standing and exact failure | Repair or remaining input |
| --- | --- | --- |
| Positive area-change sign in persistence threshold | False; explicit rational polygons in L3193 | Use $\log_2\chi\ge(\Delta H-\log_2(A_1/A_0))/2$ |
| Saturation alone closes the target | Unproved; its lower bound is relative to the same unknown width | Obtain unbounded useful width or gain under the reciprocal-sum input |
| A deep run contributes repeated factors to a Hankel minor | False; its deep state occurs only once in the single-impulse factorization | Correlate several deposits and pay full prefix cost |
| Positive deposits make the reciprocal correction positive | False; burst $r=16,k=2$ gives $R_2=-1/3$ | Two-sided or noncontiguous circuits |
| A raw $3^m$ coefficient price survives primitive content | False; retained $m=1203,k=128$ has primitive slope $v_3=1147$ | Work with the full two-coefficient gcd |
| $V\ge H-2$ makes a cofactor useful | False; actual seed $63728127$, $H=196,V=194$, gain below $2^{-236}$ | Control the direction's complete quotient height |
| H1 makes every odd-run entry deep | False; the burst has shallow-entry proportion tending to one | Group complete pd gaps; this repair gives L3195 |
| The slow formal word could be an integer example | False by L3196 | Remaining fast/general H1 family |
| Simple pole or strict radius surplus is automatic | Unproved at the critical boundary | Additional arithmetic saving, specified in [limits](limits.md) |
| One-anchor CRT or leading-digit delay adds an H1 obstruction | False as a claimed new restriction | A genuinely additional multi-anchor relation is not supplied |
| Cofinal unbounded root-excluded gain | Open | Primitive height and selection under persistent actual-root capture |

## Controls and evidence

The discount is multiplier-specific: $(3/2)^{3/2}<2$, whereas
$(5/2)^{3/2}>2$. The minus map has a negative offset in $y=x-1$.
The control cycles repeat endpoints and have bounded depths. Keep the
seed-seven root $\Delta(s)=9(s-7)/4096$, and keep $Y=3M+1$ before
the full gcd in the five-map. No external theorem is presumed.

The [evidence account](evidence/_index.md) states complete coverage,
including the reused full polygon certificates. Its entry point
reconstructs all new inputs and runs those certificates afresh. These
finite checks do not establish the open cofinal supplier.
