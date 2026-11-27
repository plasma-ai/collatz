---
name: theory/g1_tower/L10571_proportional_gap_endpoint_null_block/_proof
desc: "A rank-forty endpoint source-null block survives every extra-vanishing condition in the interior-kernel quotient and defeats its proposed cofinal minimum bound."
tags: []
sources: []
created: '2026-10-29T00:00:00Z'
updated: '2026-10-29T00:00:00Z'
---

# theory/g1_tower/L10571_proportional_gap_endpoint_null_block/_proof

***

Let Y be L3695's weighted integer descent lattice, of rank 20N-5, where
N=2 floor(h/6)+2. Let K be its saturated full three-source kernel, and
let Kint be the saturated three-source kernel supported on all but the
two outermost windows. At h>=12 these have ranks 20(N-3) and 20(N-5).
The two quotient lattices, with their ORIGINAL quotient Euclidean norms,
are Q55=Y/K and Q95=Y/Kint. These are not arbitrary quotients with
unpriced changes of metric.

Put alpha=log2(a), s=(37/120)alpha and
b=111761/9000-(187/25)alpha. The safe endpoint weights have logarithms
s h^2+O(h). L3693's local four-window relations, with ALL coordinate
denominators and all safe-scale ratios cleared, have input coefficient
log height O(h). They therefore give twenty independent integral relations
at the left end and twenty at the right end of weighted norm
2^(s h^2+O(h)). Their classes in K/Kint are independent: only the
left family has a nonzero first endpoint, only the right family a
nonzero last endpoint, and multiplication by a nonzero field endpoint
coefficient is invertible over Q. No source values are evaluated in
different completions in this argument.

Conversely, every nonzero class in J=K/Kint has at least one nonzero
integer endpoint coordinate. Orthogonal projection along Kint leaves
those coordinates unchanged. Thus its norm is at least the lesser of the
two endpoint weights. The rank-40 lattice J is consequently flat at

    log2 lambda_j(J)=s h^2+O(h),  1<=j<=40,
    log2 covol(J)=40s h^2+O(h).

This flatness assertion follows from the explicit independent relations
and the coordinate lower bound; it uses no Subspace Theorem. L3695 also
supplies a covering bound for the full source kernel at
rate s. Since s<b at a=3, no endpoint relation direction needs to be
left in the quotient to meet that useful quadratic price.

The quotient sequence 0 -> J -> Q95 -> Q55 -> 0 is exact with the
induced Euclidean metrics. L10546 gives

    log2 covol(Q55)=(53/3)alpha h^2+o(h^2).

This line retains L10546's exact fixed-base gcd/Subspace-Theorem premise
and its author standing. The following cofinal numerical refutation
inherits that premise. Covolume multiplicativity yields

    ell95 = log2 covol(Q95)/95
          = [(53/3)alpha+40s]h^2/95+o(h^2)
          = (6/19)alpha h^2+o(h^2).

Every vector of J has A=B0=B1=0, hence has both scalar outputs zero
and Lambda=0 exactly. It therefore belongs to EVERY extra-vanishing
lattice Q95^(T), for every T, without consulting any digits of rho.
In particular

    log2 lambda1(Q95^(T)) <= s h^2+O(h), uniformly in T.

Consider the proposed cofinal minimum bound with leading threshold

    theta95 = [95(6/19)alpha-b]/94,
    theta95-s = [(2549/300)alpha-111761/9000]/94.

At a=3, alpha>3/2 from 3^2>2^3, so

    theta95-s > 184/52875 > 0.

The actual difference is about 0.01115967. Thus a lower bound
log2 lambda1(Q95^(T_h)) >= theta95 h^2-O(log h) is false cofinally,
for every choice of the extra-vanishing orders T_h. A lower bound at
the mean minus epsilon h^2/94, with epsilon <= (b-(6/19)alpha)/2, is
stronger and also false. More vanishing cannot remove this exact-zero
subspace.

The proof does not refute a multiplicity bound on Q55. Removing J changes
the mean to ell55=(53/165)alpha h^2+o(h^2); at a=3 this is about
0.50910917h^2. The available input budget is about0.56236938h^2.
The repaired minimal rationality threshold has rate about0.50812287.
Its remaining first-minimum assertion is open. A value estimate must
apply to vectors modulo the full three-source relations, keep the
original metric, and exclude nonzero-output small vectors as well as
the scalar-null ones. A formal order-of-zero theorem is not by itself
a bound for cancellation at the fixed dyadic point.

Controls: the source lattices and endpoint proof are invariant under
eta -> -eta. They concern this increasing-depth tape only. At a=5,
b<0, so the useful-price implication is absent. The integer consumer
still requires the SAME positive integer M at every prefix, and the
5x+1 chart and bounded-depth cyclic roots are unchanged.

The exact finite checks reconstruct both endpoint relations at
(h,a)=(12,3),(18,3),(12,5), verify all four source components and the
twentyfold rational independence, and check the local polynomial identities
and independence at h=312 without building a large theta truncation.
The rational separation 184/52875 is checked directly. These finite
instances do not replace the uniform proof above. The rank-55 repair
and its precise remaining minimum estimate are in
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/quotient_consumers|the quotient consumer]].
