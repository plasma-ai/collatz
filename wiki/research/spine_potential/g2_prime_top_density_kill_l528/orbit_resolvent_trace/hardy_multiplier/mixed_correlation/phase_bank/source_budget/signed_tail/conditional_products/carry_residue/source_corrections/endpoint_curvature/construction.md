---
name: research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/endpoint_curvature/construction
title: "The signed endpoint-curvature construction"
desc: "Every held identity, the exact arithmetic gap and a continuation using the original parity and packet weights."
tags: []
sources: []
created: 2026-10-28T04:45:00Z
updated: 2026-10-28T07:07:30Z
---

# The signed endpoint-curvature construction

***

The target is L528: a divergent positive shortcut ternary orbit cannot
have cofinally many full-pd cuts of bounded depth. Fix one positive
integer n for the entire argument, x_t=T^t(n), d_t=v2(x_t+1). A cut k
is full pd if d_(k+h)<=d_k+floor(2h/3) for every h>=0. H2(V) means
cofinally many such cuts with d_k<=V. Assume divergence and H2(V) for
the conditional sketch below. The orbit then has distinct states tending
to infinity.

All new results here are author-recorded. The
[[theory/g2_divergence/L4405_orbit_hardy_interpolation_criterion/_index|logarithmic-mass consumer]],
using [[theory/g2_divergence/L4404_integer_hardy_quotient_rationality/_index|integer Hardy-quotient rationality]],
also remains tier0: its focused examination is refutation-failed and
ungraded. It supplies no orbit mass estimate.

## The whole sketch

Keep the original graph and terminal

    F_N=sum_(t<N)s^t u^(x_t), m_N=s^N u^(x_N),
    Y_N=|F_N|^2, Q_N=s LF_N=F_N+m_N-u^n,
    M_N=integral log(1+Y_N).

The source reinsertion is exactly Q_N+u^n=F_(N+1). Both endpoint
monomials stay visible. The held links and missing input are as follows.

1. **Exact forcing, held.** Write
   E=sum_(x_t even)s^t u^(x_t/2) and
   O=sum_(x_t odd)s^t u^((x_t-1)/2). Then
   F_N=E(s,u^2)+uO(s,u^2) and
   Q_N=s[E(s,u)+u^2O(s,u^3)]. These use the same integer source
   and each actual successor, not merely an admissible parity word.
2. **Endpoint expansion, proved at author standing.**
   [[theory/g2_divergence/L4848_endpoint_phase_curvature_corrector/_index|L4848 factors the increment with the old-density weight alpha(Y)=2/(Y+2+sqrt(Y^2+4))]].
   At lambda=1 its endpoint harmonics converge uniformly for every N.
   O(log N) harmonics have total discarded error at most1/16 over the
   infinite history. The positive rational Catalan expansion retains
   every actual denominator, with another summable error allowance.
3. **Bounded corrector, proved at author standing.** Put
   Phi(Y)=(Y-sqrt(Y^2+4)+2)/2+log((sqrt(Y^2+4)+2)/4),
   P_N=integral Phi(Y_N). Then0<=M_N-P_N<=log4-1. With
   A_N=integral alpha(Y_N), H1_N=integral m_N alpha(Y_N) conjugate(F_N)
   and D_N^Phi=integral B_Phi(Y_N,Y_(N+1)), exactly
   P_(N+1)-P_N=A_N+2Re H1_N-D_N^Phi. The full new-density curvature
   B_Phi is nonnegative and is not dropped. Rational approximation of
   the gradient alone has total error at most1/64; curvature stays exact.
4. **[GAP 1: signed arithmetic payment.]** Prove, for one C(n,V), on
   unbounded original full-pd cuts B,

       sum_(N=0)^(B-1)[A_N+2Re H1_N-D_N^Phi]<=C(n,V).   (C)

   Its truth on the hypothetical divergent H2 source is unknown. The
   exact telescope does not establish its bound. All full-pd future
   restrictions, actual forcing and the fixed positive integer must
   enter a joint estimate of these signed terms.
5. **Conditional conclusion.** Equation(C) bounds P_B, hence M_B by
   one bounded corrector. The retained consumers then force a bounded
   orbit, contradicting the starting divergence assumption.

Relative to those consumers, the supplier on the divergent H2 class
is whole-win equivalent: if L528 holds the class is empty. No strictly
weaker keystone or independent referee confirmation is asserted. The
new operation is the exact removal of the harmonic tail with a bounded
change of potential. It does not reduce the magnitude of the missing
arithmetic bound by itself.

## Coupling the parity joining and packet reset

Define J_Phi(Y)=integral Phi(Y) and

    Z_F=|E(s,u^2)|^2+|O(s,u^2)|^2,
    Z_Q=|E(s,u)|^2+|O(s,u^3)|^2, U=C_3|Q|^2.

Concavity gives D2_Phi=J_Phi(Z_F)-J_Phi(|F|^2)>=0 and
D3_Phi=J_Phi(U)-J_Phi(|Q|^2)>=0. With
Delta_Phi=J_Phi(Z_Q)-J_Phi(Z_F) and
Psi_Phi=J_Phi(U)-J_Phi(Z_Q), the full identity is

    J_Phi(|Q|^2)-J_Phi(|F|^2)
       =Delta_Phi+Psi_Phi-D3_Phi+D2_Phi.              (P)

For the packet form use
[[theory/g2_divergence/L4841_nonlinear_reset_and_packet_transport/_index|the original even-chain packet labels and their terminal equations]].
Remove a finite initial even head only if all polynomials and all weights
are recomputed consistently. For the remaining Q, A_1 consists of the
odd-numbered halvings in each even chain, A_0 the even-numbered halvings,
and B the successors of odd inputs. Then

    Z_Q=|A_1+A_0|^2+|B|^2,
    U=|A_1|^2+|A_0+B|^2,
    S=|A_1|^2+|A_0|^2+|B|^2,
    R_10=2Re(A_1 conjugate(A_0)), R_0B=2Re(A_0 conjugate(B)).

Define Gamma_ij^Phi=integral alpha(S)R_ij and
K_ij^Phi=integral B_Phi(S,S+R_ij). The exact reset and the cube-root
symmetry of S give Gamma_10^Phi=0 and

    Psi_Phi=Gamma_0B^Phi-K_0B^Phi+K_10^Phi.           (R)

Thus(C) can be attacked through(P)-(R), together with the exact source
reinsertion. The separate Delta_Phi is essential: L4849 gives a
positive original-source joining at weak scale. There is no sign here
for its value at lambda=1.

For a head of L monomials, the scalar map z to Phi(|z|^2) has gradient
norm at most2(sqrt(2)-1)<1. Removing the head changes each potential
by at most L. Their telescoped difference is an outer corrector,
bounded independently of N. It is never an L charge for every window.
Alternatively, retain the head explicitly in U=C_3|Q|^2 and in every
weight. Equation(C) always concerns the unmodified original F_N;
interior terminal polynomials are not a finite initial head.

## The exact next estimate

The useful transport objects are the finite rational modes

    m_N^k F_N^j conjugate(F_N)^(j+k)/(2+Y_N)^(2j+k),

and the curvature integral with kernel
1/[sqrt(v^2+4)(sqrt(v^2+4)+2)], v=(1-t)Y_N+tY_(N+1).
The two-root alpha_e/alpha_o matrix and actual three-root product
denominators in L4848 carry these through P_2 and R_(3,b). Every weight
change, time phase, original u^n and m_N remains. The proposed next
operation is a joint transport estimate on the gradient and this
curvature over consecutive shallow-return windows, coupled to Delta
through(P). A favorable scalar weight average, separate term norm or
local sign cannot serve as that estimate.

[[theory/g2_divergence/L4849_original_endpoint_curvature_controls/_index|The cycle and completed-source controls test these distinctions exactly]].
They show persistent weight commutators, persistent curvature and a
positive first harmonic on source9. The complete signed telescope is
unrefuted; no outside mathematical input is required to attempt its
joint transport. The ternary3/4 and quinary5/4 factors distinguish spatial
sampling and sufficient root-resolution bounds; they do not by themselves
supply an interior correlation sign.

[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/endpoint_curvature/mixed_roots/construction|The mixed-root construction transports the complete packet expression at every dyadic level and gives an exact permanent root bank]].
On distinct-state sources it writes M_N=log(N+1)-Tcal_N. Its unresolved
lower bound Tcal_B>=log(B+1)-C(n,V) on original shallow cuts is exactly
the same sufficient payment as(C), with one outer corrector. The
time-window differences retain every new cell and the old background.
[[theory/g2_divergence/L10285_higher_order_endpoint_relations/_index|Higher-order endpoint channels distinguish ternary and quinary isolated signs]],
while [[theory/g2_divergence/L10286_mixed_root_curvature_banks/_index|the full-bank controls refute a generic rectangle sign and the original-source linearized shortcut]].
These are author-level identities and finite controls, not a supplier.

The coherent-lift weighted remainder in the
[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/construction|parallel source-correction representation]]
remains open. Its unweighted relation counts do not bound the different
true denominators. Neither the complete-product bound L4832 nor the
particular allowance L4828 is proved by(C), and their stronger trial-space
requirements have no converse established here.

## Integrality and controls

The scalar corrector also works on formal tapes, signed cycles and
quinary prefixes; it cannot alone prove the Collatz target. A successful
estimate(C) must use the one original positive integer, not a family of
completed seeds or an independent-phase surrogate. The exact old/new
endpoint equations include the ternary time factor s^(2-N).

Each tested bounded source has a period denominator and may have its own
finite allowance. Consequently a finite positive window is compatible
with(C). The fixed1,2 cycle refutes unsigned substitutes for(C), while
the full curvature formula allows its bounded mass. The signed positive
cycles also remain allowed. No finite quinary computation asserts
quinary divergence or boundedness.
