---
name: theory/g1_tower/L3850_internal_boundary_entropy/_proof
desc: Proof and exact scope of L3850.
tags: []
sources: []
created: 2026-10-27T21:30:00Z
updated: 2026-10-27T21:30:00Z
---

# theory/g1_tower/L3850_internal_boundary_entropy/_proof

***

This is the author proof of [[theory/g1_tower/L3850_internal_boundary_entropy/_index|L3850]].
Its [[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/coherent_transport/paid_consumers/evidence/_index|finite checks]] support the explicit instances;
they do not certify the cofinal bound. The notation and target inequality
(G) are stated in the [[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/coherent_transport/paid_consumers/_index|complete consumer sketch]].

## Internal-node entropy and its correct scope

### The internal-node coding error

In an interval toll tree, each gap is assigned to the internal node where
it is separated. If that node has depth d (root depth zero), its phase
drop is counted d+1 times in the off-tree span sum. These internal-node
addresses are **not** a prefix-free binary code.

Consider a perfect binary tree with 2^L toll leaves. Give every boundary
whose splitting node is at depth d the positive integer mass
2^(L-1-d). Every level has mass 2^(L-1), so

    E=L*2^(L-1),
    mean span count=(L+1)/2,
    H=(L-1)/2 + log2 L.

The deficit H-mean span count is log2 L-1, which is unbounded. Thus no
absolute constant c gives the claimed local lower bound E(H-c).

### Explicit strict-row realization and its scope

The stronger cut-set proposal, with Path and Off as defined in L3848, is

    min_T(Path_T+Off_T) >= min_K[sum_(J in K)log u_J + alpha sum_b E_b(H_b-c_1)] - c_2 m.

Here alpha=log2(3), K ranges over interior anchor cuts, and the consecutive
toll blocks b between cuts have total phase-drop mass E_b and normalized
entropy H_b. The empty cut is allowed. The proposal is false with
**absolute** c_1,c_2 on all primitive positive strict rows.
Take toll clocks 0,...,2^L-1,
all toll coefficients one, and phases whose consecutive drops are the
boundary masses above. Let the source phase be one greater than the
first toll phase. Choose an odd C_0, prime to three, in the residue class
that makes the endpoint valuation exactly N=2^L, and sufficiently large
that every proper cut state has log u_i > E L^2.

Such C_0 exists: solve the single congruence modulo 2^(N+1), then add a
sufficiently large multiple of that modulus, avoiding zero modulo three.
The endpoint condition and unique least toll clock give v2(P_i)=b_i;
positivity gives u_i>=C_0/2^(2^L-1). The whole row is primitive because
its source is odd and its last toll is a power of two.

Every nonempty cut set is then more expensive than the empty set, even
after the possible negative block terms -alpha c_1 E are allowed.
The explicit perfect off-tree costs alpha E(L+1)/2. The proposed empty-cut
bound costs alpha E(H-c_1)-c_2 m, exceeding it for sufficiently large L.
For L=8, c_1=c_2=1, the values are approximately 7303.5072 and 8670.5088.
The generated row has 256 tolls and source coefficient bit length 65803.

**Scope:** these sources vary, the rows need not be actual orbit rows, and
they do not have the H1 positive linear margin. This does not refute a
source-dependent asymptotic bound restricted to actual H1 rows. It refutes
the uniform dynamics-free formulation and the proposed binary Kraft step.

### Repaired entropy floors — proved at author standing

Write c for the mean internal depth plus one. There are at most 2^d nodes
at depth d. If D is the depth of a boundary drawn according to its phase
mass, entropy decomposition and the maximum entropy of a nonnegative
integer with fixed mean give

    H <= c-1 + log2 c + log2(e).

For completeness the latter estimate follows by comparing the depth
distribution with the geometric distribution of mean c-1; its entropy is
c log2 c-(c-1)log2(c-1) <= log2 c+log2(e). Consequently

    c >= H+1-log2(H+1)-log2(e),  and c>=1.                       (E1)

There is also a simpler bound. Append a terminating third symbol to each
binary internal-node address. The resulting ternary code is prefix-free,
so

    c >= H/log2(3).                                              (E2)

Both bounds extend to an arbitrary labeled toll subtree for its span cost.
Match its m-1 internal nodes to the m-1 adjacent gaps of its ordered leaf
set, with each assigned gap inside the node's span. Such a matching exists:
any collection of node spans is a union of disjoint intervals; within an
interval with k leaf positions, at most k-1 internal tree nodes have all
their descendants there. This is the matching condition, or equivalently
the greedy interval assignment by right endpoint. A gap assigned to a node
of depth d is spanned by that node and all d ancestors, so its actual
span count is at least d+1. Apply the preceding coding bound to the
matched gap weights.

The repaired arbitrary-label estimate (E2) was checked on 435 random trees
with 2 through 30 leaves by the exact integer inequality

    3^cost * product_k e_k^e_k >= E^E.

The log-log-size loss in (E1), or the smaller coefficient in (E2), cannot
be silently replaced by a constant. The global source-cut reduction at
fixed-source H1 scope is still open. More importantly, neither entropy
floor restores a bound on the sharper D_path, whose exact off-node
elimination removed that recursive price in L3849.

These entropy floors bound the whole-tree price. They do not bound every source-path consumer in L3849.
