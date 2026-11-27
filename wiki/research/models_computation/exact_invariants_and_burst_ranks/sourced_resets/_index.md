---
name: research/models_computation/exact_invariants_and_burst_ranks/sourced_resets
title: "Source-dependent accounting across burst resets"
desc: "A bounded transient-block Green flow, failed joint-valuation repairs, and the unresolved survival estimate for exact reset transport."
tags: []
sources: []
created: 2026-10-26T09:44:12Z
updated: 2026-10-26T10:00:14Z
---

# Source-dependent accounting across burst resets

[[research/models_computation/exact_invariants_and_burst_ranks/_index|..]]

[[research/models_computation/exact_invariants_and_burst_ranks/sourced_resets/evidence/_index|evidence/]]: Exact residence, complete-path decomposition, CRT reset and control tests, with a proved bound on omitted local occupation.

***

The target is convergence of every positive integer. The
[[research/models_computation/exact_invariants_and_burst_ranks/sourced_transport|sourced-transport sketch]]
would prove it by constructing a positive occupation flow with finite
superlevel sets. The operation here removes two classes of explicitly
finite consecutive paths before attacking the remaining transport.
It supplies a local bound, but its proposed valuation correction across
the intervening edges fails. All results are author-recorded.

## Whole argument and the remaining estimate

Use the exact quotient Q and the source a(j,v)=2^(-j)v^(-2), with
o=(1,1) absorbed. Let L be incoming Q transport. Split L=K+R,
where K keeps:

- edges from the layer j=1 back into that same nonroot layer;
- edges (j,v)->(j,u), j>=2, with 2^(j+1)u=3^j v+1.

R keeps every other surviving edge. Call these omitted edges resets.
They retain their full original mass; they are not an absorbing boundary.

[[theory/models_computation/L5114_transient_burst_block_occupation/_index|L5114]]
proves that each K path is finite and that

\[
 G=\sum_{t\ge0}K^t,\qquad \|Ga\|_2\le8.                   \tag{1}
\]

For a single source atom, RG follows its whole K path, then the unique
reset edge if there is one. It gives either one atom at the next block
start or zero when the actual path reaches o. Thus RG is the incoming
transport of a well-defined partial deterministic map F. It is an ell1
contraction even though G need not be bounded on all ell1 or ell2.

Every original finite path has a unique decomposition into K blocks and
reset edges. Tonelli therefore gives the exact nonnegative identity

\[
 W=\sum_{t\ge0}L^t a
   =\sum_{m\ge0}G(RG)^m a.                               \tag{2}
\]

All intersections, unequal-time visits and original atoms remain in
(2). Repeated visits to a cycle are not removed.

Write b_m=(RG)^m a and M_m=sum_x b_m(x). The complete qualitative
argument is:

1. Quotient the actual positive integer bursts faithfully [proved].
2. Remove only the finite K residences and retain every reset [proved].
3. Establish M_m -> 0 [GAP 1].
4. A nonterminating F path would retain the positive mass of its starting
   atom in every M_m; hence every F path terminates [proved].
5. Each intervening K path is finite, so every Q path and every original
   positive integer orbit terminate at the root [proved].

Conversely, if all states terminate, dominated convergence over the
summable original source gives M_m -> 0. GAP 1 is therefore equivalent
to the target, not a strictly weaker keystone. The proposed tool is exact
joint arithmetic transport of the original sources through changing
return words. The equivalence supplies no estimate by itself.

The square-norm route is a stronger optional consumer. With
Gamma(j,v)=2+log_2 v, the same proof as (1) gives

\[
 \|Gg\|_2\le\sum_y g(y)\Gamma(y),\qquad g\ge0.            \tag{3}
\]

Summability over m of the right side for g=b_m would control (2).
This is [GAP 2], unproved and not asserted necessary from qualitative
convergence. The bound in (1) proves only its first term. It is not a
bound on reentry forcing.

## What the local bound pays for

During a kept higher-layer edge set
D_j(v)=(3^j-2^(j+1))v+1. Its exact transformation is

\[
 D_j(u)=3^j D_j(v)/2^{j+1}.
\]

Its positive integer binary valuation drops by j+1 each time. The
lowest layer instead satisfies u-1<=3(v-1)/4. These give a bound of
4+3 log_2 v on each uninterrupted residence. Summing the square roots
against the literal source a proves (1), including infinite source
tails. This avoids replacing sparse spikes by a smooth dense envelope.

The separate
[[theory/models_computation/L5131_low_layer_transport_resolvent/_index|lowest-layer resolvent]]
also bounds forcing dominated by G_0 v^(-3/5), with constant 46.
Both statements are local. The
[[theory/models_computation/L5130_no_finite_power_transport_cone/_index|finite power-cone obstruction]]
prevents closing the remaining transport by finitely many positive
power profiles, even after removing all lowest-layer stays.

## The joint-valuation repair and its exact failure

A natural repair records both prime valuations of D_j(v). It does not
pay changes of layer. For any h>=3, actual paths can follow

\[
 (2,v)\to\left(h,\frac{9v+1}{2^{h+1}}\right)
       \to\left(2,\frac{3^{h+2}v+3^h+2^{h+1}}{2^{h+4}}\right). \tag{4}
\]

Positive CRT starts realize arbitrarily many repetitions, with both
valuations of D_j equal to (3,2) at every state. Their real two-burst
multiplier is greater than one. The negative center is
c_h=-(3^h+2^(h+1))/(3^(h+2)-2^(h+4)); it is used only to choose
positive integer congruences.

Adding any finite list of polynomial valuation corrections also fails.
The centers c_h are distinct, so one avoids the finitely many polynomial
zeros. Both endpoints of an actual expanding return can then have
exactly the same complete finite valuation record.
[[theory/models_computation/L5115_valuation_corrected_flow_obstruction/_index|L5115(a)]]
proves that a positive power tail times any strictly positive function
of that record cannot be forward-monotone. This is the precise failure
of [GAP 3], the finite joint-valuation supplier.

The next repair records all two-burst center residuals

\[
 P_h(v)=(3^{h+2}-2^{h+4})v+3^h+2^{h+1},\qquad h\ge3.
\]

It fails on the four-burst itinerary 2,3,2,4,2. Its affine return is

\[
 v'=(3^{11}v+45811)/2^{15}.
\]

In a single simultaneous binary and ternary cell, both endpoints have
the entire infinite valuation tuple

\[
 (v_2(P_3),v_3(P_3))=(11,3),\quad
 (v_2(P_4),v_3(P_4))=(4,9),\quad
 (v_2(P_h),v_3(P_h))=(4,4)\quad(h\ge5).
\]

The last assertion follows uniformly from
P_h=3^h(9v+1)+2^(h+1)(1-8v); it is not extrapolated from finitely
many h. L5115(b) proves the corresponding positive-profile obstruction.
This resolves [GAP 4], the complete pair-center repair, negatively.

Both obstructions also rule out any fixed finite loss C per edge,
w(y)<=Cw(Qy). In the finite-polynomial case choose h in (4) so large
that its two-burst multiplier to the power p exceeds C^2. For the
infinite pair-center record, compose the adjacent returns 2,h,2 and
2,h+1,2. Their four-burst center lies strictly between the adjacent
centers c_h and c_(h+1), so it is a zero of no P_k. Identity (10)
of the claim proof gives a constant valuation tail for large k, leaving
only finitely many exceptional values to fix by CRT. The full return
therefore preserves the entire record while its real multiplier grows
without bound with h. This excludes bounds Lw<=Cw and (RG)w<=Cw
for these profile classes, not just the special factor C=1.

There is a useful simultaneous-center restriction: for h>g>=3 the
resultant of P_h and P_g is

\[
 34(3^h2^g-3^g2^h),
\]

whose binary and ternary valuations are g+1 and g. But this compares
two residuals at one unit coordinate. In the four-burst path the unit
changes between payments; that restriction alone gives no cumulative
accounting inequality.

## Controls, integrality and next operation

The log-residence proof requires a positive nonzero D_j(v). For the
3x-1 analogue the j=2 branch v'=(9v-1)/8 has the positive fixed
unit v=1 and residual v-1=0. Its finite-reserve argument fails exactly
there. The four actual native burst cycles, 5 and 17->41->17 for
3x-1 and 13 and 17->27->17 for 5x+1, retain quadratic positive
occupation growth. A ray with K=0 has one-state local blocks but linear
total occupation energy. Thus finite local occupation alone cannot
exclude either kind of global failure.

Every contradictory path in (4) and the four-burst construction is an
actual finite positive integer path; no rational orbit substitutes for
one. The original source remains positive at every integer state.
Congruence families of increasing length do not become one infinite
integer orbit.

The remaining failure point is GAP 1: no arithmetic estimate forces the
mass of original atoms surviving arbitrarily many resets to vanish.
GAP 2 has no quantitative supplier either. The tested corrections in
GAPs 3 and 4 cannot supply it. A replacement must transport the actual
sparse supports with growing return-word information, or supply a
different operation on the reset map. Its first required tests include
(4), the four-burst fixed valuation record, and unequal-time mergers;
the
[[research/models_computation/exact_invariants_and_burst_ranks/sourced_resets/evidence/_index|exact evidence]]
retains those reset witnesses and complete finite path decomposition.
No all-depth estimate is claimed.
