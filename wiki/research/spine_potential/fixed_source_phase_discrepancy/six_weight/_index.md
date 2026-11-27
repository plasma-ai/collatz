---
name: research/spine_potential/fixed_source_phase_discrepancy/six_weight
desc: "Six-weight endpoint hinges retain ordered phases and ordinary-source matching; every horizon is paid through scale 64, while the growing-scale head bound is open."
tags: []
sources: []
created: 2026-10-28T04:29:02Z
updated: 2026-10-28T06:52:04Z
---

# research/spine_potential/fixed_source_phase_discrepancy/six_weight

[[research/spine_potential/fixed_source_phase_discrepancy/_index|..]]

[[research/spine_potential/fixed_source_phase_discrepancy/six_weight/evidence/_index|evidence/]]: Exact reconstruction of six-weight windows, formal phase counterexamples, matching ranks and integer head-cut certificates.

[[research/spine_potential/fixed_source_phase_discrepancy/six_weight/ordered_matching|ordered_matching]]: Full suffix multiplicities and preceding ordinary-source slots yield exact ordered and height-compatible rank payments; their uniform window budgets remain open.

[[research/spine_potential/fixed_source_phase_discrepancy/six_weight/phase_formula|phase_formula]]: An exact Bernoulli phase expansion and parity update retain the positive zero lift, ordered first moment and both child cuts.

[[research/spine_potential/fixed_source_phase_discrepancy/six_weight/source_payment/_index|source_payment/]]: Explicit ordinary-source prices and certified bounded scale sectors leave the ordered payment at growing scale open.

[[research/spine_potential/fixed_source_phase_discrepancy/six_weight/source_tail|source_tail]]: A uniform ordinary-source tail bound proves the first-bit class and reduces larger windows to a cubic source head with exact finite cut certificates.

[[research/spine_potential/fixed_source_phase_discrepancy/six_weight/strength|strength]]: The six-weight bound has a conditional no-divergence consumer; a pointwise finite realizer envelope alone is vacuous without local boundedness.

[[research/spine_potential/fixed_source_phase_discrepancy/six_weight/summary_failures|summary_failures]]: Exact norm and cone failures distinguish missing ordered source information from counterexamples to the actual six-weight window conjecture.

***

The target is [[theory/spine_potential/L529_no_divergent_orbit/_index|no divergent positive shortcut Collatz orbit]]. Write
$T(x)=x/2$ for even $x$ and $T(x)=(3x+1)/2$ for odd $x$.
For one ordinary integer $m\ge1$, let $o_n(m)$ count its odd inputs and put

$$
x_n=T^n(m),\qquad \lambda_n=\frac{3^{o_n}}{2^n},\qquad
\theta_n=\frac{x_n}{\lambda_n}
=m+\sum_{\substack{u<n\\x_u\text{ odd}}}\frac1{3\lambda_u}.
$$

All horizons use this same source. In particular $\theta_n\ge m$ and
$\theta_n$ is nondecreasing. Define the finite positive-source hinge

$$
K_n(R)=\sum_{m\ge1}6^{o_n(m)}(R-T^n(m))_+.
$$

For $n\ge1$, $0\le h\le n$, $U=3^h/2^n>1$, set
$j=\lceil\log_2 U\rceil$ and $R=jU$. The open statement is

$$
K_n(R)<\tfrac12 R6^h. \tag{S6}
$$

This is [[theory/models_computation/pair_trace/L7789_six_weight_window/_index|L7789]].
A window is finite since $T^n(m)\ge m/2^n$. Its exact source phases,
including the positive zero lift, are preserved by
[[theory/models_computation/pair_trace/L7786_six_weight_phase_identity/_index|L7786]].
The source-tail estimate and all windows with $j=1$ are
[[theory/models_computation/pair_trace/L7787_six_weight_source_tail/_index|proved at author standing]].
The [[theory/models_computation/pair_trace/L7794_six_weight_bounded_scale/_index|certified sector theorem]]
proves every horizon with $j\le64$. S6 remains open for $j\ge65$.

## Complete conditional argument

1. Prove S6. **[GAP 1]** The exact signed phase identity is available, but
   its initial-window error has no all-depth bound.
2. In the window with $h=o_n(m)$, this one source contributes
   $(1-\theta_n/j)_+$ after normalization by $R6^h$. Thus S6 forces
   $\theta_n>j/2$ whenever $\lambda_n>1$, and consequently
   $\lambda_n\le4^{\theta_n}$ for every source.
3. At exponent $s=1/4$,
   $\lambda_n^s e^{-\theta_n}\le e^{-\theta_n/2}\le e^{-m/2}$.
   Hence the original-source sum
   $E_n(1)=\sum_{m\ge1}\lambda_n(m)^{1/4}e^{-\theta_n(m)}$
   is at most $(e^{1/2}-1)^{-1}$, uniformly in $n$.
4. At the recorded author standing of
   [[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000]],
   a divergent integer orbit has bounded $\theta_n$ and
   $\lambda_n\to\infty$. Its own term would make $E_n(1)\to\infty$,
   contradicting step 3. This conditional consumer proves L529 if S6 is supplied.
5. The qualified
   [[theory/models_computation/pair_trace/L6001_coefficient_stopping_divergence_bridge/_index|coefficient-stopping bridge]]
   and [[theory/models_computation/pair_trace/L7501_split_supplier_equivalence/_index|homogeneous consumer]]
   retain the original fixed $I_N$ endpoints, $Np_H-\mu_0$, killing,
   unequal selected cuts and terminal payments. The new sufficient estimate
   does not remove any of those terms.

The first implication is sufficient, with no converse to S6 established.
The weaker uniform $o(j^{\log_3 6})$ bound is
[[theory/models_computation/pair_trace/L7791_six_weight_rate_equivalence/_index|equivalent to no divergence at L6000]],
but this strength classification does not exclude an ordered arithmetic proof.
No strictly weaker keystone or independent verification is claimed.
The exact strength qualifications are in
[[research/spine_potential/fixed_source_phase_discrepancy/six_weight/strength|the consumer and pointwise-bound analysis]].

## Ordered arithmetic repair

The [[research/spine_potential/fixed_source_phase_discrepancy/six_weight/ordered_matching|ordered matching construction]]
uses full suffix multiplicities and slots belonging to the preceding
prefix of each actual source. It preserves odd count, source order and
positive carry together. Its exact rank and weighted payment formula is
[[theory/models_computation/pair_trace/L7788_height_compatible_matching/_index|L7788]].
This replaces an unordered energy estimate by an explicit subtraction
of the source deficit at every benefit level.

**[GAP 2, sufficient repair of GAP 1]** Bound this payment uniformly in
horizon. The [[research/spine_potential/fixed_source_phase_discrepancy/six_weight/source_tail|source-tail reduction]]
shrinks the needed matching to the fixed sources $m\le j^3$ and pays every
larger source by $(5/16)j^{-1/5}$. For preceding depths $n\ge10$ the head
lies in the first source period for every child window. Small depths
are checked exactly. The explicit
[[theory/models_computation/pair_trace/L7792_ordered_source_slot_price/_index|source-slot upper price]]
is paid at every horizon for $j\le32$. The actual windows are also paid
for $33\le j\le64$, so a sufficient induction needs the head estimate
only for $j\ge65$. That growing-scale payment remains open.

The next mathematical move is a bound for the adjacent-height cut
recursion on these source heads, or an analytic bound for its explicit
source-slot majorant, at growing scale. The
[[research/spine_potential/fixed_source_phase_discrepancy/six_weight/source_payment/_index|source-payment argument]]
retains the certified sectors, bounded-sector time budgets and precise
failures of scalar or frozen-head extrapolation. The original integer
sources remain fixed while the horizon varies.

## Failures and evidence

The [[research/spine_potential/fixed_source_phase_discrepancy/six_weight/summary_failures|failure analysis]]
records the false bulk sign, absolute phase estimator, four-weight
smoothing, summary cones and unrestricted capacity payment. The strongest
retained summary-cone counterexample is
[[theory/models_computation/pair_trace/L7790_six_weight_summary_propagation/_index|L7790]],
which preserves full source packing and six-step suffix multiplicities.
It is a formal phase profile, not an actual integer counterexample to S6.
The full preceding source matching is additional structure.

The [[research/spine_potential/fixed_source_phase_discrepancy/six_weight/evidence/_index|evidence entry point]]
reconstructs every stated finite domain and checks the saved integer
profiles and cut certificates without a solver. All S6 windows through
$n=22$ pass; the largest normalized value is $47/162$ at $(n,h)=(2,2)$.
That finite statement does not extend to arbitrary depth.
The minus cycle $5,7,10$ defeats the necessary half-bit conclusion;
for $5x+1$ the normalized fair bulk fails to decay. No divergent
five-map orbit is assumed.
