---
name: research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement
desc: "The constant-height sum-fold complement: exact source normalization, conditional height descent, and the remaining forcing-one divisibility problem."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T15:20:05Z
---

# research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/_index|..]]

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/controls|controls]]: Exact rational and general-forcing controls isolate the missing integer input, including a succinct full-phase word and an exceptional-position repair test.

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/coupled_blocks/_index|coupled_blocks/]]: Coupled changes of a constant-height sum loop: exact conductor identities, completed family exclusions, and the missing source theorem.

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/evidence/_index|evidence/]]: Exact source, height, phase-bound and graph checks, with a separate bounded-arithmetic census and explicit limits on each computational conclusion.

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/_index|full_return/]]: The full-return sum-integrality gap after strengthening the ordinary grid, testing graph ceilings, and locating the first large reversal.

***

The target is to exclude a nontrivial positive integer $3x+1$ cycle of
globally least primitive odd period $2t$, with total exponent $2a$,
constant absolute half-height $H\ge21$, and

$$
D=2^a-3^t>0,\quad M=2^a+3^t,\quad
\gcd(2^H+1,D)>1,\quad \gcd(2^H-1,M)>3.
$$

This target remains open. Its strength relative to a whole cycle-exclusion
pillar has no independent ruling. The results here supply only this
constant-height mechanism; they give no coverage of other height profiles
or of the other gcd cells in the
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/_index|surrounding reconstruction sketch]].

## The argument and its exact remaining link

1. Encode the same rational source at every phase by a positive half word
   $\alpha$ and an odd number $r$ of reversal positions. Reversal letters
   exceed $H$. The literal source word uses $\alpha\pm H$ at these
   positions. Both conductors and all inverse phases are retained.
2. [[theory/g0_cycles/L1071_constant_magnitude_half_sum_fold/_index|The coprime half-sum fold]]
   excludes the sum-coprime cell for globally least nontrivial period.
   [[theory/g0_cycles/L1084_constant_height_small_return_exclusion/_index|The small-return theorem]]
   forces a large positive reversal output. Neither result covers the
   target's remaining large-output noncoprime case by itself.
3. [[theory/g0_cycles/L2005_constant_height_normalized_return_ring/_index|The normalized return ring]]
   replaces separate conductor tests by one exact integer-source criterion.
   Its inverse congruences are automatic, not an extra gap. All normalized
   returns have the original source's reduced denominator.
4. [[theory/g0_cycles/L2000_constant_height_single_reversal_exclusion/_index|A joint numerator argument excludes one reversal]]
   at every height.
   [[theory/g0_cycles/L2004_constant_height_seventeen_reversal_exclusion/_index|The phase bound excludes every odd count at most seventeen]]
   for $H\ge35$, using a complete rational finite check and an analytic
   tail. [[theory/g0_cycles/L2007_reduced_twisted_graph_height_exclusion/_index|Reduced conductor graphs exclude heights 35, 39 and 43]]
   at every period.
   [[theory/g0_cycles/L2001_constant_height_residual_census/_index|The bounded-arithmetic census excludes heights 21--30, 32--34 and 36]].
   [[theory/g0_cycles/L2002_height_31_walk_classification/_index|The height-31 classification forces the sum-conductor gcd to be one]].
5. [[theory/g0_cycles/L2006_constant_height_fiber_order/_index|The exact height fiber]]
   supplies a literal lower-height source precisely when
   $2^h=2^H\pmod\delta$. It preserves primitive period at $h>0$ and
   decreases the original maximum. A minimum-maximum representative in
   the closed least-period constant-height class must therefore have
   $\operatorname{ord}_\delta(2)=2H$.
6. [[theory/g0_cycles/L2008_constant_height_normal_one_exclusion/_index|The all-normal-one theorem]]
   excludes every odd-reversal word whose nonreversal letters are one,
   without a height, reversal-count or profile bound.
   [[theory/g0_cycles/L2011_sum_grid_block_obstruction/_index|The sum-grid theorem]]
   also excludes every distribution of 37 extra divisions on the explicit
   height-37 mechanical skeleton, including divisions at normal letters.
   [[theory/g0_cycles/L2012_closed_twisted_loop_surgery/_index|Exact cut and paired-exchange identities]]
   give complete conductor tests for operations that change the sum loop.
7. **[GAP]** Exclude an integral normalized return with nonunit normal
   letters in the remaining unbounded-count family, or supply a useful
   operation satisfying those complete tests and decreasing the original
   rank. Neither a uniform normal-defect theorem nor the required source
   structure is proved here. At odd prime height, a nontrivial sum
   denominator has order $2H$ automatically; keeping the same sum loop
   cannot lower height.

Every numbered deduction except the marked link has a stated author-level
argument or a cited premise. These are not independently verified new
solutions. The reduction in step 5 needs minimum-maximum representative
selection within the closed class: a smaller maximum does not contradict
least period alone. The height range below 21 is covered by
[[theory/g0_cycles/L1082_constant_magnitude_twisted_graph_exclusion/_index|the held small-height exclusion]].
Combining L2007, L2001 and L2002 leaves $H\ge37$, $H\ne39,43$; L2004 then
leaves $r\ge19$. The census's replay checks every arithmetic bound;
the exploratory fixed-width output is not its warrant.

The
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/_index|full-return sum analysis]]
strengthens the ordinary grid while exhibiting an unbounded local H37
family with both actual coordinate denominators. Its first-large-event
criterion excludes actual difference denominators at most 100000 in
the residual. The remaining gap is global sum integrality at unbounded
return length, including normal-cycle delays, or a complete source
operation with rank descent. Neither a local phase bound nor finite
graph structure supplies that implication.

## The full-source coordinate

Put $B=2^H$, $C=B^2-1$, $g_D=\gcd(B+1,D)$,
$g_M=\gcd(B-1,M)$, $G=g_Dg_M$, and $F=C/G$.
The oriented paired values satisfy $\sigma<l<B^2\sigma$ and

$$
z=\frac{l+B\sigma}{B+1},\qquad
w=\frac{l-B\sigma}{B-1},\qquad
u=\frac{z+w}{2}>0,\qquad v=\frac{z-w}{2}>0.
$$

Normal steps send $2^\alpha(u',v')=(3u,3v+1)$; reversals swap the two
outputs. For a run of length $q_k$, total $A_k$ and numerator $R_k$,
put $E_k=A_k-H$. L2005 proves

$$
c_k=\frac{l_k-\sigma_k}{F2^{E_k}},\qquad
2^{A_k+A_{k+1}}c_{k+1}
=3^{q_{k-1}+q_k}c_{k-1}+GR_k.                                 \tag{1}
$$

The original source is ordinary integral if and only if one $c_k$ is.
Then all $c_k$ are positive odd integers prime to three, and all inverse
phases are positive odd integers. This is stronger than a local lift or
separate tests modulo $D$ and $M$, but it is a reformulation of the
family's integrality problem, not an exclusion. The normalization is
exactly $F=(B^2-1)/(g_Dg_M)$; it must not be applied twice.

The height-order obstruction is intrinsic to the sum coordinate. The
common denominator $\delta$ of $u,v$ divides $G$, while the sum loop's
denominator is $\delta_D=\gcd(\delta,B+1)$. At an odd prime height and
$\delta_D>1$, any other integer lift of this exact sum loop must have
$\delta_D\mid2^h+1$, hence $h=H\pmod{2H}$. A new reversal pattern
with unchanged $z$ cannot supply the missing descent.

## Why the phase repair stops

Write $\kappa=a/t$, $\Lambda=2^a/3^t$ and let $d_k$ be the depth of the
periodic exponent profile at a run start.
[[theory/g0_cycles/L2003_constant_height_phase_bounds/_index|L2003's full phase theorem]] proves

$$
E_k<d_k+H+\Omega_F,\qquad
\Omega_F=\log_2\left((1+2^{-H})\frac t3
\frac{\Lambda}{\Lambda-1}\right)-\log_2 F,
$$

and, for $\kappa<2$,

$$
\gamma_F=(\kappa-1)\Omega_F-(2-\kappa)H>0,
\qquad
a<\frac{\gamma_F}{\kappa-1}
\left(\sum_{j=1}^{r}\kappa^j-r\right)+r(2H+\Omega_F).           \tag{2}
$$

The small candidate $(t,a,H)=(14271,22619,35)$ has $G=1333$,
$F=885665131821013731>2^{59}$ and $\Omega<26$, so $\Omega_F<0$ already
contradicts the first inequality. At $(15601,24727,38)$ the difference
gcd is 1, outside the target. These tests do not generalize to all periods:
the exact scalar tuple

$$
H=37,\quad r=201,\quad
t=7715031296794775362837601688,\quad
a=12228035297309831655814100160
$$

has $g_D=45812984491$, $g_M=616318177$, $F=669$, and
$0.034<a-t\log_2 3<0.035$. Rational intervals prove $\Omega>95$,
$\gamma_F>33$, both inequalities (2), and $a\ge t+rH$.
This is only an arithmetic parameter witness; it supplies no source word
and no $M$-integral walk.

The stronger
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/controls|full-phase rational control]]
does specify a primitive word and every inverse phase. It passes both gcd
guards, all $c_k>1$, and every source phase greater than one. It fails
$M$-integrality explicitly modulo 17. Thus real phase bounds alone cannot
exclude all positive rational sources. The sharper assertion restricted
to $M$-integral residual words is still unproved and unrefuted: no such
witness is supplied here. In particular the
[[theory/g0_cycles/L1083_uniform_constant_height_plus_exclusion/_index|height-31 difference-only control]]
has $g_D=1$ and cannot stand in for the required noncoprime first test.
For that specific control, $g_M=B-1$ and the single-run numerator is
$R=M/(B-1)$, so its normalized quotient is $c_0=GR/(DM)=1/D<1$.
It fails the integer-source lower bound without expanding its enormous
source integers.

## Repairs tested and what would reopen them

| Proposed link | Exact failure | Input needed to repair it |
| --- | --- | --- |
| Integral return requires an extra inverse-$G$ congruence | False as an independent gap; odd closure forces that congruence | Use (1) directly |
| Both gcd guards plus the scalar envelopes are empty | False for the explicit height-37 parameter tuple | A constraint using the actual word or source integrality |
| Real lower phase bounds exclude the residual source | False on the relaxed rational domain; the full-phase control fails $M$-integrality | A genuine $M$-integral word test or a forcing-one numerator theorem |
| Delete two locally matching runs | General-forcing control has nonintegral shortened source | An identity preserving the new full conductor |
| Drop the profile's multiplicity factor | Balanced primitive controls have $\Phi_{\max}>r/9$ | A restriction using ordinary integrality |
| Lower height in the same sum loop | Prime-height order $2H$ forbids it | Change the sum loop, or exclude its denominator arithmetically |
| Move one exceptional exponent to repair divisibility | None of the first 64 positions passes all tested $M$ factors | Coupled changes with a full numerator/divisor identity |

The
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/coupled_blocks/_index|coupled-block argument]]
retains the full affine numerator changes and the exact results of changing
two or more exceptional positions. Its three-prime repairs can coexist;
they fail further factors. More strongly, L2008 excludes every
reversal-only allocation, while L2011 excludes all 37-extra allocations
on the same mechanical skeleton, including at normal positions. These
are complete family obstructions, not conclusions from finite-prime
failure frequencies.

Closed twisted-loop exchanges and cuts provide a genuinely changed
operation. Their ordinary-integrality criteria are exact, and a paired
exchange can preserve every phase and descend at nonunit forcing.
The remaining input is a forcing-one theorem supplying the required
subloops and divisibility, or controlling normal defects sufficiently
for seed descent or the sum-grid count. The unrestricted signed arc
bound is refuted by L2009; only L2010's repaired nonzero-difference
version is used. The general-forcing controls refute automatic
transport, not the scoped target.

## Source interfaces and controls

[[../library/lagarias_1990_rational_cycles/_index|Lagarias's rational-cycle framework]]
provides context for the distinction between rational sources and integer
sources. Section 3.2, Theorem 3.2, does not prohibit the cancellations
needed in (1); it is not used as an exclusion premise.
[[../library/simons_2005_no_two_cycles/_index|Simons's block-count argument]]
provides comparison for the loss as the number of blocks grows, not a
theorem that all unbounded-count methods fail. Its Remarks 1--3 do not
supply the missing normalized numerator implication.

All quantitative uses of a published logarithmic bound pass through L328
with its recorded qualification. No unrefereed theorem is silently used.
The controls page records the required $3x-1$, negative $3x+1$, $5x+1$,
local lift, and positive forcing-59 tests, with their failed hypotheses.

The unresolved issue concerns one positive ordinary integer source.
Positivity of $u,v$ and the real inequalities also hold for many rational
sources. Only the exact denominator criterion, integer lower bounds,
and the well-founded rank on ordinary integer maxima use the additional
arithmetic information that the target requires.
