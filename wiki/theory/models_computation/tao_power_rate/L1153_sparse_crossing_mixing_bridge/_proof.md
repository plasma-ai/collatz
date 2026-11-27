---
name: theory/models_computation/tao_power_rate/L1153_sparse_crossing_mixing_bridge/_proof
title: "Proof of the sparse-crossing mixing bridge"
desc: "Predictable drift bounds, uniform overshoot moments, and a many-triangle discount turn (SC) into joint exponential Fourier decay."
tags: []
sources: []
created: 2026-10-24T10:51:25Z
updated: 2026-10-24T10:51:25Z
---

# Proof of the sparse-crossing mixing bridge

***

This proves the implication [[theory/models_computation/tao_power_rate/L1153_sparse_crossing_mixing_bridge/_index|L1153]], with
[[theory/models_computation/tao_power_rate/L1152_sparse_crossing_budget/_index|L1152]] as its explicit unproved hypothesis. Definitions are
in [[theory/models_computation/tao_power_rate/notation|the notation page]]. The first section is an
unconditional fixed-number corollary of [[theory/models_computation/tao_power_rate/L1151_fixed_crossing_depth_budget/_index|L1151]];
the second replaces its fixed-number input by (SC).

## 1. A bounded number of crossings

**Proved conditional only on the classical Subspace Theorem used above.**
Let W_n be the number of white marked points (b_j=3) up to j=floor(n/2).
Let R_n count the triangles entered by Tao's stopped exploration: after a
black entry, wait until the marked walk first rises above that triangle's
top, then look for the next black entry. For every fixed R there are
C_R,c_R>0 such that, uniformly in primitive xi and for all sufficiently large n,

    P(W_n <= n/200 and R_n<=R) <= C_R exp(-c_R n).     (F)

Here is a stopped-process proof, to avoid conditioning on the future number
of triangles. Write the iid holding increments as (J_k,L_k), with mean
(4,16) and an exponential moment near zero. These facts follow directly from
P(b=3)=1/4: if M(v)=E exp(v b), their joint moment generating function is

    E exp(u J+v L)
       = (exp(u+3v)/4) /
         (1-exp(u)*(M(v)-exp(3v)/4))

near (0,0). Let K be the first marked index whose horizontal sum exceeds
floor(n/2); K<=floor(n/2)+1. Before increment k, set I_k=1 if its starting
point is in a currently explored crossing, opening a crossing when the
starting point is black. Continue that crossing through the first increment
whose endpoint lies above its top. Set I_k=0 otherwise, including at the
artificial starting point (0,0). These indicators are predictable. Every
I_k=0 other than the first starts at a white marked point.

The first n/2+1 increments have total height at most Bn except with
exponentially small probability, for fixed sufficiently large B. Every entered
top is at most n log_2(3) above its entry, so all tops then have span O(n).
On R_n<=R, the fixed-depth budget of L1151, with error (log 2)n/1000, bounds the sum of remaining vertical
depths by (log_2(3)+1/1000)n. The sum of L_k over I_k=1 is at most those depths
plus R times the largest holding height. With an additional exponentially
small exception (whose rate may depend on R),

    sum_(k<=K) I_k L_k <= (log_2(3)+2/1000)n.        (V)

Since E[L-(4-1/10)J]=4/10>0, for a sufficiently small lambda>0,

    E exp(-lambda*(L-(4-1/10)J)) < 1.

The corresponding predictable exponential supermartingale, stopped at K,
shows that sum I_k(L_k-(4-1/10)J_k) >= -n/1000 outside an exponentially small
event. Thus (V) implies

    sum I_k J_k <= (log_2(3)+3/1000)n / 3.9 < 0.408n.

The full horizontal sum exceeds floor(n/2), so for large n the uncovered
horizontal sum is at least 0.09n. Since E J=4, the same argument with
E exp(lambda'*(J-8))<1, selected by 1-I_k, gives

    sum (1-I_k)J_k <= 8 sum (1-I_k) + n/1000

outside an exponentially small event. Consequently sum(1-I_k)>0.011n, and
W_n>=sum(1-I_k)-1>n/200 for large n. All probability estimates are made before
intersecting with R_n<=R; there is no independence assertion after that
conditioning. This proves (F).

The contribution of paths with R_n<=R to Tao's paired majorant is therefore
at most C_R exp(-c'_R n). This conclusion is uniform in the size twist, since
that twist disappears upon conditioning on the pair sums.
## 2. The sparse-chain implication

One can reduce delta in (SC) as needed.
The only additional estimate needed to extend Section 1 to delta n
crossings is a uniform exponential moment for their overshoots. If L is a
positive integer holding height, S_k its partial sums, and
T_d=min{k:S_k>d}, then for r>=1

    P(S_(T_d)-d>=r)
      <= sum_(t=0)^d P(the renewal visits t) P(L>=d-t+r)
      <= sum_(u=0)^infinity P(L>=u+r)
      <= C exp(-c r),                              (O)

uniformly in the integer d>=0. A strictly increasing renewal visits each t
at most once. This proves E exp(lambda*(S_(T_d)-d))<=M for fixed lambda>0
and M<infinity, uniformly in d. At every black entry the future holding
increments are fresh, so the conditional bound holds for successive explored
crossings. Padding by zero if no further entry exists gives

    E exp(lambda * sum of the first r overshoots) <= M^r.

For r<=delta n, choosing delta small enough therefore makes the sum at most
zeta n outside an exp(-c n) event, for any fixed zeta>0. A last crossing cut
off by the horizontal horizon is bounded by its full subsequent overshoot;
extending that crossing for this upper bound does not resample the walk.

Under (SC), the covered vertical sum is consequently at most
(c_s/log 2+zeta)n, with exponentially small failure. Since c_s/log 2<2,
choose zeta and kappa>0 sufficiently small that

    (c_s/log 2+2zeta)/(4-kappa) < 1/2.

The two predictable supermartingales of Section 1 then give W_n>=c_1 n on
R_n<=delta n outside an exp(-c_2 n) event, for some positive c_1,c_2.

For R_n>=delta n use the [[../library/tao_2019_almost_all_orbits/black_triangle_geometry|stopped-crossing white-point lemma from Tao's Section 7]]. Its stopped-process induction gives, in the present
notation and up to a fixed starting-point factor,

    E[1_(R_n>=r) exp(-W_n)] <= C exp(-c_3 r).        (M)

This part uses only the separated-triangle geometry, for a sufficiently small
fixed epsilon. At any black entry there is a uniform positive probability
that the top exit is a white marked point. To see why the constant is uniform,
Chernoff bounds for the holding increments put the horizontal exit displacement
at most 0.30d with probability tending to one as d grows. By (O), a sufficiently
large fixed bound on the vertical overshoot also has uniformly high
probability. The top of the triangle extends at least d log 2/log 9
horizontally from the entry, and log 2/log 9>0.30. Thus for large d the exit
stays over the top with a bounded overshoot with probability bounded below.
The finitely many bounded d are handled by a fixed finite
positive-probability sequence of holding increments. Choose epsilon so the
triangle separation and its distance from the right boundary exceed the
resulting bounded distance. Induction over entries then discounts exp(-W_n)
by a constant at every completed crossing, giving (M). No arithmetic
separation assumption is added at this step.

For q=epsilon^3 in (0,1), Holder's inequality yields

    E[1_(R_n>=r) exp(-q W_n)]
      <= (E[1_(R_n>=r) exp(-W_n)])^q
      <= C^q exp(-q c_3 r).

With r=floor(delta n), this is exponentially small. The preceding estimate
on R_n<=delta n controls the other part. Hence

    E exp(-epsilon^3 W_n) <= C exp(-gamma n),

which is the paired majorant needed for (H), uniformly in the size twist.
The already repaired density reduction then gives the power-density conclusion,
conditionally on (SC). This is a complete conditional route, with (SC) as its
single arithmetic gap; neither (SC) nor (H) is asserted unconditionally.

## Controls and integrality

Negating xi leaves black membership unchanged, so the mixing assertion is
consistent with 3x-1. It concerns integer residue laws and marked random
walks, with no restriction on a single positive orbit. The subsequent density
argument uses positive integer cylinders and inverse-orbit counting. Its
5x+1 counterpart fails at positive drift and at the entropy needed for the
Fourier-to-oscillation transfer.
