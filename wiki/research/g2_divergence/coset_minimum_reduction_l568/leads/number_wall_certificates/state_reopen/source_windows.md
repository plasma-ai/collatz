---
name: research/g2_divergence/coset_minimum_reduction_l568/leads/number_wall_certificates/state_reopen/source_windows
desc: |
  A source-sensitive 3-adic quotient gives an explicit floor on inverse
  physical windows. The floor grows on near-critical Farey brackets and
  keeps both signs and parent coordinates. Canonical one- and two-copy
  addresses lie inside these windows; later repetitions need another link.
tags: []
sources: []
created: 2026-10-21T02:00:28Z
updated: 2026-10-21T02:00:28Z
---

# research/g2_divergence/coset_minimum_reduction_l568/leads/number_wall_certificates/state_reopen/source_windows

**Status: an advanced link, at author standing.** Plasma AI's
[[theory/g2_divergence/L884_source_sensitive_inverse_window_floor/_index|L884]],
tier 0, proves an explicit source-sensitive inverse-window floor and
its growth on a near-critical Farey bracket family. Its
[[theory/g2_divergence/L884_source_sensitive_inverse_window_floor/_proof|canonical proof]]
contains the quotient, the two-logarithm specialization including its
dependent case, the source-height estimates, and the elementary
mechanical Wronskians. This page records the consumer coordinates and
the precise failure of unconditional repetition renewal.

## The floor supplied to the sketch

For delta=2^A-3^K, D=|delta|>1, a signed source p with
|p|>1 and gcd(p,6D)=1, and 0<=beta<K, set
b=[s3^beta/p]_D and z_j=[b2^(-j)]_D. On a finite interval
[a,b_0] put h=max(0,b_0-A), ell=K-beta and

\[
 q_j={2^h p3^\ell z_j-s2^{A+h-j}\over\delta},\qquad
 N=2^h|p|3^\ell+2^{A+h-a}.
\]

The quotient is integral, has |q_j|<=Nz_j/D, and satisfies
v_3(q_j2^(j-h)+s)>=ell with the expression nonzero. Its local
update is q_(j+1)=(q_j+sign(delta)2^h p3^ell(z_j mod 2))/2.
This exact invariant alone is not a repulsion estimate. L884 applies
Bugeaud--Laurent Theorem 3 to it and obtains

\[
 z_j\ge F=\max\left(1,\left\lceil{2^R D\over N}\right\rceil\right),
 \quad R=\left\lfloor{\ell-1\over72T^2}\right\rfloor,
\]

when R>=2, and F=1 otherwise, where
T=max(12,1+bit(max(|a-h|,|b_0-h|)+1)). No nonunit finite-ring
division or target period is used.

For u=(A_u,K_u), v=(A_v,K_v),
A_u K_v-A_v K_u=-1 and
1<=A_u/K_u<log_2(3)<A_v/K_v<=2, take (A,K)=u+v and

\[
 p=\delta_u,\quad \beta=K_u-1+\kappa,\quad
 0\le\kappa\le\lfloor K_v/2\rfloor,\quad J=[0,A+2]\cap\mathbb Z.
\]

L328, tier 1, bounds N/D by 80640 K^(133/10) and gives
K_v>(K/361)^(10/133). Thus F tends to infinity uniformly in
kappa and both signs. This uses near-critical eligibility essentially;
it is not a constant zero-run cap from the cell rules alone. The
[[research/g2_divergence/coset_minimum_reduction_l568/leads/number_wall_certificates/state_reopen/source_cover_code|source-cover construction]]
turns this bound into locally generated row-zero certificates on a
growing graph, including the new three-shifts and negative indices.

The first actual target (19,12) has u=(11,7), v=(8,5),
delta_u=-139, delta_v=13, delta=-7153 and carry 1568693.
Its exact kappa=0 signed anchors and minima on J=[0,21] are:

| s | Left-parent base | Right-parent base | Minimum on J | Left address |
|---|---:|---:|---:|---:|
| -1 | 4225 | 4823 | 1089 | 12 |
| +1 | 2928 | 2330 | 183 | 4 |

These are the actual nonzero-three-shift anchors, not the beta=0
bases 2201 and 4952 of the original collision. Both signs and the
boundary addresses were checked before the larger calculation. The
coarse analytic floor is trivial at this first rung.

The retained nontrivial certificate uses parents
(16785921,10590737), (17087915,10781274), target
(33873836,21372011), kappa=0 and J=[0,A+2]. Exact arithmetic
gives T=27, R=205, ceil(N/D)=99766717, and

\[
 F=515422571636472811057038228272472461110733505834964093.
\]

This is one exact arithmetic certificate for a whole window, not a
scan of its millions of addresses. Uniformity follows from the proof,
not from that certificate, and it implies no bound at an unrelated rung.

## The same sign, three-shift and physical address

At an actual positive start x with prefix w(A,K)^r, put c=S(w) and retain the signed
integer y=(delta x-c)/2^(rA), y!=0, and put s=sign(y). If
0<|y|<D, its exact canonical representative in the sequence z_j is |y| at

\[
 j_L=(r-1)A+1,
 \quad b_L=[s3^{K_u-1}\delta_u^{-1}]_D.
 \tag{1}
\]

For the right parent the original anchor and address are

\[
 b_R=[-s3^{K-1}\delta_v^{-1}]_D,
 \quad j_R=rA-A_v+1=j_L+A_u,
 \quad b_R=[2^{A_u}b_L]_D.
 \tag{2}
\]

Thus the floor F transports to J_R=A_u+J without changing any represented
value. The right-parent sign and three-shift remain those in (2);
they are not replaced by a chosen sign or by beta=0. Its physical
doubling window is exactly I_R=-J_R. Neither address is reduced
modulo an order.

The r=1 and r=2 addresses in (1) are strictly inside the real
interval [0,A+2], and (2) preserves strict interior. Larger r are
outside. If a lower mechanical word is rotated after a prefix of
length a_c and weight k_c, its carry changes by
3^(k_c)2^(-a_c) modulo D. The two parent anchors are multiplied
by 3^(k_c) and their inverse addresses increase by a_c. Accordingly
the r=1 address lies inside J=[0,A+2] for any proper prefix with
k_c<=floor(K_v/2). This is an explicit additional phase range;
arbitrary rotations and three-shifts are not covered by that corollary.

## Nonzero covers and the remaining consumer

By the [[research/g2_divergence/coset_minimum_reduction_l568/leads/number_wall_certificates/state_reopen/window_interface|physical zero-run dictionary]],
choose L>=1 with D/2^L<=F and as small as possible. Then each
[j-L,j-1], j in J, contains a one. These row-zero witnesses cover
J with the dyadic floor ceil(D/2^L); when F grows, that floor grows
as well (it is at least F/2). The bits have their bilateral canonical
meaning from the definition of z_j. The
[[research/g2_divergence/coset_minimum_reduction_l568/leads/number_wall_certificates/state_reopen/source_cover_code|source-cover construction]]
builds z_(a-L)=[b2^(-(a-L))]_D from the two source words and then
uses the inverse recurrence. It supplies arbitrary three-shifts and
negative-index boundary digits by fixed cell rules on a growing graph.
This is an explicit extension beyond L789's zero-initialized forward
range. The retained first-rung control checks that constructed cover.

For one fixed Div/H2/NT orbit, the theorem would contradict cofinally
many events with one common bound |y|<=C(n,V), K tending to infinity,
the exact near-critical parents and rotation restrictions above, and
their physical addresses in these windows. No such event selection is
proved here. In particular a lift bounded only after many repetitions
does not become bounded after one or two repetitions by truncation.
The [[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/_index|global forcing joint]]
still owes that common cofinal inventory, along with its other
qualifications. This is a proved family of floors available to that
joint, not a proof of NW-TO-WCM for its full eventual event family.

**Failed renewal and next discrimination.** Reusing the first inverse
window after every word copy is false. At the first target above,
c=1568693 and r=1111 give

\[
 x={2^{21109}-1568693\over7153}>0,\qquad y=-1.
 \tag{3}
\]

The numerator is divisible by 7153. This positive integer has exactly
1111 whole copies of the mechanical word, and its left/right physical
inverse addresses are 21091 and 21102. The same signed coset has
representative 1 there, below its first-window minimum 1089. The
quotient-height bound loses its usefulness when the window is translated
that far: increasing h to include the address costs an exponential
factor in N. Periodicity or fresh zero initialization cannot remove
that cost. This is an actual finite realization, not a counterexample
to Div/H2/NT on a fixed infinite orbit.

The replacement examined in
[[research/g2_divergence/coset_minimum_reduction_l568/leads/number_wall_certificates/state_reopen/parent_continuation|the parent-continuation calculation]]
works at every repetition count, but requires a specific actual next
parent block. It proves precisely how that extra source structure forces
the lift to be large, and shows that small-lift events do not supply that
continuation merely by maximality. This locates the next discrimination
at genuine source recurrence or reblocking with its lift kept.

## Sources and evidence

L884 records the exact source read boundary: Bugeaud--Laurent's
primary Section 2 and Theorem 3, statement images and Sections 5.1--5.3
were read; the underlying Sections 3--4 and external foundations were
not independently checked. The theorem is consumed as published.
The existing prime-power and F1 two-log routes already identify this
repulsion species. This contribution is the exact source quotient,
its height control and its signed physical-window interface at the
full conductor.

The [[research/g2_divergence/coset_minimum_reduction_l568/leads/number_wall_certificates/state_reopen/evidence/source_windows/_index|maintained evidence]]
checks signs, boundary addresses, source cells, quotient transitions,
actual parent continuations and the retained finite renewal witness.
These author checks confer no tier. The
[[research/g2_divergence/coset_minimum_reduction_l568/leads/number_wall_certificates/state_reopen/proof_map|proof map]]
states the routes attempted and the exact remaining global selection gap.
