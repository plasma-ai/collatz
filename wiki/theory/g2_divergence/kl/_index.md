---
name: theory/g2_divergence/kl
desc: |
  The S_W/KL interlock: the full S_W package, the KL-Count
  interlock, Q(KL) routing, KL-profile transport, and the
  positive-density second basin of S_W.
tags: []
sources: []
created: 2026-07-23T20:40:00Z
updated: 2026-10-07T20:18:42Z
---

# theory/g2_divergence/kl

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/kl/L100_kl_count_interlock/_index|L100_kl_count_interlock/]]: L100 (KL-Count interlock): the counting-floor schema
KL-Count(theta, c) is defined; Lemma GT transfers the engine floor
to any root with a nearby non-periodic unit witness (ratio 16,
exact); S_W carries KL-Count(1/4, 1/4) at every unit root
including hypothetical cycles, hence the L40 grade (9/40, 1/4).
VERDICT: SATISFIABLE jointly with bad-set lower density >= 1/5 --
counting at that grade cannot alone empty the exceptional set.
Proved; map: shortcut-form class members.

[[theory/g2_divergence/kl/L101_kl_question_routing/_index|L101_kl_question_routing/]]: L101 (Q(KL) routing): the second-attractor question Q(KL) split
and treated. Exceptional-set form ANSWERED (fails to exclude) by
the instance S_W; literal basin form reduced (iff) to the routing
problem R(K), whose design space is bounded by Lemma F (one free
label trit per off-cycle odd backward step) and the Ray-Pattern
Lemma (live-live-dead forced per E-ray at K >= 2). The all-live
theta = 1 design is unreachable at K >= 2, consistent at K = 1.
Proved.

[[theory/g2_divergence/kl/L102_kl_profile_transport/_index|L102_kl_profile_transport/]]: L102 (KL-profile transport; the exponent-complete wall): any
uniform-theta backward-counting floor KL(theta, c) satisfied by
the genuine system (either map form, K = 1, per-root) transports
to both tracks of S_W(m) at the SAME exponent with explicit
constants c (2m)^(-theta) / c 3^(-theta). Hence NO uniform-theta
backward floor at ANY exponent separates genuine from
dense-bad-set members; the 27/64 grade transfers verbatim
conditional solely on L52. Proved; map: C and T, form-generic.

[[theory/g2_divergence/kl/L716_sw_positive_density_second_basin/_index|L716_sw_positive_density_second_basin/]]: L716 (positive-density second basin): L715's counting bound
gives the existing two-track witness S_W a planted basin of lower
natural density at least c/5. It answers L101's literal routing
question at every finite K >= 2 and at infinity. Author-recorded,
tier 0; the input from L715 retains its recorded tier-2 standing.

[[theory/g2_divergence/kl/L99_sw_full_package/_index|L99_sw_full_package/]]: L99 (S_W full package): the two-track witness S_W admits the full
backward package BX(+1, K) at every level K including infinity
(piecewise conjugacy labels = track index mod 3^k; every unit eps
by gauge); both attractors carry the x^(1/4) engine floor;
variants S_W' and S_W(m) comply likewise. Hence Ax1-Ax3 plus full
BX plus O(1) discrepancy are jointly consistent with a bad set of
lower density >= 1/5 (1 - 1/m with Ax-P). Proved; map: model
member S_W.

***

The kl family is the interlock line between the S_W witness
families and the KL counting machinery: the full S_W package, the
KL-Count interlock, the routing of Q(KL), the transport of KL
profiles across formalisms, and the positive-density second basin
of S_W (L716), which answers L101's literal routing question in
that model at every finite K >= 2 and at infinity, conditional on
L715's counting bound.
