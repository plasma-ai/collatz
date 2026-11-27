---
name: theory/g1_tower/L3287_coupled_phase_pade_moments/_proof
desc: |
  Consecutive geometric nodes parametrize cancellation; uniform real
  estimates prove eventual point-alignment rank and positive coefficients.
tags: []
sources: []
created: 2026-10-26T18:50:12Z
updated: 2026-10-26T18:50:12Z
---

# theory/g1_tower/L3287_coupled_phase_pade_moments/_proof

***

Fix a>=3 odd, q=a/2, z=4/a, w0=z^3, and

    g_r(w)=sum_(u>=0) q^(-ru-3u(u+1)/2)*w^u,  r=0,1,2,
    c_r=(z/q)^r,  F(z)=sum_r c_r*g_r(w0).

These series converge in both the real and 2-adic completions at every
rational argument. Their values in the two completions are not equated.
Set rho=-F(z)/a in Z_2; every summand is 2-adically integral at w0.
For the three-phase exponent
phi(3u+r)=3u(u+1)/2+r(u+1), splitting the series by r gives

    F(z)=sum_(j>=0) z^j*q^(-phi(j)).

Thus rho is precisely the calibrated three-phase seed, with every
phase retained.
All auxiliary polynomials have rational coefficients, and the order of
the zero series is infinity. The identity

    g_r(q^3*w)=1+q^(-r)*w*g_r(w)

gives, for every integer k>=0,

    g_r(w0)=a_(r,k)+b_(r,k)*g_r(w_k),
    w_k=w0*q^(-3k),
    b_(r,k)=q^(-rk)*w0^k*q^(-3k(k+1)/2),
    a_(r,k)=sum_(j=0)^(k-1) q^(-rj)*w0^j*q^(-3j(j+1)/2).

For R=P_const+sum_r P_r*g_r, point alignment
P_r(w_k)=theta*c_r*b_(r,k) therefore gives

    R(w_k)=P_const(w_k)-theta*sum_r c_r*a_(r,k)-a*theta*rho.

The right-hand side is a rational linear form in the one seed. Clearing
both coefficient denominators and dividing by the full integer content
gives its primitive integer form; dyadic valuation changes under that
division and must be recomputed.

## Exact moment parametrization

Take D0=D-1 and 0<=delta<=3D, so N=4D-delta. For
r=0,1,2 and d=0,...,D write e=3d-r, x_e=q^e and

    s_(r,d)=q^(rd-3d(d-1)/2),
    W_e=product_(f=-2,...,3D;f!=e)(x_e-x_f).

For j>=D, the coefficient contributed by p_(r,d)*w^d*g_r is

    q^(-3j(j+1)/2) * p_(r,d)*s_(r,d)*x_e^j.

Thus its cancellation conditions are moments at the 3D+3 consecutive
nodes q^(-2),q^(-1),...,q^(3D). Their complete solution is

    p_(r,d)=h(x_e)/(W_e*s_(r,d)*x_e^D),
    degree(h)<=delta+2.

Indeed, for m distinct nodes, sum_e x_e^j*h(x_e)/W_e=0 whenever
j+degree(h)<=m-2, by polynomial interpolation. Here j ranges from
0 to 3D-delta-1. These are independent Vandermonde rows, so the
displayed solution space has exactly the required dimension delta+3;
there are no missing solutions. P_const is then determined by the
first D coefficients. The only remaining conditions are the two
point-alignment linear functionals on h. In the unique-form case
delta=0, the entire construction is a 2-by-3 system for one quadratic,
regardless of D.

The derivative product is explicit:

    W_e=(-1)^(3D-e) q^(3De-(e^2+e+6)/2)
             *product_(j=1)^(e+2)(q^j-1)
             *product_(j=1)^(3D-e)(q^j-1).

This exposes every denominator. It is not permissible to discard the
odd numerator factors of these products or the final primitive content.

## Cofinal rank and sign


The moment formula also proves two cofinal assertions. They concern
the new point-aligned form, not the original Hankel determinant or its
short-squarefree supplier. Let k>=0, delta=0, and D+k tend to infinity.
The point-alignment system eventually has rank two. Normalize its
quadratic h to be monic. Then

    h(Y) -> (Y-q^(-1))*(Y-q^(-2)).

Here and below q=a/2, a>=3 odd, is fixed. To prove this with all
constants uniform in D,k, let

    C_infinity=product_(j>=1)(1-q^(-j))>0.

Positivity follows because sum_j q^(-j) converges, so the sum of
log(1-q^(-j)) converges after deleting finitely many initial terms.

Factoring powers of q from W_e gives

    |W_e|=q^((9D^2+3D+e^2+3e)/2)*C_e,
    C_infinity^2<=C_e<=1,
    sign(W_e)=(-1)^(3D-e).

Write ||h|| for the coefficient 1-norm. Define K_r=q^(rD)/W_(-r)
and E_r(h)=P_r(wk). Direct substitution
in the moment formula gives, on polynomials h of degree at most two,

    E_r(h)/K_r = h(q^(-r))+O_q(q^(-3(D+k)))*||h||.

For completeness, the coefficient of h(q^(3d-r)), d>=1, is bounded
in magnitude by a fixed constant times

    q^(-3d^2+(2r-6-3(D+k))d) * z^(3d).

Multiplying by a monomial of degree at most two still leaves a
summable q^(-3d^2+O_q(d)) majorant, with the common factor
q^(-3(D+k)). This proves the uniform error estimate.
After dividing the rth alignment equation by K_r, it is

    E_r(h)/K_r - tau_r*E_0(h)/K_0=0,
    tau_r=(z/q)^r*q^(-r(D+k))*W_(-r)/W_0,
    r=1,2.

The last ratio has sign (-1)^r and magnitude bounded above and below
by positive constants independent of D. The two equations therefore
converge to evaluation at q^(-1) and q^(-2). On the constant and
linear coefficients of a monic quadratic the limiting determinant is
q^(-2)-q^(-1)!=0. Hence rank two, a unique monic solution, and the
displayed coefficientwise limit all hold eventually.

More precisely,

    h(q^(-r))=tau_r*h(1)+O_q(q^(-3(D+k))).

Since h(1) tends to a positive number, the signs at 1,q^(-1),q^(-2)
are eventually +,-,+. The roots of h then lie one in each interval
(q^(-2),q^(-1)) and (q^(-1),1). The endpoint signs need not alternate
for small parameters:
at D=2,k=0 they are +,+,+. The conclusion is cofinal, not uniform
over those initial parameters.

The final primitive linear form also eventually has both coefficients
of the same sign for the plus map. This follows from a real remainder
estimate, not from identifying the real and 2-adic values. Uniform
boundedness of the monic h coefficients gives

    sum_(r,d)|p_(r,d)/K_0| <= C_q*q^(2D).

One direct bound for each summand is a constant times
q^(2D-3Dd-3d^2+4d), whose sum is uniformly bounded after removing
q^(2D). Since R starts at order 4D and
q^(-r(j-d)-3(j-d)(j-d+1)/2)<=q^(-3(j-D)^2/2) for j>=4D,

    |R(wk)/K_0| <= C_q*q^(2D-27D^2/2)*w0^(4D)*q^(-12Dk).

The remaining geometric tail is uniformly bounded because
w0*q^(-9D)<=8*q^(-12)<1. Also
theta=K_0*(h(1)+o(1))/b_(0,k), with
b_(0,k)=w0^k*q^(-3k(k+1)/2). Consequently

    |R(wk)/theta|
       <= C_q*w0^(4D+k)
          *q^(2D-27D^2/2-12Dk-3k(k+1)/2) -> 0.

In the real completion the raw form is

    (R(wk)-theta*F(z)) - a*theta*X,

where F(z)>0. Its coefficient ratio tends to F(z)/a>0, so after
a common sign change both primitive integer coefficients are positive
for all sufficiently large D+k. The sign-minus transport reverses the
slope, as it must; it supplies no exclusion of the positive 3x-1
fixed point. These analytic rank and sign statements do not provide
the required bound on the final primitive coefficient height.
