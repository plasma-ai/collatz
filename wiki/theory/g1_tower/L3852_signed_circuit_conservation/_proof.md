---
name: theory/g1_tower/L3852_signed_circuit_conservation/_proof
desc: Proof and exact scope of L3852.
tags: []
sources: []
created: 2026-10-27T21:30:00Z
updated: 2026-10-27T21:30:00Z
---

# theory/g1_tower/L3852_signed_circuit_conservation/_proof

***

This is the author proof of [[theory/g1_tower/L3852_signed_circuit_conservation/_index|L3852]].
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

## Signed-circuit conservation

Represent a paid construction as a trivalent integer flow. Every vertex
is a nonzero three-term relation, every internal edge occurs at exactly
two vertices, and the external edges are the primitive original terms
and the negative endpoint. Give every edge its signed original-column
vector as well as its value. The following identity uses the values; the
column vectors separately certify the paid construction.

Let g_v be the gcd of the three values at vertex v. For primitive external
data define

    Q_circ = 2 sum_internal_edges log out(x_e)
             -3 sum_vertices log out(g_v).

With complete absolute heights, **including signed maxima**, one has

    D+S = log H_original + Q_circ,                              (C1)
    epsilon S+D = log H_original+Q_circ-(1-epsilon)S.             (C2)

Proof: each external outside factor occurs once in the product of local
W's; each internal factor occurs twice. Primitive normalization at each
three-coordinate vertex removes out(g_v)^3. Therefore

    product_v R_v = (product_v H_v) *
        (product_v out(g_v)^3) /
        [(product_external out(x_e)) (product_internal out(x_e)^2)].

Divide the original complete norm by this product. This proves (C1).
No positivity or tree assumption is used. For nonprimitive external data
one must retain its normalization correction, or first divide a genuine
integer-column lift throughout by its common gcd.

There is an exact valuation interpretation. For a prime p outside {2,3}
and level p^a, a trivalent relation has zero, one or three divisible
incident edges, never exactly two. Let E_int,E_ext count divisible
internal and external edges, and V_1,V_3 the corresponding vertex types.
Then

    2 E_int - 3 V_3 = V_1 - E_ext.                              (C3)

Summing levels and primes gives the outside part of (C1). This is the
appropriate conservation identity for split-and-merge DAGs. It retains
the cycles in the underlying undirected graph; treating a split DAG as
the old positive tree would lose incidences.

In the strict 64=27+33+4 witness, Q_circ increases by log2 5 while S
increases by log2(25/4). Equation (C2) therefore gives the observed
improvement for small epsilon. Conservation of outside factors alone
cannot establish monotonicity of the required weighted price.

The identity was checked on the displayed signed and multiplier controls
and 599 random signed split circuits; selected prime levels were checked
directly. This is an author check of the formula, not a new inequality.

**Open comparison problem:** no map from an arbitrary paid signed DAG to
a positive tree with a useful bound on (C2) has been proved. A proposed lower bound with a subtraction O(sum split-multiplier heights)
is itself open. Even if proved, it would not close the signed route when
that subtraction is merely O(N): a linear saving is exactly what the
route seeks. It would need a sufficiently sharp coefficient or an o(N)
bound, neither of which follows from AP.
