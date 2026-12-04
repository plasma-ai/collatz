---
name: theory/models_computation/source_elimination/L10063_native_carry_pole_defect/_proof
desc: "Exact rational carry approximants acquire poles whose vanishing residues leave a nonzero value defect; pole removal loses the required rational value."
tags: []
sources: []
created: 2026-10-28T22:00:38Z
updated: 2026-10-28T22:00:38Z
---

# theory/models_computation/source_elimination/L10063_native_carry_pole_defect/_proof

All hypotheses concern one fixed ordinary positive integer sequence.
Let cmax bound its carries and put theta=q/p. For a finite prefix all
identities below involving only that prefix apply without assuming
an infinite continuation.

## Telescoping and the two evaluations

Repeated substitution gives

    p*u_0+sum_(i<N)c_i*theta^i=p*u_N*theta^N.

For an infinite sequence, the nonnegative bounded carries imply

    eta=lim u_N*theta^N=u_0+C(theta)/p>0,
    C(z)=sum_(i>=0)c_i*z^i,    |z|<1.

For every prime l dividing q the same identity converges l-adically,
because u_N is an ordinary integer, and gives C(theta)=-p*u_0.
These real and l-adic sums are different limits; no equality between
the two values is assumed. Infinitely many carries are positive,
since an eventual zero tail would force all powers of q to divide a
fixed positive integer.

## Integral approximants and the genuine pole

At N with c=c_(N-1)>0 set A=u_(N-1), B=u_N and a=A/B.
The relation qB=pA+c yields

    Q_N(theta)=-c/p,     P_N(theta)=c*u_0,
    F_N(z)=P_N(z)/Q_N(z)
          =sum_(i=0)^(N-2)c_i*z^i+c*z^(N-1)/(1-z/a).

The second value follows by substituting the telescoping identity with
N-1 terms. The expression for F_N proves matching through degree N-1.
Thus its rational value at theta is exactly -p*u_0 in every completion.

Since A,B,c are positive,

    0<a<theta,       theta-a=c/(pB),
    P_N(a)=c*A*a^(N-1)>0,
    Res_(z=a)F_N=-c*a^N.

The numerator does not cancel the pole. Finite positive integrality
therefore does not make these approximants pole-free before theta.

## Nonzero limiting defect

Along the infinitely many permitted N, A grows at least geometrically
and c is bounded. Hence

    (a/theta)^(N-1)=(pA/(pA+c))^(N-1) -> 1,
    A*a^(N-1) -> eta,
    |Res F_N|/(theta-a)=p*A*a^(N-1) -> p*eta>0.

In particular a->theta and the residues tend to zero, but their effect
at theta stays nonzero. On a compact subset of |z|<1 disjoint from
theta, the denominator 1-z/a is uniformly separated from zero for
large N. The displayed formula for F_N then proves local uniform
convergence to C. At theta its value stays negative whereas C(theta)
is nonnegative. There is no local boundedness near theta because the
poles lie in every such neighborhood eventually.

## Explicit regularization

Removing the principal part produces

    S_N(z)=F_N(z)+c*a^N/(z-a)
          =sum_(k=0)^(N-2)(c_k-c*a^(N-1-k))*z^k.

On |z|<=r<1 the coefficient correction is bounded by
cmax*(N-1)*max(theta,r)^(N-1), and the omitted tail of C also tends
to zero. Thus S_N converges locally uniformly to C throughout the
unit disc. But exactly

    S_N(theta)=-p*u_0+p*A*a^(N-1),

so it has discarded the required negative rational value. The
correction tends to p*eta. Small residues do not justify interchanging
the unregularized limit with evaluation at theta.

## Positive native witnesses and the scope of the obstruction

For p=9,q=8,u_0=56 the native coordinates are
56,63,71,80,90, with carries0,1,1,0. Under x=2u-5 these are actual
positive source boundaries107,121,137,155,175 with blocks110,101,101,110.
At N=2,

    F_2(z)=63z/(63-71z),    F_2(8/9)=-504,
    a=63/71<8/9,           S_2(z)=-63/71.

The ordinary source rank is32, and no price substitution is involved.
This is a finite counterexample to pole-free or value-preserving
regularization assertions. A genuine infinite example is p=3,q=2,
u_0=1: residues0 and1 exhaust the domain of ceil(3u/2), and every
positive state increases. It demonstrates the limiting phenomenon,
not an infinite survivor at any of the three mandated ratios.

The [[research/models_computation/native_quotient/_carry_analytic_gap|remaining rationality input]]
would have to use additional arithmetic of a fixed positive source.
Neither this result nor its finite witnesses rule out every Padé method.
