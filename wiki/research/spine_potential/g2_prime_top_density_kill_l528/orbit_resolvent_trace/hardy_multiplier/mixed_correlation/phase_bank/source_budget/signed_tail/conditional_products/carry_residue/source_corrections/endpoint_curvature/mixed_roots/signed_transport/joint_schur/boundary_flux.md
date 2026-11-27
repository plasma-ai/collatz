---
name: research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/endpoint_curvature/mixed_roots/signed_transport/joint_schur/boundary_flux
title: "Interior ordinary integrality and the unpaid boundary flux"
desc: "Distinct positive integer exponents give uniform interior mass, while an exact complete curvature integral retains the unresolved native boundary cost."
tags: []
sources: []
created: 2026-10-29T00:21:11Z
updated: 2026-10-29T00:21:11Z
---

# Interior ordinary integrality and the unpaid boundary flux

***

Coordinate pinning can miss a large mode. The radial formulation measures
all modes through a positive curvature integral, with no dropped
complement and no flattened weight. It also makes explicit one use of
positive ORDINARY integrality which a generic torus matrix does not supply.

Fix one positive ordinary source n, x_t=T_3^t(n), and assume divergence.
Set D_N(s)=sum_(t<N)s^t. All circle integrals use normalized Haar measure.
For 0<=r<=1 put

    F_N(s,z)=sum_(t<N)s^t z^(x_t),
    alpha_N(s)=1+|D_N(s)|^2,
    W_N(r)=integral_(s,u) log(alpha_N(s)+|F_N(s,ru)|^2).

Under the assumed divergence the states are distinct: a repeated state
in a deterministic orbit would give an eventually periodic orbit.
Because the x_t are DISTINCT POSITIVE INTEGERS,

    sum_(t<N) r^(2x_t) <= r^2/(1-r^2),  0<=r<1.

This estimate is not supplied for arbitrary 2-adic or rational states.
Moreover

    a_N:=integral_s log alpha_N <= log4,

by multiplying by |1-s|^2, using (1-s)D_N=1-s^N and Jensen. The elementary
inequality alpha+|F|^2<=alpha(1+|F|^2), followed by Parseval and Jensen,
therefore gives the uniform interior bound

    0<=W_N(r)<=log4-log(1-r^2).                        (R3)

This is genuine all-N control at each fixed interior radius. It uses no
H2 hypothesis and applies equally to any injective native-five orbit.
It does not give a uniform bound as r increases to 1.

## The exact complete boundary cost

Define

    kappa_N(s,z)=alpha_N(s) |partial_z F_N(s,z)|^2
                /(alpha_N(s)+|F_N(s,z)|^2)^2.

It uses the complete changing density, squared, and retains every source
term and cross term through F_N and its derivative. Direct differentiation
gives

    Delta_z log(alpha_N+|F_N|^2)=4 kappa_N.

The function is smooth on the closed disk since alpha_N>=1. Integrating
its radial Laplacian proves, with ordinary plane area dA and normalized
Haar ds,

    W_N(1)=a_N+K_N,
    K_N=(2/pi) integral_s integral_(|z|<1)
                      log(1/|z|) kappa_N(s,z) dA ds.  (R4)

In particular K_N is nonnegative. At any fixed 0<r<1 the remaining radial
flux is exactly

    W_N(1)-W_N(r)
       =(2/pi) integral_s integral_(r<t<1) (1/t)
                         integral_(|z|<t) kappa_N(s,z) dA dt ds. (R5)

The equality can be derived by integrating
r W_N'(r)=(2/pi) integral_s integral_(|z|<r) kappa_N dA ds.
This also checks every constant in (R4). For a monomial F=z^n, alpha=2,
the radial derivative is 2n r^(2n-1)/(2+r^(2n)); the formula agrees
exactly and gives W_N(1)-a_N=log(3/2), independently of n.

Consequently a source-dependent bound on K_(N_j), or on the flux (R5)
from any one fixed r to 1, would prove the desired bound on original H2
cuts. Conversely W_(N_j) bounded bounds K_(N_j). This repair has exposed a
positive weighted curvature cost; it has not produced a weaker keystone
or paid that cost. At the held consumer standing it is again equivalent
to the missing L528 estimate.

## The interior-to-boundary inference fails without the native map

One might hope (R3), the unchanged positive head and the bounded-depth
condition would force uniform tightness of (R4) near the boundary. They
do not, without using the native map in an additional way. Here is an
exact counterexample to THAT inference, with unit coefficients and one
fixed integer sequence, unlike the rational packet of L10304.

Take x_t=2^t, t>=0, with head x_0=1. These are distinct positive integers.
Their depths v2(x_t+1) are zero for every t>=1, so the formal full-pd
depth inequality holds from every t>=1 with V=0. This sequence is
explicitly NOT a native ternary orbit: T_3(2)=1 rather than 4.

For F_N=sum_(t<N)s^t u^(2^t), orthogonality and uniqueness of unordered
two-power sums give

    integral |F_N|^2=N,
    integral |F_N|^4=2N^2-N.

For Y=|F_N|^2, its contribution on Y>=N/2 has expectation at least N/2.
Cauchy--Schwarz then gives

    measure{Y>=N/2} >= N^2/[4(2N^2-N)] >= 1/8,
    W_N(1) >= (1/8) log(1+N/2) -> infinity.           (R6)

Its uniform interior bound is still exactly (R3). For example the flux
in (R5) from r=1/2 is at least

    (1/8) log(1+N/2) - log(16/3),

which tends to infinity. Thus positivity, ordinary integer exponents,
injectivity, an unchanged source head, the depth inequality and uniform
interior control together leave the boundary cost unpaid. This is not a
counterexample to L528 because the native recurrence is absent. It shows
precisely where that recurrence still has to enter the radial repair.

Even elementary one-step radial comparisons have no fixed native sign:
at N=1, W_1(n;r)=log(2+r^(2n)). A positive odd ternary step increases n
and lowers this interior mass, whereas a positive even step does the
opposite. Their boundary masses are both log3. The native parity and
the complete cross terms must be used quantitatively; subharmonicity
alone does not supply the required coupled cancellation.

**Finite checks.** The shared evidence checks the dyadic second/fourth moments
exactly for N=1,2,4,8,16,32,64 and explicitly rejects that sequence as
native. It checks five exact monomial normalizations of (R5). It also
evaluates the full true-weight curvature for all 12 original fixtures
and controls at s=(3+4i)/5, u=i, verifying

    F_new=u^n+s F_shift,
    partial_u F_new=n u^(n-1)+s partial_u F_shift,
    D_new=1+s D_shift.

The very large original states are kept as integer derivative coefficients;
only their root-of-unity phase is reduced. No large exponent or original
head is replaced by a new source. These exact point values test the
implementation and are not estimates of the area/Haar integrals in (R4).

## The remaining native input

Write the even and odd endpoint polynomials as E and O. The two genuine
spatial restrictions are

    F_old(s,z)=E(s,z^2)+z O(s,z^2),
    F_shift(s,z)=E(s,z)+z^2 O(s,z^3).

These encode the actual ternary arithmetic, unlike the dyadic sequence.
The squared inverse-density denominator in kappa couples E and O; no
branchwise change of variables separates it into two independent positive
costs. Dropping those cross terms would undo the joint
construction. Reintroducing the original head couples this curve cost to
the head cost, just as in the original determinant. [[theory/g2_divergence/L10301_head_curve_cancellation/_index|The source-4 cancellation]] forbids
paying those two costs separately by uniform cumulative constants.

The exact missing input is a source-dependent bound for the COMPLETE
flux (R5) on the original shallow full-pd cuts, using these two native
restrictions and the same n. No sign, contraction, boundary tightness or
Carleson estimate with those hypotheses has been proved here. The generic
countertests do not rule one out. Radial subharmonicity
supplies no credible quantitative estimate of its own for that input.

The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/endpoint_curvature/mixed_roots/signed_transport/evidence/_index|shared exact evidence]] retains all finite inputs and controls.
