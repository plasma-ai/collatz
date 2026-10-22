---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/whole_plateau_descent/selective_relations/matrix_normalization/paid_pole_exclusion
title: The full prefix forces an unaffordable normalization
desc: |
  The corrected integral prefix forces a nonintegral scalar denominator
  to have a root of valuation v2(x). Every Bezout inverse then pays
  at least (p+1-b)v2(x) denominator bits. This excludes the proposed
  determinant-one lift at its complete coefficient budget.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T22:20:35Z
---

# The full prefix forces an unaffordable normalization

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/whole_plateau_descent/selective_relations/matrix_normalization/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/whole_plateau_descent/selective_relations/matrix_normalization/paid_pole_exclusion/evidence/_index|evidence/]]: Exact full-prefix and valuation controls, an expensive Bezout family,
a polynomial-determinant scope control, and the actual plateau degree
inequalities. The universal exclusion is proved on the owning page.

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/whole_plateau_descent/selective_relations/matrix_normalization/paid_pole_exclusion/nonconstant_determinant|nonconstant_determinant]]: A triangular matrix replaces the reciprocal-square correction by
a linear inhomogeneous recurrence and avoids the Bezout inverse.
The complete conductor price still composes conditionally. Its
simultaneous binary, literal and coefficient construction is open;
a primitive scalar/multiplier split gives its exact remaining tests.

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/whole_plateau_descent/selective_relations/matrix_normalization/paid_pole_exclusion/scalar_multiplier_split/_index|scalar_multiplier_split/]]: An exact primitive split retains every common polynomial factor in
the linear-prefix construction. The reduced model fixes its literal
value, while binary completion determines a triangular multiplier.
The simultaneous cofinal construction remains open.

***

The attempted construction is the determinant-one rational lift in
[matrix normalization](../_index.md): degree at most
ceil(4M/(3d)), a full binary prefix, and an integral clearing with
coefficient one-norm at most 2^(2M+o(M)). It is impossible. The
deciding inequality is a lower bound of order Md on the number of
denominator bits in every such clearing, before any literal-value
condition is imposed. This is an author-recorded argument by Plasma AI.
It excludes this construction, not an arbitrary binary contact module
or a literal Collatz word.

## A pole lemma for the complete corrected prefix

Write v for the extension of v_2 to an algebraic closure of Q_2,
with v(2)=1 and v(0)=infinity. Let x be an even positive integer,
a=v(x), D an odd integer, and R=Dz-x. Suppose

```text
P,Q in Q[z], P(0)=Q(0)=1, max(deg P,deg Q)<=b,
b>=1, p>2b+2,
H in Z_(2)[z], deg H<2p,
Q^2 H-P Q = z^(p+1) R mod z^(2p).                  (1)
```

Here Z_(2) is the ring of rational numbers with odd denominator.
Define h_Q=max(0,-min_j v(Q_j)). If h_Q>0, a root alpha of Q
of maximum valuation has

```text
v(alpha)=a,                h_Q<=ba.                 (2)
```

Moreover, for every polynomial Bezout identity

```text
A Q-B P=1,
```

and every positive integer C for which C B has coefficients in
Z_(2), one has

```text
v(C)>=(p+1)a-h_Q >= (p+1-b)a.                      (3)
```

No degree bound on A or B is needed in (3). Thus changing a Bezout
representative cannot avoid the lower bound.

To prove (2), write Q=product_i(1-z/alpha_i). Since h_Q>0,
some root has positive valuation: otherwise every reciprocal root,
and hence every coefficient, is integral at 2. If s=max_i v(alpha_i),
the coefficient of degree j has valuation at least -js. Therefore

```text
s>0,                       h_Q<=bs.                (4)
```

Choose a root alpha with v(alpha)=s. Equation (1) gives an exact
polynomial identity

```text
Q^2 H-P Q = z^(p+1)R+z^(2p)V.                     (5)
```

Both P Q and z^(p+1)R have degree below 2p. Every coefficient
of V therefore comes from the high part of Q^2 H, and has valuation
at least -2h_Q. Evaluating (5) at alpha yields

```text
v(R(alpha)) >= (p-1)s-2h_Q > s.                   (6)
```

The strict inequality uses p>2b+2 and (4), not a height heuristic.
If s differs from a, the two terms D alpha and x have different
valuations, so v(D alpha-x)=min(s,a)<=s, contradicting (6).
Consequently s=a, proving (2). The case R(alpha)=0 is included.

For (3), divide (1) by the power-series unit Q at zero. It implies
that QH-P is divisible by z^(p+1). Thus

```text
QH-P=z^(p+1)T,
v(T_j)>=-h_Q,
v(P(alpha))>=(p+1)a-h_Q.                           (7)
```

The coefficient bound holds because deg P<p+1; every coefficient
of T comes from QH. Since v(alpha)>0 and C B is integral at 2,
v(B(alpha))>=-v(C). The Bezout identity at alpha gives
-B(alpha)P(alpha)=1. Combining this equality with (7) proves (3).
In particular P(alpha) is nonzero. This proof accounts for repeated
roots and arbitrary cancellations in both T(alpha) and V(alpha):
such cancellations only improve the lower bounds used.

## The integral-denominator branch also fails

For completeness the other branch needs only Q in Z_(2)[z].
Suppose (1) has binary-product coefficients c_0,...,c_(2p-1):
c_0=1 and c_(j+1)/c_j in {1,2}. Write G=P/Q=sum g_j z^j.
Then

```text
g_j=c_j for j<=p,
c_(p+1)=g_(p+1)-x,
c_(p+2)=g_(p+2)+D+2x Q_1.                         (8)
```

The last discrepancy is odd at 2. If a doubling occurs by
J=p-b+1, the b values g_J,...,g_p are even. The recurrence with
denominator Q makes g_(p+1) and g_(p+2) even. Their corresponding
binary coefficients are even too, contradicting (8).

Otherwise c_0,...,c_J all equal one. The polynomial
(1-z)P-Q has degree at most b+1 and vanishes through J>=b+1,
so it is zero. Hence G=1/(1-z), and c_(p+1)=1-x<0, again a
contradiction. A polynomial G and a denominator of degree below b
are included. This strengthens the matrix-level parity test to an
integral scalar denominator, regardless of other matrix entries.

## Consequence for the paid matrix construction

Let f=1+zR, A_base=1-z^p+zR and B_base=1-z^p. Suppose U is a
rational polynomial matrix with U(0)=I, determinant one and degree
at most t. Set

```text
(P,Q)=U(f,1),       (P_U,Q_U)=U(A_base,B_base),
W=C U integral,    C>=1,       b=t+2.
```

The first component of each displayed vector is its numerator.
The scalar pair is coprime: if U has entries u_ij then
u_11 Q-u_21 P=1. If the first 2p coefficients of P_U/Q_U are
binary, their polynomial H satisfies (1), by the exact normal
form in the parent page. All its coefficients are integral at 2.

For p>2(t+2)+2, the integral-denominator branch is impossible.
The other branch of the pole lemma, with B=u_21, therefore forces

```text
v_2(C)>=(p-t-1)a,
log_2 ||W||_1 >= v_2(C)+1 >= (p-t-1)a+1.           (9)
```

The norm sums all coefficients of all four entries. Its two
constant diagonal entries are C, so ||W||_1>=2C. This inequality
applies to every clearing, including the least one. A common odd
denominator, a smaller rational norm before clearing, and a
different Bezout representative cannot remove the cost.

For the actual parameters

```text
M=2^n, d=n+6, D=3^d, x=2^(floor(log_2 D)-2),
p=M/2, t<=t_*=ceil(4M/(3d)),
```

the strict pole condition holds for n>=6, since

```text
2(t_*+2)+2 <= 8M/(3d)+8 <= 2M/9+8 < M/2.
```

Here a=floor(d log_2 3)-2. Thus (9) becomes

```text
log_2 ||W||_1 >= (M/2-t_*-1)a+1
               = ((log_2 3)/2+o(1))Md.             (10)
```

It contradicts 2M+o(M), and indeed any O(M) coefficient-logarithm
budget along this family. The explicit budget log_2||W||_1<=2M
already fails at every n>=6: a>=17 and
p-t_*-1 >= 7M/18-2. No assertion about an unspecified finite
o(M) term is needed for that separate exact inequality.

The literal evaluation Q(q)!=0 and the large positive integer xi
were not used. Consequently the joint scalar-and-certificate
construction fails even if those additional conditions were met.
The conclusion does not say that an unpriced scalar pair cannot
exist, or that every rational binary approximation has an integral
denominator. In particular no unproved linear contact-to-integrality
theorem is a premise.

## Tests, failure mechanism and successor

The [exact controls](evidence/_index.md) include the coprime pair

```text
P=1+z/2-z^2/2-z^3/2+z^4+z^6-2z^7+10z^8,
Q=1-z/2-z^2-z^3+2z^4-8z^7+8z^8.
```

Its first twenty coefficients are binary although Q is nonintegral
at 2. With p=19, x=128 and D=729, the first corrected coefficient
c_20=512 is still binary, but c_21=921 is not. Also c_23=9107/4
is nonintegral. Thus checking the first half, or even its first
correction, does not supply the hypothesis of the pole lemma.

A separate family checks the expensive branch. For p>=5, x=2^a
and odd positive D, put

```text
alpha=(x+2^((p+1)a))/D, kappa=x alpha^p, r_0=1/alpha,
Q=1-r_0 z, P=Q+kappa z,
A=1+(r_0-r_0^2/kappa)z, B=-(r_0^2/kappa)z.
```

Then A Q-B P=1. With f=1+zR, the matrix with rows
(A,P-Af) and (B,Q-Bf) has determinant one, constant matrix I,
and least clearing factor satisfying v_2(C)=(p+3)a. Its corrected
prefix has c_0=1 and

```text
c_j=kappa alpha^(-(j-1)) for 1<=j<=p,
c_(p+1)=0,
c_(p+1+k)=k 2^((p+1)a) alpha^(-k) for 1<=k<=p-2.
```

Every coefficient is integral at 2. The zero coefficient prevents
binary contact. The evidence reconstructs these identities and
prices, without pretending that the excluded binary construction
was found. The universal result is the proof above, not a finite
enumeration.

The determinant-one construction fails because long integral contact
makes P small at every positive-valuation pole of Q, while the
second half locates a largest such pole at valuation a. An inverse
of determinant one must compensate that small value. Paying only
the scalar coefficients misses the inverse's necessary denominator.
Retrying the same determinant-one construction at a constant multiple
of M coefficient bits cannot address (10).

An explicit different construction permits a polynomial determinant.
The [nonconstant-determinant successor](nonconstant_determinant.md)
has a linear corrected-prefix equation and preserves the conditional
whole-module conductor price. A tested integral-prefix family shows
why (9) does not extend to that construction. Its full binary prefix,
literal comparison and complete coefficient price remain unsupplied.
The direct several-row relation price and fixed-seed cylinder estimate
are also open. None is inferred from excluding this matrix family.

This is author standing only. L527 remains open; no independent
review, promotion, or new literal word-class exclusion is claimed.
