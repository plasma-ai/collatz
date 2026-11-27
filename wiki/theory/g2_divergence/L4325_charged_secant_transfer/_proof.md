---
name: theory/g2_divergence/L4325_charged_secant_transfer/_proof
title: Charged secant transfer for distinct first and zero rows — proof
desc: |
  Charged secant transfer for distinct first and zero rows.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# Charged secant transfer for distinct first and zero rows — proof

***

All rows and values below belong to one positive source z>=2. Write
Q for dyadic precision divided by full primitive coefficient height.
A small raw coefficient norm does not by itself bound the relative error
after cancellation of values.

Write P_t=3^O_t/2^t and C_t=z+E_t/3^O_t, so z_t=P_t*C_t.
For u<v with z_u!=z_v put

    h(u,v)=(P_u-P_v)/(z_u-z_v).

Direct substitution gives the exact identity

    h(u,v)=1/C_u + z_v*(C_v-C_u)/(C_u*C_v*(z_u-z_v)).   (1)

For a canonical bank in
[[theory/g2_divergence/L4316_two_failure_fork_precision/_index|L4316's original-prefix convention]], let h_i1 be the secant of its depth-one
values at a+d,b+d, and h_i2 that at b+d,c+d. The latter agrees
with the secant of the next odd exits, because both values and
both P's are multiplied by 3/2. With e_i=F_i(z),

    F_i,A/e_i=(3h_i1-h_i2)/2,
    kappa_i/e_i=(h_i1-h_i2)/2.                         (2)

For J=sum_i (u_i*F_i+t_i*K_i), let e=sum_i u_i*e_i!=0.
The EXACT leading-coefficient ratio is

    J_A/e = sum_i e_i/(2e) *
              [(3u_i+t_i)h_i1-(u_i+t_i)h_i2].          (3)

For a reference L>=z set

    delta=max_i,j |h_ij-1/L|,
    W=sum_i |e_i|*(|3u_i+t_i|+|u_i+t_i|)/(2*|e|).

The weights in (3) sum to one, hence

    |J_A/e-1/L| <= delta*W.                            (4)

This explicitly charges both the zero-row coefficients and value
cancellation. It is not a statement about the unweighted maximum
of the single-bank errors. The purely algebraic convergence inference
has a simple counterexample: for rational L>z and
epsilon=1/z-1/L, take h_1=1/L+epsilon/N, h_2=1/L and weights
(N,1-N). Both h's tend to 1/L, their weights sum to one, but the
weighted value is identically 1/z. These auxiliary secants are not
asserted to come from a hypothetical actual H2 orbit; they refute
the uncharged convergence inference, not its possible stronger
orbit-specific replacement. Let R=L/(L-z+1). The function
D(r)=|r|+|1-zr| is (z+1)-Lipschitz and D(1/L)=1/R. Since the
primitive odd evaluation is at least one, (4) implies

    Q(J) <= R/[1-(z+1)*R*delta*W]                     (5)

whenever the denominator is positive. If delta*W -> 0 with the
same finite L, then limsup Q(J)<=R. This is a proved conditional
calibration of first-failure/zero-row mixtures, not a bound on
all second-failure mixtures and not a supplier or L528 proof.

On a hypothetical divergent source, [[theory/spine_potential/L683_garcia_tal_floor/_index|L683's reciprocal-sum premise]],
at its author standing, gives finite sum 1/z_t. The recursion
C_(t+1)=C_t on a one branch and C_t*(1+1/z_t) on a zero branch
then gives finite L=lim C_t. Alternatively, (4)--(5) can be
read with finite L as an explicit assumption, without that import.
For all endpoints at least N, put tau=L-C_N and

    B_N=max(z_v/|z_u-z_v|)

over the secants used. Equation (1) gives

    delta <= tau/(z*L) + tau*B_N/z^2.                 (6)

Thus the sufficient charged smallness input is
W*tau*(1+B_N)->0. H2's chronological residue selection controls
dyadic differences, not this relative real separation or W.
Neither a bound for B_N nor the required weighted smallness has
been proved. The existence of finite L alone does not supply it.

The shared evidence `util/secants.py` checks (1)--(4) exactly on both the
cost-22 mixture in [[theory/g2_divergence/L4321_joint_zero_completion/_index|L4321]] and the fully completed square of
[[theory/g2_divergence/L4323_three_bank_square_completion/_index|L4323]], using the common finite reference L=C_53. Both fail
the smallness condition for (5); neither is a counterexample
to that conditional estimate. For the completed square W is
greater than 7*10^17, showing why a small individual secant error
cannot be substituted for the charged error. The finite reference
C_53 is not represented as C_infinity of the convergent orbit.

This is a direct transfer for the stated first-failure/zero-row scope.
No bound for B_N or W is supplied by the argument. The quantitative
smallness condition remains an extra assumption, not an implication of H2.
