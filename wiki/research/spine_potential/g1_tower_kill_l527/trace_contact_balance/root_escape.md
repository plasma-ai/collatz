---
name: research/spine_potential/g1_tower_kill_l527/trace_contact_balance/root_escape
desc: Degree budgets for root division isolate the unpaid full relation-kernel direction and its sparse countermodel.
tags: []
sources: []
created: 2026-10-29T06:20:51Z
updated: 2026-10-29T10:08:48Z
---

# research/spine_potential/g1_tower_kill_l527/trace_contact_balance/root_escape

***

## The exact evaluation kernel

Let D=BX-A with coprime 0<A<B and w=A/B. Gauss's lemma gives

    K_h intersect ker(ev_w)=D K_(h-1).

Indeed componentwise zero evaluation makes each integer component divisible
by the primitive D. Division lowers grade by one and preserves contact since
gcd(D,X^T)=1 over Q[X]. The converse is immediate. Thus the evaluated image
is a rank-two quotient of the full lattice. In the complete l1 metric,
||(BX-A)P||_1>=(B-A)||P||_1. Norm comparison then bounds the shortest
nonzero zero-evaluating pair below by (B-A)/sqrt(2h+1). Distinct vectors in
a ball of half that radius have distinct evaluated images; this alone does
not make their images linearly independent.

If two independent short pairs have proportional evaluated images with
coprime integer relation coefficients alpha,beta, their nonzero combination
alpha V-beta U belongs to D K_(h-1). For complete Euclidean norms at most
Lambda,

    max(|alpha|,|beta|)>=(B-A)/(2 Lambda sqrt(2h+1)).

This is a lower bound for a scalar relation, not the upper bound required to
pay a root repair. [[theory/g1_tower/L3332_confluent_contact_repair/_index|The direct quotient mechanism]]
allows cancellations, so a large input relation does not by itself make the
fully reduced output large.

## A many-vector division and its exact loss accounting

Let j=R_k-C short independent pairs have polynomial rank two but evaluation
rank one at w. The rational subspace of their combinations evaluating to zero
has dimension j-1. Dividing ALL of it by D yields a contact space of
that dimension at grade h-1. Its polynomial rank is two: by
[[theory/g1_tower/L11743_two_window_contact_grade/_index|L11743]], a rank-one
contact line has dimension at most h-1-(c-k)+1=3k+21 there, whereas
j-1>=3k+22. The module degree bound therefore gives residual budget

    (2(h-1)+1-T)-(j-1)=(R_k-2)-(j-1)=C-1.

This would be progress if the ENTIRE integer relation kernel had a cheap
basis. Repeating without discarding directions lowers both grade and dimension
by one, so the same strict rank-one dimension inequality persists. All
integer relation coefficients and each resulting full content still have to
be paid. Algebraic division alone gives no bound on their size.

Discarding d directions to select cheaper relations instead leaves budget
C+d-1, whenever polynomial rank two still holds. The discarded direction
can be exactly the expensive escape. A useful repair therefore needs a bound
for the whole relation kernel, or a direct cheap transverse output, rather
than just many independent short relations.

## Why the generic replacement fails

[[theory/g1_tower/L11747_expensive_contact_escape/_index|L11747]] constructs a full-contact sparse source with balanced
minimum grades n,n, R_k-1 cheap independent vectors and residual exactly D.
Every specialized escape nevertheless has log norm Omega(kT), after arbitrary
complete content reduction. At T=255, multiplier 3, input log l1 norm is
41.213893, the displayed primitive quotient log norm is 5274.755203, and every
transverse pair has log l1 norm at least 4078.688609. The corresponding
multiplier 5 values are 60.370131,7727.376700,5975.642916.

The source there is G=(BX-A)(1-X^n), not the trace-sign source. Its alphabet
contains A,B. Thus trace structure and bounded signs remain available for a
new estimate; dimension, balanced grades and mean covolume alone do not suffice.
For the actual trace source, [[theory/g1_tower/L11744_cheap_trace_contact_space/_index|L11744]] supplies the complete cheap
polynomial rank-two space. Its residual at the prescribed clock, and the
complete reduced height of an output when it has that root, remain open
without additional arithmetic input.

[[theory/g1_tower/L11751_triple_content_confluent_quotient/_index|The full-triple theorem]]
bounds the scalar denominator H by the t-th power of the complete evaluated
content g_U and pays the entire direct quotient. With an adaptive residual
budget, [[theory/g1_tower/L11752_weighted_anchor_separation_supplier/_index|its conditional supplier]]
requires only log2^+(g_U N(U)/M(U))=o(kT) for one cheap anchor. This does
not assume a cheap basis for the entire integer relation kernel. The
[[research/spine_potential/g1_tower_kill_l527/trace_contact_balance/evaluated_content|same-source actual-root tests and remaining arithmetic gap]]
retain all coefficient content and the original-bank margins.
