---
name: theory/g1_tower/L3853_paid_adjacent_phase_lowering/_proof
desc: Proof and exact scope of L3853.
tags: []
sources: []
created: 2026-10-27T21:30:00Z
updated: 2026-10-27T21:30:00Z
---

# theory/g1_tower/L3853_paid_adjacent_phase_lowering/_proof

***

This is the author proof of [[theory/g1_tower/L3853_paid_adjacent_phase_lowering/_index|L3853]].
Its [[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/coherent_transport/paid_consumers/evidence/_index|finite checks]] support the explicit instances;
they do not certify the cofinal bound. The notation and target inequality
(G) are stated in the [[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/coherent_transport/paid_consumers/_index|complete consumer sketch]].

All logarithms are base two. For a nonzero integer n, out(n) removes
all factors of 2 and 3 from |n|. Include the negative endpoint in every
integer zero relation, divide all coordinates by their full gcd, and put
H=max absolute coordinate, W=product of outside parts, R=H/W, Phi=log R.
All local three-coordinate relations used by an upper premise are nonzero.
The statements below are algebraic; no asymptotic estimate is inferred
from a finite check.

## A lower-phase block with an exact output norm price

This supplies a complete signed phase change, rather than an uncorrected
relabeling. Let P be an original positive prefix and let t,s be the next
two original positive tolls. Suppose h>=1 and

    M = P/(3^h t),       K = (P+t)/(3^h s)

are integers, with M>=1 and K>=2. Split the two original columns and
merge the indicated pieces:

    t = -M t + (1+M)t,
    s = K s + (1-K)s,
    L = -M t + K s = t/3^h.

All earlier original leaves, including the single source, and all later
leaves remain in place. The three replacement rows have column vectors
(-M,K), (1+M,0), (0,1-K). Each column sums to one. The lower block has
phase lowered by h and its old dyadic clock. Its two corrections retain
their signs, full original supports and phases.

The central comparison is exactly a scaled original comparison:

    (-P/3^h) + (P+t)/3^h = t/3^h.

Consequently its complete primitive R and H equal those of P+t, including
the full gcd. It supplies no new arithmetic inequality on its own.

There is a stronger complete-output price. Let g be the full gcd of the
original row and C_t=out(t/g). Replacing t,s by the three rows above gives

    g_new = g,                 H_new = H_original,
    R_new/R_original = 1/[C_t out(M+1) out(K-1)].                 (PT)

Proof of the gcd assertion: each output is an integer combination of the
old leaves. Conversely t=3^h L, and s is recovered from the sum of the
three outputs minus t. Thus the two lists generate the same integer ideal.
Every output has absolute value at most the old positive endpoint z:
L<=t, (1+M)t=t+P/3^h<=P+t, and
|(1-K)s|=(P+t)/3^h-s<z. The endpoint is still a coordinate of the
complete zero relation, so H is unchanged. In the product of outside
parts, out(L/g)=C_t; the other two rows contribute
C_t out(M+1) and out(s/g) out(K-1). Cancellation of the unchanged
factors proves (PT).

The expanded original-column mass, before the cancellation making L, is

    V = z + 2P/3^h + 2[(P+t)/3^h-s],
    (V-z)/z <= 4/3^h.                                         (PM)

Thus an exact lower-phase block and very small expanded mass are compatible
with a very large loss of the complete norm. Neither quantity is a ranked
binary resource. A global rank or disjoint-support theorem is still absent.

**Standing:** (PT), (PM), the column certificate and equality of the
central comparison are proved at author standing. This does not exclude cancellation of
corrections from many such operations; L3855 prices one such repair.
