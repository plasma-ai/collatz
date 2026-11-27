---
name: research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/source_phase_filters
title: "Source-phase filters and the open coherent Gram bound"
desc: "A positive variational budget and full nonlinear window identity reduce the actual-source supplier to a specified inverse Gram bound, with exact controls and scoped failures."
tags: []
sources: []
created: 2026-10-27T11:47:25Z
updated: 2026-10-27T14:29:14Z
---

# Source-phase filters and the open coherent Gram bound

The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/_index|retained phase-bank construction]]
keeps spatial groups and lag cutoffs across windows and formulates the
weaker total-scale supplier L4817. It preserves the positive budget below
while avoiding two collapsed-direction failures on the ordinary cycle.
The pointwise full-coherent supplier L4812 remains open at its stated scope.

The target is L528, through bounded logarithmic mass along unbounded cuts
of one positive integer H2(V) history. The construction below gives an
explicit finite mixed estimate, a signed window identity, and a uniform
proof on all bounded controls. Its arithmetic estimate for an unknown
H2(V) source remains open. Every established proposition here retains
author standing; no target proof or refutation is claimed.

## The entire argument and its open link

Fix one n>0 and x_t=T^t(n) for all N, with the positive shortcut 3x+1 map.
Set d_t=v2(x_t+1). A full pd time k satisfies

$$
d_{k+h}\le d_k+\lfloor 2h/3\rfloor\qquad(h\ge0).
$$

H2(V) means cofinally many such k have d_k<=V. All circle measures below
are normalized. Put

$$
F_N(s,u)=\sum_{t<N}s^t u^{x_t},\qquad
M_N=\int_{\mathbb T^2}\log(1+|F_N|^2).
$$

1. **Held.** Retain one original source and every exact successor,
   prefix and terminal. With the coefficientwise shortcut operator L,
   s L F_N=F_N+s^N u^(x_N)-u^n. The literal parity split is
   F_N=E_N(s,u^2)+u O_N(s,u^2), whereas
   L F_N=E_N(s,u)+u^2 O_N(s,u^3). Both samplings belong to this same graph.
2. **Held.** Attach the deterministic source phase
   A_(N,t)=2^(N-t)3^o_t, P_N=sum_(t<N)s^t u^x_t v^A_(N,t), where o_t
   counts earlier odd steps. Let W_N be its logarithmic torus mean and
   C_N=W_N-M_N. Specialization v=1 is exactly F_N. The lift keeps both
   endpoints and covers its earlier v coordinate when N increases.
   Its mass satisfies W_N/log N tending to one, but no additive asymptotic
   is needed below. C_N remains signed.
3. **Held.** For lambda>0 and any trigonometric q define
   Lambda_N,lambda(q)=||1-q||^2+lambda||F_N q||^2. This is an upper bound
   for kappa_N(lambda)=integral lambda|F_N|^2/(1+lambda|F_N|^2), with its
   exact nonnegative square error. Since the lift exponents are distinct,
   the same v-independent trial has reference cost
   ||1-q||^2+lambda N||q||^2. The entire signed source correction to that
   cost is lambda(N||q||^2-||F_N q||^2). No optimal lifted resolvent is
   identified with that reference trial.
4. **Held.** At lambda_r=4^(-r), choose the explicit coherent filter below.
   Its minimum cost b_N,r is an inverse Gram entry, and its exact window
   identity retains the curvature square. For any finite J,
   M_N<=log(4) sum_(r<J)b_N,r+N4^(-J). The last term pays the missing
   regularization scales.
5. **[GAP 1].** Prove that for this same original H2(V) source there are
   C(n,V)<infinity and unbounded cuts N_j with b_(N_j,r)<=C(n,V)2^(-r)
   simultaneously for all r>=0. The exact equivalent inverse-block bound
   is displayed below. No generic source average, seed-uniform constant,
   or favorable local sign is assumed.
6. **Conditional on GAP 1.** Sum min(1,C(n,V)2^(-r)) to obtain bounded
   M_(N_j). L4405, using L4404, then forces boundedness and rules out the
   divergent H2(V) source. These consumers remain tier 0 with a focused
   refutation-failed, ungraded examination; no standing is strengthened.

The consumers are
[[theory/g2_divergence/L4405_orbit_hardy_interpolation_criterion/_index|L4405's bounded-mass criterion]]
and its input
[[theory/g2_divergence/L4404_integer_hardy_quotient_rationality/_index|L4404's integer Hardy quotient theorem]].
Their integrality requirement applies to the original polynomial sequence.
The trigonometric q above bounds a real integral; it is not substituted for
the analytic multiplier in those consumers.

The construction and all the stated endpoints are proved in
[[theory/g2_divergence/L4805_deterministic_source_phase_lift/_index|L4805]]
and
[[theory/g2_divergence/L4807_positive_mixed_filter_budget/_index|L4807]].
The two-component root-cycle identity in
[[theory/g2_divergence/L4803_source_preserving_mixed_channel_identity/_index|L4803 explains why discarding an original parity component loses energy]].
Here ||F_N q||^2 retains both parity energies and their cross term.
Multiplication also retains the exact commutator identity

$$
(1-sL)(qF_N)=q(u^n-s^Nu^{x_N})-s[L,M_q]F_N.
$$

Neither the terminal term nor the commutator is assumed to vanish.

## The specified arithmetic estimate

Fix V and write

$$
H_{N,r}=\min\{N-1,\max\{\lceil\log_2(N+1)\rceil,2^r\}\}.
$$

For 1<=h<=H_(N,r), include (h,delta) when
x_(t+h)-x_t=delta at at least two starts t<N-h which are **full** pd times
of depth at most V. Let S_(N,r) contain these frequencies, their negatives
and (0,0). The full infinite-tail condition is part of the definition;
a guessed finite horizon cannot replace it. The sets are nested in N for
fixed r. Define the original graph autocorrelation

$$
a_N(h,\delta)=\#\{(i,j):0\le i,j<N,\ (j-i,x_j-x_i)=(h,\delta)\}.
$$

It uses all pairs, even though the trial support is selected at shallow
starts. For alpha,beta in S_(N,r), put

$$
G_{N,r}(\alpha,\beta)=1_{\alpha=\beta}+4^{-r}a_N(\alpha-\beta),\quad
q_{N,r}=G_{N,r}^{-1}e_0,\quad b_{N,r}=1-(G_{N,r}^{-1})_{00}.
$$

The vector q denotes the coefficients of the trial polynomial. G>=I, so
these rational expressions are defined. This is a construction from exact
source data, not a postulated corrector with a hidden sign.

Partition the zero-frequency row from the rest, write lambda=4^(-r), and
let v be the unscaled off-diagonal correlation vector and D the remaining
positive block. The Schur complement is

$$
\mathcal S=1+\lambda N-\lambda^2v^T D^{-1}v,\qquad b=1-\mathcal S^{-1}.
$$

For epsilon=C(n,V)2^(-r)<1, GAP 1 is exactly

$$
\boxed{\lambda^2v^T D^{-1}v\ \ge\ \lambda N-
\frac{\varepsilon}{1-\varepsilon}}.\tag{1}
$$

When D is empty its quadratic term is zero. At epsilon>=1 the cost bound
is automatic. The open proposition is
[[theory/g2_divergence/L4812_coherent_source_schur_bound/_index|L4812]].
Its truth on the actual H2 class is equivalent to L528 relative to the
retained consumer: the estimate supplies bounded mass, and conversely
[[theory/g2_divergence/L4808_periodic_coherent_filter_bound/_index|L4808 proves it on every bounded history]],
with C=K+2p+1 for preperiod K and period p. No strictly weaker keystone is
claimed and no referee has confirmed such a classification.

For fixed r and A<B put H=F_B-F_A and embed q_A in S_B. The exact finite
amortization is

$$
b_B-b_A=\lambda\left(\|Hq_A\|^2+
2\operatorname{Re}\int F_A\overline H|q_A|^2\right)
-\|q_A-q_B\|_{G_B}^2.\tag{2}
$$

The last square is retained with its minus sign. The tangent part itself
splits into lambda(B-A)||q_A||^2 and the remaining signed source term.
Every time and spatial phase is present. Equation (2) telescopes at fixed
r; changing the cutoff J adds scale rows which must also be paid.
An upper-bound error U_N-M_N is nonnegative but not known to be monotone.
For a valid finite mass comparison use a certified lower bound L_A<=M_A:

$$
(W_B-W_A)-(C_B-C_A)=M_B-M_A\le U_{B,J}-L_A.\tag{3}
$$

This pays both components of the source-phase debt before telescoping.

## Counterexamples and tested repairs

The exact all-interval certificate in
[[theory/g2_divergence/L4806_signed_source_phase_reversal/_index|L4806]]
gives C_7(lambda)<C_4(lambda)<0<C_8(lambda), for every 0<lambda<=1,
on the complete source 18. All these are full pd cuts of depth at most
two. At cut 5 the first new odd resonance also makes C_5-C_4 negative
near zero. Hence neither positivity nor repayment at every next shallow
window is available. The larger block repays the negative correction,
but its mass still grows: M_8-M_4>0.447 is certified. The repair must pay
the entire mass, not just the signed correction's first loss.

[[theory/g2_divergence/L4809_fixed_radial_filter_failure/_index|L4809 refutes fixed radial moment order as a uniform implementation]]
on the cycle 1,2. The exact finite moment method remains valid at each N;
its best fixed-degree resolvent lower bound tends to zero despite a
uniform positive true resolvent. Growing order is not excluded.

[[theory/g2_divergence/L4810_narrow_time_filter_barrier/_index|L4810 rules out time widths with 2^H/N tending to zero on distinct histories]],
even when spatial coefficients are arbitrary measurable functions.
Within a parity word a fixed-lag difference is injective in the starting
state, giving an upper collision bound. The candidate here uses growing
spans on both sides of zero and lies outside that restricted class.

The relaxed estimate without the successor equation fails for
x_t=4(t+5)^2+1. Every lag difference equals 8ht+4h^2+40h and is strictly
increasing in t, so S={0} and b=N lambda/(1+N lambda). At N=4^r this
requires C>=sqrt(N)/2. The tape has shallow depth and the height margin,
but fails the literal first successor. Complete powers of two have the
same behavior during their halving prefixes; choosing source 2^N proves
that C cannot be uniform over seeds. The fixed-source assertion survives.
The sources (4^j-1)/3 have a first odd step followed by halving; its odd
lag differences cannot equal the later even ones in those prefixes.

[[theory/g2_divergence/L4811_generic_dyadic_source_barrier/_index|L4811 supplies a repaired generic dyadic countermodel]],
using literal depth cylinders rather than identifying depth with an odd run
for signed three or five. It has H2(0) and growing primitive-grid mass
almost surely, but every fixed ordinary source has measure zero. Requiring
u^n at every grid fixes the 2-adic source to n; bounded compatible least
representatives stabilize to ordinary integers. A sequence of completed
seeds or changing grid representatives cannot replace one polynomial history.
Thus this barrier tests discarded source information, not equation (1).

The periodic repair uses q_L=1-(1+s^p+...+s^(pL))/(L+1), with
L=floor(2^r/p), when the full period support is present. Its actual finite
cycle product contains 1-s^(pm), so every endpoint is retained. L4808
proves b_N,r<=(K+2p+1)2^(-r) for every N,r on each bounded H2(V) history.
This covers arbitrary transients as well as signed positive cycles and
quinary positive cycles. Using K,p for an unknown source would be circular.

## Certified finite tests

The shared evidence uses exact rational minimizers to check (2) on
full-pd depth-at-most-two windows 4 to 8, 8 to 16 and 16 to 32 for sources
1 and 16, and 64 to 70 and 70 to 128 for source 27, at r=0,2,4.
Individual increments are positive at r=0 on source 1 from 8 to 16,
source 16 from 4 to 8, and source 27 from 70 to 128. Local monotonicity
is false on the intended domain. Each separate energy, cross term,
reference term and curvature is reconstructed in rationals.

For broader finite bounds, at most 150 positive repeated shallow-lag
frequencies propose a trial. Floating Cholesky only proposes coefficients;
rounding them to denominator 2^40 and recomputing their complete quadratic
cost in rationals proves the bound. This capped proposal is a subspace,
not the uncapped nested support in (1) and (2). The latter is used for
the exact window identities. Full pd is checked by periodic completion
with V=6 for every completed source. The finite quinary and non-orbit
controls instead use all starts and carry no H2 assertion.

With J=ceil(log_2 N), the bound U=log(4) sum_(r<J)Lambda+N4^(-J) is
certified by exact costs and a ball enclosure of log(4). Each number in
the following table is a strict upper bound on the computed U and hence
on M_N; these are not estimates of M_N itself or claims of uniformity.

| source/control | bound at N=64 | bound at N=256 |
| --- | ---: | ---: |
| 1 | 2.183410 | 2.236835 |
| 16 | 2.954370 | 3.004635 |
| 18 | 3.815343 | 3.884205 |
| 27 | 4.845931 | 5.210897 |
| (4^8-1)/3 | 3.921701 | 3.988346 |
| 2^14 | 3.821119 | 3.884686 |
| signed cycle at 5 | 2.634673 | 2.672109 |
| quinary cycle at 13 | 3.386255 | 3.676449 |
| finite quinary source 7 | 4.846329 | 6.236838 |
| quadratic non-orbit | 4.846329 | 6.236838 |
| doubling non-orbit | 4.846329 | 6.236838 |
| retained L4901 width-one marking | 3.364498 | 4.413590 |

Moment-Radau lower bounds at A=4 combined with these full upper bounds
at B=256 certify that the right side of (3) is less than 1.039448,
1.632255 and 3.838362 for sources 1,16,27 respectively. No negative
mass increment is inferred. The periodic polynomial test covers eight
completed sources at N=16,64,256 and r=0,...,8, including every terminal
factor and support membership at two full shallow starts.

## The missing arithmetic input

Equation (1) requires a lower bound for a joint inverse-matrix expression.
Fixed-word injectivity gives upper collision bounds instead. Full pd removes
individual future residues but has not supplied this lower bound across
different words and growing lags. On source 27 the short-span support is
empty at N=64 and gains little when the cross-word collisions enter.
Increasing the span and retaining the whole curvature square are tested
repairs, not a proof of the missing uniform charge.

The ternary quadrature factor 3/4 versus the quinary factor 5/4, and the
finite pd height margin 27/32 versus 125/32, remain arithmetic distinctions.
None has yet been converted into the gain in (1). The matrix identities,
periodic filters and lag upper bounds also hold for signed three and five;
they therefore cannot alone be called a ternary supplier. Signed positive
cycles must remain permitted.

The next concrete step is to use the integer affine-word equations for
equal lag differences to bound the full Schur term across the growing
support, with all shallow restrictions and both endpoints. Test a proposed
finite charge by the exact Gram computation before summing (2). A successful
bound must control the simultaneous original-source correlations, not just
their number or each branch separately. No external analytic input is
needed to formulate that attempt. The estimate is unknown, not refuted by
any retained actual source; the scoped failures above do not close it.
