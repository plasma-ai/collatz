---
name: research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/endpoint_curvature/mixed_roots/construction
title: "Original-source joint curvature construction"
desc: "A complete conditional mass argument with a permanent mixed-root bank, exact return-window boundaries and one explicit unpaid logarithmic lower bound."
tags: []
sources: []
created: 2026-10-28T06:54:34Z
updated: 2026-10-28T09:20:54Z
---

# Original-source joint curvature construction

***

This is a conditional original-source argument for
[[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528]],
with its exact remaining bound stated below. All supplied new mathematics
has author standing. No source-dependent logarithmic supplier is proved.

## Original source and consumer

Fix one positive integer n and x_t=T^t(n) for the shortcut ternary map.
Write d_t=v2(x_t+1). A full-pd time k satisfies
d_(k+h)<=d_k+floor(2h/3) for every h>=0. Assume for contradiction that
the orbit diverges and has unbounded full-pd times with d_k<=V.
The states are then distinct and tend to infinity. Define

    F_N=sum_(t<N)s^t u^(x_t), m_N=s^N u^(x_N),
    Q_N=F_N+m_N-u^n=s L F_N,
    M_N=integral log(1+|F_N|^2), P_N=integral Phi(|F_N|^2).

The same n, monomials, time phases and exact successors remain fixed
through every cut. A sequence of completed seeds, an independent-phase
model or a formal tape is not substituted. Strict-count hypotheses in
individual controls are not added to this target's assumptions.

[[theory/g2_divergence/L4404_integer_hardy_quotient_rationality/_index|L4404 supplies the integer Hardy-quotient rationality consumer]] and
[[theory/g2_divergence/L4405_orbit_hardy_interpolation_criterion/_index|L4405 converts bounded mass along unbounded cuts into boundedness of the orbit]].
They retain tier0, focused examination refutation-failed, ungraded
standing. Their use here is conditional on that retained warrant.

## Complete sketch with its unpaid link

1. [[theory/g2_divergence/L4848_endpoint_phase_curvature_corrector/_index|L4848 gives the bounded outer corrector]],
   0<=M_N-P_N<=log4-1, and the exact gradient minus new-density curvature.
   Its positive rational approximation retains the actual denominator;
   neither weight commutation nor discarded curvature is used.
2. [[theory/g2_divergence/L10286_mixed_root_curvature_banks/_index|L10286 transports the complete parity joining and packet reset at every dyadic level]].
   With V_(q,N)=integral Phi(C_(2^q)|F_N|^2), its flux is
   Cflux_(q,N)=V_(q,N+1)-V_(q+1,N). It equals
   Delta+Gamma0B-K0B+K10-D3+J for an odd ternary source, with all terms
   defined in the proof. Delta is the separate joining, Gamma0B the
   signed reset covariance, and J the original source reinsertion.
   For even sources use the full parity formula or remove the one
   fixed initial even head with its outer cost paid once.
3. The diagonal q=B-1-N telescopes to P_B. If
   K_B=max{k<=B:(n+1)3^k<2^B}, taking zero for an empty set, its
   resolved part is exactly Phi(K_B). Therefore

       P_B=Phi(K_B)+sum_(K_B<=N<B)Cflux_(B-1-N,N).   (1)

4. The joint root formulation sets

       g_(q,r,N)=1+C_(2^q3^r)|F_N|^2,
       rho_(q,r,N)=g_(q,r,N)g_(q+1,r+1,N)
                           /[g_(q+1,r,N)g_(q,r+1,N)],
       h(z)=z-1-log z,
       Tcal_N=sum_(q,r>=0)integral[h(rho)-(rho-1)].  (2)

   Each finite prefix has only finitely many nonzero cells. Both
   resolved edges pad by exactly zero. For distinct states the exact
   identity is

       M_N=log(N+1)-Tcal_N.                        (3)

5. **[GAP 1: permanent joint payment.]** On unbounded original full-pd
   cuts B, prove

       Tcal_B>=log(B+1)-C(n,V).                    (4)

   This is unknown. Neither individual signs nor the resolution front
   supplies its logarithmic size. The inequality must retain the
   signed excess integral(rho-1) together with the nonlinear h term.
6. Conditionally, (4) bounds M_B; the retained consumers force a bounded
   orbit, contradicting divergence. Thus (4) would prove L528.

The hardest gap is whole-win equivalent relative to these consumers:
it implies the win, and if the win holds its hypothetical divergent H2
class is empty. No strictly weaker keystone or referee confirmation is
claimed. The unconditional identities themselves are not solutions.

## Exact relation to the packet payment

Write epsilon_B=M_B-P_B in[0,log4-1]. Combining (1) and (3) gives

    sum_(K_B<=N<B)Cflux_(B-1-N,N)
       =log(B+1)-Phi(K_B)-Tcal_B-epsilon_B.         (5)

Consequently (4) would pay the original packet triangle with one source
allowance. This identity carries Delta, Gamma0B, both packet curvatures,
D3 and reinsertion; none is separately discarded. The bounded change
of potential is charged once at the outer boundary, not once per cell.

At B=2m, the height bound x_t<(3/2)^B(n+1) gives a grid Q=B,R=m
resolving the entire prefix as soon as(n+1)(3/4)^m<1. At B=2m+1 the
sufficient ratio is(3/2)(n+1)(3/4)^m, also eventually small. Thus no
parity restriction on the cofinal cuts is needed. For the analogous
quinary estimate the factor is5/4. These are resolution estimates only.
The fixed formal shallow product in L10286 has a positive cell despite
the same height envelope; its exact successor equation fails.

## The finite-window comparison still needed

For any A<B, use a single root rectangle resolving both prefixes. On
the distinct-state source,

    Tcal_B-Tcal_A=log((B+1)/(A+1))-(M_B-M_A).        (6)

Every cell born beyond an old resolved edge has old value zero and its
new value is retained. For consecutive selected shallow-return windows
[A_j,A_(j+1)], a sufficient finite comparison would construct signed
charges e_j from the actual successor correlations so that

    Tcal_(A_(j+1))-Tcal_(A_j)
        >=log((A_(j+1)+1)/(A_j+1))-e_j,
    sup_J sum_(j<J)e_j <= C0(n,V).                 (7)

Their sum would bound M on those cuts. Choosing e_j to be the unknown
mass increment simply restates the gap; it is not a construction.
The complete successor substitution is supplied by
[[theory/g2_divergence/L10287_anchored_source_transport/_index|L10287's original and anchored four-density fluxes]].
Its bounded change H_N=uF_N-D_N exposes the zero-residue row selected
by full pd. The remaining comparison must pair the exact reset-row
transport with the inverse-density weight variation across these
windows, retaining the positive kernel

    h(z)=(z-1)^2 integral_0^1 t/[1+t(z-1)]dt.

[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/endpoint_curvature/mixed_roots/anchored_source|The anchored sketch states this unpaid weighted term, its certified local failures and the complete signed repair]].
That repair bounds the anchor correction; it does not supply (7).

The background, source, endpoints and new-cell contributions must stay
together. The source9 test shows why its signed excess cannot be
discarded, while its full h curvature pays that one cell. The product
control shows why concavity alone cannot extend the sign. The fixed
cycle shows why values of the same cell cannot be assumed summable as
a bounded correction; the differences in (6) are the actual boundary.

## Remaining necessary price and parallel open formulations

[[theory/g2_divergence/L4823_lag_collision_price_and_finite_lifts/_index|L4823 gives the necessary same-lag collision price]].
If E_N=integral|F_N|^4=2N^2-N+4Cpair_N and M_N<=C, then

    Cpair_N>=N^2 log(1+N)/(4C)-N^2/2+N/4.           (8)

The higher-order channel in
[[theory/g2_divergence/L10285_higher_order_endpoint_relations/_index|L10285]] does not evade this necessary global price.
It disproves exclusion of local weighted channels merely because a
four-row segment has no pair collision. The no-kick interval lemma
and growing-span pinning do not supply the lower bound in(8).

The full true-denominator remainder of L4846-L4847, the permanent
conditional-product supplier L4832 and the signed allowance L4828 remain
open at their filed scopes. They are alternatives, not premises proved
by(2). [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/endpoint_curvature/mixed_roots/audits|The failure analysis states which proposed shortcuts are false and what their repairs must retain]].
