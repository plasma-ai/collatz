---
name: theory/g0_cycles/L2563_positive_endpoint_completion/_proof
desc: "Positive-root endpoint completion is finite and every resulting cycle has a bounded actual anchor."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L2563_positive_endpoint_completion/_proof

***

Use [[theory/g0_cycles/L2558_finite_return_root_graph/_index|L2558's exact maximum H_d for positive return roots]]. On an actual d-step prefix with exponent sum a, the endpoint map is

    F_d(t)=rho*t+c,  rho=m^d/2^a,
    z=c/(1-rho)=b*N/(2^a-m^d).

Since b>0, N>0 and z>0, one has 0<rho<1. Therefore

    F_d(x)=rho*x+(1-rho)*z.

For a nonreturn x, its endpoint lies strictly between x and z. Each adjacent positive odd projection of z to a divisor g of q is at most z+2/g<=H_d+2. Thus both kinds of new vertices lie at most

    B_d=max(H_d+2, all initial seeds).

Actual odd steps cannot introduce an odd denominator prime or power absent from q: reducing (m*n+b*q)/(2^a*q) only cancels factors. Projections use divisor grids by definition. There are finitely many positive odd numerator points on the common q-grid below B_d. The graph is finite. Intermediate phases inside a d-step arrow need not satisfy this vertex bound; the arrow retains and checks all of them.

In a nonempty finite closed set of positive-root nonreturn vertices, every vertex has its actual endpoint arrow inside the set. Iterating these arrows eventually repeats. Concatenating their actual prefixes proves every intervening equation and the closing seam. This produces a literal cycle, but its primitive period need not be at most d.

For the anchor bound, suppose a literal endpoint loop has a maximal endpoint vertex X>H_d. Its predecessor is at most X and its root is at most H_d<X. The strict convex combination giving its image is then strictly below X, a contradiction. Hence every endpoint vertex of this loop is at most H_d. An early repeated state within a d-prefix instead gives a cycle of primitive period r<=d; each of its phases is a positive r-word root, hence at most H_r<=J_d. In either case the actual cycle meets an ordinary integer anchor at most J_d when q=1. If each such anchor reaches the fixed point, determinism excludes a nontrivial cycle.

For the unit map the exact bound is

    J_17=88068513601/5077565,  floor(J_17)=17344.

The replay constructs actual trajectories from all 8,672 positive odd integers in this interval and checks their termination at 1. Their union has 13,713 values and maximum 9,038,141. It uses exact integer arithmetic and explicit failure guards. Since J_d<=J_17 for d<=17, this proves the finite-prefix consequence. It does not establish the unbounded anchor premise or L526.

Both limitations have literal controls. Under 3x-1, the actual prefix 9,13,19 has d=2 and positive root 1, while H_2=7 and the endpoint exceeds max(9,H_2+2)=9; positive forcing is essential. Under 3x+31, the primitive twelve-cycle (13,35,17,41,77,131,53,95,79,67,29,59) has every eleven-step exponent sum at least 19. Its d=11 endpoint arrows form a loop of actual primitive period twelve. The ordinary anchor premise fails for that offset: an actual orbit from 1 enters its nontrivial cycle. These controls neither refute nor satisfy the unit-forcing premise.
