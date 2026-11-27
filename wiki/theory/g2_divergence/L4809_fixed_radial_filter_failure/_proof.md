---
name: theory/g2_divergence/L4809_fixed_radial_filter_failure/_proof
title: "Fixed radial moment order fails even on the positive cycle \u2014 proof"
desc: "On source 1 the best fixed-degree polynomial resolvent lower bound tends to zero, although the actual resolvent is uniformly positive at each positive scale."
tags: []
sources: []
created: 2026-10-27T11:50:00Z
updated: 2026-10-27T11:50:00Z
---

# Fixed radial moment order fails even on the positive cycle — proof

This proves [[theory/g2_divergence/L4809_fixed_radial_filter_failure/_index|L4809]]. All torus measures are normalized. The proof is author-recorded; no independent review is claimed.

## Fixed radial degree on the cycle

It would be incorrect to assume that a fixed Gauss/Radau order can be
carried to arbitrarily large N merely because it gives a good finite
certificate. This fails already on the complete positive cycle 1,2.

For N=2m on that cycle,

    F_(2m)=(u+s u^2) D_m(s^2),    D_m(z)=sum_(j<m) z^j.

The integer covering (s,u)->(s^2,su) preserves joint Haar measure. Thus
Y_N has the distribution U|D_m(z)|^2, with U=|1+w|^2 and z,w independent
circle coordinates. Its exact moments are

    E Y_N^r = binomial(2r,r) L_r(m),
    L_r(m)=sum_(k=0)^(r-1) (-1)^k binomial(2r,k)
                     binomial((r-k)m+r-1,2r-1),             (P2)

where a binomial with upper entry below its nonnegative lower entry is
zero. The formula follows by extracting the middle coefficient of
(1-z^m)^(2r)/(1-z)^(2r), and is valid at every m>=1.

Let X_N=Y_N/N^2 and nu_N(dx)=N*x*law(X_N)(dx). This is a probability measure
because E Y_N=N. Its r-th moment tends to b_(r+1), where for r>=1

    b_r=2^(1-2r) binomial(2r,r)/(2r-1)!
          *sum_(k=0)^(r-1)(-1)^k binomial(2r,k)(r-k)^(2r-1).

The limiting measure nu has infinite support in (0,1). One direct proof,
which also avoids inferring positivity from a numerical Hankel matrix, is
to set the angle of z to y/m. Then

    |D_m(exp(iy/m))|^2/m^2 -> sinc(y/2)^2,
    X_N -> (U/4)*sinc(y/2)^2,

and the measure N*X_N*dtheta/(2*pi) tends, after averaging U, to

    [U*sinc(y/2)^2/(4*pi)] dy.

On |y|<=pi*m the integrand is bounded by a constant times
min(1,y^(-2)); hence dominated convergence applies. The continuously
varying U gives positive mass on every interior subinterval of (0,1).
Consequently every finite Hankel matrix
H_d=(b_(i+j+1))_(0<=i,j<=d) is positive definite.

The best resolvent lower bound furnished by a polynomial q(X_N) of fixed
degree at most d is

    L_(N,d)(lambda)=v_N^T G_N(lambda)^(-1) v_N,
    (v_N)_i=E X_N^i,
    (G_N)_ij=E X_N^(i+j)+lambda*N^2 E X_N^(i+j+1).           (P3)

This follows by maximizing 2 E q-E[(1+lambda Y_N)q^2]; it is also the
Gauss rational bound of order d+1. As N tends to infinity,

    v_N -> e_0,       G_N(lambda)/N -> lambda H_d,
    N L_(N,d)(lambda) -> (H_d^(-1))_00/lambda,  lambda>0.     (P4)

Thus this entire fixed-degree radial trial class has resolvent lower bound
tending to zero at every fixed positive lambda. Its best loss bound tends
to one. Scaling the variable from Y_N to Y_N/N or Y_N/N^2 does not change
the class of polynomials of degree at most d.

The actual resolvent stays positive. On the same cycle,
Y_N<=4/sin^2(theta_s), and elementary circle integration gives

    E(1+lambda Y_N)^(-1)
       >=1-2*sqrt(lambda)/sqrt(1+4*lambda)>0.                 (P5)

At lambda=1 the lower bound is 1-2/sqrt(5). In particular a fixed number of
radial moments cannot furnish the required uniform small-lambda loss
bound, even for the simplest permitted source. Taking a degree depending
on lambda but bounded in N at that fixed lambda has the same defect.
This refutes that implementation of uniform resummation, not growing
moment order and not a general analytic supplier.

The shared evidence checks the exact cycle moments against independent graph
multiplication and evaluates the rational Gauss bounds at several N.
The limiting argument above, not a table, proves the fixed-degree failure.
Growing radial degree is outside the excluded class.
