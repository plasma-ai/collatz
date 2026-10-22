---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/whole_plateau_descent/selective_relations/matrix_normalization/paid_pole_exclusion/scalar_multiplier_split
title: Separate the literal model from its paid common multiplier
desc: |
  An exact primitive split retains every common polynomial factor in
  the linear-prefix construction. The reduced model fixes its literal
  value, while binary completion determines a triangular multiplier.
  The simultaneous cofinal construction remains open.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T22:20:35Z
---

# Separate the literal model from its paid common multiplier

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/whole_plateau_descent/selective_relations/matrix_normalization/paid_pole_exclusion/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/whole_plateau_descent/selective_relations/matrix_normalization/paid_pole_exclusion/scalar_multiplier_split/evidence/_index|evidence/]]: Exact scalar repairs and their next failure, primitive common-factor
clearing, paid matrix norms, literal-value invariance and arithmetic
screening. No universal or cofinal construction is inferred.

***

This author-recorded reduction by Plasma AI tests the complete
[polynomial-determinant construction](../nonconstant_determinant.md).
It keeps the reduced rational model and the common polynomial
multiplier distinct. A multiplier can repair later binary coefficients,
but cannot repair a wrong literal value. No cofinal model satisfying
all the requirements is constructed or excluded by this reduction.

Retain M=2p, R=Dz-x, q=x/D, F=D-2^d and f=1+zR from
the owning page. The object remains the SAME pair P,Q with

```text
P(0)=Q(0)=1, max(deg P,deg Q)<=b,
Q H_M-P=z^(p+1)R mod z^M,
max(b,2)<=ceil(4M/(3d)),
log_2||C U||_1<=2M+o(M),       Q(q)!=0,
U=[1,P-f;0,Q],
xi=-(F/D)P(q)/Q(q) in Z intersect [2^(2M),2^(2M+1)). (1)
```

Here C is the least coefficient denominator of U, and H_M has
binary-product coefficients. Eventually 2b<=p and b<=p-2 at
the stated scales. All subsequent reductions use that range.

## Primitive normalization and its exact price

Reduce P/Q and choose its jointly primitive integral representative
A,B with A(0)=B(0)=K>0 and `gcd_Q[z](A,B)=1`. Set
b_0=max(deg A,deg B). Every full pair with this reduced model
has the unique form

```text
C=mK,        C P=J A,        C Q=J B,
J in Z[z] primitive, J(0)=m>=1, deg J<=b-b_0.       (2)
```

Indeed P=V A,Q=V B for V in Q[z]. If C V were not integral,
choose a prime at which one coefficient has negative valuation,
clear its least power, and reduce modulo that prime. The resulting
nonzero polynomial cannot multiply both A and B to zero unless
both A and B vanish identically modulo the prime. Their joint
primitivity forbids this. Thus J=C V is integral. Constants give
C=K J(0), and minimality of C makes J primitive. Conversely,
a primitive J times a jointly primitive pair has joint coefficient
content one, by the same reduction argument. Hence the displayed C
is the least clearing. No integer Bezout identity is asserted.

Consequently the paid matrix norm is exactly

```text
||C U||_1=mK+||JA-mK f||_1+||JB||_1.               (3)
```

The full equation becomes

```text
J(BH_M-A)=mK z^(p+1)R mod z^M.                    (4)
```

One cannot impose coprimality on the full P,Q without changing
the construction. In particular, a cheap reduced model does not
automatically give a cheap matrix (3).

## The reduced model owns the first tests

Let G=A/B=sum g_j z^j. Because the correction begins at p+1,
its coefficients through p must be the actual binary coefficients.
The first corrected coefficient is always

```text
c_(p+1)=g_(p+1)-x in {g_p,2g_p}.                  (5)
```

This does not depend on J. Nor does the actual value
xi=-(F/D)A(q)/B(q), provided both B(q) and J(q) are nonzero.
Put A_h=D^b_0 A(q), B_h=D^b_0 B(q), and, when B_h!=0,

```text
g=gcd(|A_h|,|B_h|),        alpha=A_h/g, beta=B_h/g.
```

The exact integrality condition is

```text
xi in Z iff D divides alpha and |beta| divides F.  (6)
```

It follows from D beta dividing F alpha, coprimality of alpha,beta,
and gcd(D,F)=1. The sign and interval in (1) are additional tests.
Increasing m cannot change any of these tests. Cancelling a zero
of J at q cannot rescue the matrix: its determinant Q(q) would
still be zero.

The first 2b_0+1 binary coefficients uniquely determine any reduced
model of degree at most b_0. The cross-difference of two such
models has degree at most 2b_0 and larger order at zero, so it
vanishes identically. This statement includes singular reconstruction
systems; it does not assert that each binary prefix admits a model.

## Completion is triangular but still restrictive

For a proposed binary continuation after (5), form

```text
E=(BH_M-A)/z^(p+1) mod z^(p-1),
E(0)=-Kx,       T=J/m,       u=b-b_0.
```

Equation (4) is equivalent to

```text
T E=K R mod z^(p-1),       T(0)=1, deg T<=u.       (7)
```

Since E(0)!=0, T is the first p-1 coefficients of K R/E.
Its coefficients of degrees u+1 through p-2 must all vanish.
Solving only the first u equations does not prove this condition.

Equivalently, in

```text
H_M=G+z^(p+1) K R/(T B) mod z^M,
```

the j-th coefficient of K R/(T B) depends on the new coefficient
t_j of T with coefficient exactly x. Its other terms involve
only earlier t_i. Each binary choice for c_(p+1+j), for
1<=j<=u, therefore determines one t_j. Thereafter set t_j=0
and test every remaining coefficient. Normalize the surviving T
to primitive J/m, verify J(q)!=0, and pay (3).

This gives at most 2^u completions per reduced model. Summing
over b_0<=b gives fewer than 2^(2b+1) raw branches, including
at most 2^(2b_0) initial prefixes for each b_0. It is a finite
parametrization, not a cofinal inference from a finite census.

## An exact repair still fails the simultaneous construction

The retained degree-eight reduced pair is

```text
P_8=1+z/2-z^2/2-z^3/2+z^4+z^6-2z^7+10z^8,
Q_8=1-z/2-z^2-z^3+2z^4-8z^7+8z^8.
```

It has twenty initial binary coefficients. For p=19, x=128,
D=729, set P=T P_8,Q=T Q_8 in the linear correction. Then

| T | c_19 | c_20 | c_21 | c_22 | Least clearing C |
| --- | --- | --- | --- | --- | --- |
| 1 | 256 | 512 | 985 | 2521/2 | 2 |
| 1+(39/128)z | 256 | 512 | 1024 | 1046 | 256 |
| 1-(473/128)z | 256 | 512 | 512 | 1970 | 256 |

Thus the multiplier really repairs a failed coefficient. Both
repairs fail the next binary requirement and pay a larger clearing.
More decisively, at F=729-64 every one of these pairs has

```text
xi=-56792224815464622671094425/51045756465846374736159321<0. (8)
```

No multiplier of this reduced model can meet the positive literal
condition. These parameters are an algebraic control, not a whole
logarithmic plateau instance. The [exact evidence](evidence/_index.md)
checks the repaired coefficients, primitive clearing, actual norm,
value invariance, arithmetic screen and a multiplier vanishing at q.

The attempted completion fails at a property owned by its reduced
model. Retrying its multiplier cannot help. A different reduced model
meeting (5), (6), the literal interval and long binary contact is
still an unsupplied construction; even it would need (7) and (3).
The integral-at-2 denominator branch remains excluded by the scalar
parity argument on the owning pole page: in this linear equation the
second discrepancy is D+x Q_1, still odd when Q is integral at 2.
The same early-doubling or long-constant-prefix dichotomy applies.
No general short-contact
integrality theorem is proved here, and the determinant-one inverse
cost cannot be transported to (2).

The distinct [cross-depth cover](../../../../../cross_depth_cover/_index.md)
instead supplies cofinal formal rank two for an overlapping paid
window family. It neither decides (1) nor supplies the evaluated
separation of those new cores. The simultaneous polynomial-determinant
construction and that arithmetic supplier remain different open links.
