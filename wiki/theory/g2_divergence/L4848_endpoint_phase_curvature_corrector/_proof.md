---
name: theory/g2_divergence/L4848_endpoint_phase_curvature_corrector/_proof
title: "Proof of L4848"
desc: "Exact endpoint factorization, uniform rational weights and the bounded curvature corrector."
tags: []
sources: []
created: 2026-10-28T04:45:00Z
updated: 2026-10-28T04:45:00Z
---

# Proof of L4848

***

All integrals use normalized Haar measure. The scalar calculations apply
to every complex F and every unit m. The graph polynomial is used only
when summing successive increments with the same original terms.

## Exact endpoint phase

For lambda>0 put

    Y=|F|^2, A=1+lambda(Y+1),
    D_lambda=sqrt(A^2-4lambda^2 Y),
    c=(A+D_lambda)/2, beta=lambda conjugate(F)/c.

The quadratic c+lambda^2Y/c=A gives

    1+lambda|F+m|^2=c|1+beta m|^2.                     (1)

Writing B=1+lambda Y, the identity
D_lambda^2-(B-lambda)^2=4lambda shows c>B. Define

    G_N(lambda)=integral log(c_N/(1+lambda Y_N)),
    Xi_N(lambda)=2Re integral log(1+m_N beta_N).

Then G_N(lambda)>0 and the exact logarithmic increment is G_N+Xi_N.
An auxiliary unit phase v has mean log(1+lambda|F+vm|^2)=log c;
this is a comparison only, with its complete signed correction Xi kept.

For Y>0, r=|beta|<1 satisfies r+r^-1=A/(lambda sqrt(Y)). The latter
expression is minimized at Y=(1+lambda)/lambda. Therefore

    r<=q_lambda=(sqrt(1+lambda)-1)/sqrt(lambda).

At Y=0, beta=0. For 0<lambda<=1 this is at most sqrt(2)-1<5/12<1/2.
The power series for log(1+z) now converges absolutely and uniformly:

    Xi_N=2Re sum_(k>=1)(-1)^(k+1) integral(m_N beta_N)^k/k.

The tail after H is bounded by 2q_lambda^(H+1)/((H+1)(1-q_lambda)).
With lambda=1 and H_N=2ceil(log_2(N+1))+6 this is at most

    2^(1-H_N)/(H_N+1)<=1/(32(N+1)^2).

The elementary integral comparison sum_(j>=1)j^-2<=2 proves the total
allowance1/16. It applies to every subinterval of times as well. The
cutoff increases with N; all newly included harmonics belong to the sum.

## Rational approximation at the original scale

At lambda=1, D_lambda=D(Y)=sqrt(Y^2+4) and c=1/alpha(Y). The quadratic
Y alpha^2-(Y+2)alpha+1=0 gives the Catalan expansion

    alpha(Y)=1/(Y+2) sum_(j>=0) C_j z^j,
    z=Y/(Y+2)^2<=1/8, C_j=binom(2j,j)/(j+1).           (2)

For completeness, sum C_j z^j is the solution with value1 at zero of
C=1+zC^2. The coefficient recurrence gives the displayed C_j and
C_j<=4^j. Thus the omitted positive tail in(2) is at most
sum_(j>J)2^-j/(Y+2)=2^-J/(Y+2).

Set beta_J=alpha_J(Y) conjugate(F). Since sqrt(Y)/(Y+2)<=1/2,

    |beta-beta_J|<=2^(-J-1), |beta_J|<=|beta|<1/2.

Consequently 2sum_(k>=1)|beta^k-beta_J^k|/k is at most
4|beta-beta_J|<=2^(1-J). With J_N=2ceil(log_2(N+1))+7, its sum over
all N is at most1/32. Combining with the preceding harmonic cutoff
costs at most3/32, with every actual terminal m_N^k retained.

Each beta_J^k is a finite positive linear combination of

    F^j conjugate(F)^(j+k)/(Y+2)^(2j+k), 0<=j<=kJ.     (3)

This is a rational expansion at lambda=1, not a moment series requiring
lambda N^2<1. The denominator always uses the actual density Y.

## A potential whose derivative is the exact weight

Direct differentiation gives

    alpha'(y)=-1/[D(y)(D(y)+2)],
    alpha''(y)=2y(D(y)+1)/[D(y)^3(D(y)+2)^2].          (4)

Integrating alpha from zero gives Phi as on the card. It is increasing
and concave. Moreover

    d/dy[log(1+y)-Phi(y)]
       =(D(y)-y)/[(1+y)(y+2+D(y))]>0.

The difference vanishes at zero and tends to log4-1 at infinity. This
proves the bounded corrector, including the same bound after integration.

Taylor's formula with its integral remainder gives, for y,z>=0,

    B_Phi(y,z)=(z-y)^2 integral_0^1
      (1-t)/[D(v_t)(D(v_t)+2)] dt>=0,
    v_t=y+t(z-y).                                    (5)

Since Y_(N+1)-Y_N=1+2Re(conjugate(F_N)m_N), integrating the definition
of B_Phi proves exactly

    P_(N+1)-P_N=A_N+2Re H1_N-D_N^Phi.                 (6)

The new density is present throughout the segment v_t in(5). No harmonic
tail remains in(6), and no curvature bound or sign for H1 is assumed.
The corrector is charged once upon telescoping, rather than once at
every chosen window.

Finally |Y_(N+1)-Y_N|<=1+2sqrt(Y_N)<=Y_N+2. Equation(2) implies

    |(alpha-alpha_J)(Y_(N+1)-Y_N)|<=2^-J.

The sum of these errors for J=J_N is at most1/64. In using this last
formula, the exact curvature(5) is kept; replacing its kernel would
need an additional error bound. This proves every clause on the card.

## Weight transport without averaging the density first

For F=A+B with A even and B odd in u, write X=|A|^2+|B|^2 and
R=2Re(A conjugate(B)). Let alpha_e and alpha_o be the half-sum and
half-difference of alpha(X+R),alpha(X-R). The root rotation C_2 gives

    C_2 beta=alpha_e conjugate(A)+alpha_o conjugate(B),
    (beta(u)-beta(-u))/2=alpha_o conjugate(A)+alpha_e conjugate(B).

The eigenvalues of this matrix are positive, but its pairing with a
terminal has no implied sign. For kth harmonics average beta^k itself,
with the endpoint parity (-1)^(k*x_N), before any integration. Root
rotation C_2 is distinct from inverse-root pushforward P_2.

For each rational term(3), with D0=2+X,

    ((D0+R)^-p +/- (D0-R)^-p)/2
      =[(D0-R)^p +/- (D0+R)^p]/[2(D0^2-R^2)^p].       (7)

Three roots similarly use the product of all three actual denominators
(2+Y(omega^h u))^p. Composing with u^b before inverse-root averaging is
R_(3,b)=P_3[f(s,u^b)]; root labels and time phases remain in the formula.
Conditional averages and coverings preserve the sup-norm approximation
error. None commutes alpha with an average of Y.

## Arithmetic and scope

For an actual shortcut orbit with odd branch (a x+c)/2 the endpoint
identities are

    m_(N+1)^2=s^(N+2)m_N                          if x_N is even,
    m_(N+1)^2=s^(2-(a-2)N)u^c m_N^a              if x_N is odd.

The ternary odd time factor is s^(2-N). The original initial monomial
u^n and every successor equation are required by any orbit application;
the generic scalar theorem alone uses neither integrality nor full pd.

The spatial derivative satisfies |partial_phi Phi(|F|^2)|<=|F'|,
since 2sqrt(Y)alpha(Y)<=2(sqrt(2)-1)<1. A uniform dyadic spatial rule
of size2^q consequently has error at most pi*2^-q sum_(t<N)x_t for
positive exponents. For a positive ternary orbit,
x_t+1<=(3/2)^t(n+1), so at q=N the error is below
2pi(n+1)(3/4)^N. Five gives the corresponding factor5/4.
This distinguishes the resolution errors, not the unproved signed drift.
The theorem allows signed positive cycles and arbitrary formal sequences.
