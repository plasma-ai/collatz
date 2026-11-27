---
name: theory/models_computation/L10902_bounded_mass_source_nonvanishing/_proof
title: "Bounded-mass nonvanishing at one ordinary source \u2014 proof"
desc: "Small residuals force forward or backward zero propagation; the bounds retain a fixed mass cap and the original source price."
tags: []
sources: []
created: 2026-10-29T02:03:08Z
updated: 2026-10-29T02:16:28Z
---

# Bounded-mass nonvanishing at one ordinary source — proof

Write N=deg c. Direct substitution gives

```text
q z_(j+1)=p z_j+R e_j,     -M_c<=e_j<=P_c.
```

The recurrence also gives a real representation

```text
y_j=beta lambda^j-tau_j,
beta=y_0+(R/q) sum_(k>=0) epsilon_k lambda^(-k-1),
0<=tau_j<=1,     y_0<=beta<=y_0+1.
```

In particular beta>0. This is an identity for the same source, obtained
by an absolutely convergent geometric sum.

## Forward propagation and its price

If z_j=0 and m<q, integrality gives q|R e_j. Since gcd(q,R)=1,
q|e_j; the strict mass bound forces e_j=0, hence z_(j+1)=0.
Iteration would give z_(j+k)=0 for every k. Dividing by lambda^k and
passing to the real limit forces c(lambda)=0. Gauss's lemma gives
c=(qX-p)G with G in Z[X], because qX-p is primitive. The first nonzero
coefficient of c is a nonzero multiple of p. Thus m>=p, a contradiction.

If J consecutive residuals vanish, q^J z_(a+J)=p^J z_a, so q^J|z_a.
The endpoints are positive and strictly increasing. Separating positive
and negative coefficients gives |z_a|<=m y_(a+N), and the recurrence
gives y_(a+N)<lambda^(a+N)(y_0+1). This proves the first price.

For constant columns put u_j=z_j+t. Then

```text
q u_(j+1)=p u_j+R(e_j-t),     |e_j-t|<=P_c+M_c<q.
```

Here t is an actually attained column value, so -M_c<=t<=P_c.
A zero u_a propagates forever. The same real limit and primitive-factor
argument contradict P_c+M_c<q. On the fitted interval q^J|u_a, while
u_a=sum_i c_i(y_(a+i)+epsilon_(a+i)) gives the stated upper bound.
A sufficient sharper cap for a specified t is
max(P_c-t,M_c+t)<q. Under that cap P_c+M_c<2q<p+q, whereas a nonzero
multiple of qX-p has distinct first and last coefficients of absolute
values at least p and q. This again excludes the propagated zero.

## Backward propagation and its exact finite threshold

If z_b=0, the preceding recurrence implies p|R e_(b-1). Since
gcd(p,R)=1 and |e_(b-1)|<=m<p, e_(b-1)=0 and z_(b-1)=0.
Repeat backward. This proof only needs the displayed finite endpoints.
On an infinite positive source the zero positions are consequently a
finite initial segment or are absent: an identically zero sequence
would contradict the same factor argument. A first escape at mass
128 through 242 is not ruled out by this proof.

The sharp finite example has

```text
t_0=184090131,  y_0=115t_0-9=21170365056,
epsilon=0100,  c=128X-243,
z=(0,115,0,0),  e=(128,-243,0).
```

All endpoints are the positive native GE endpoints of this t_0. The
evaluation leaves and returns to zero at signed mass 243. The evidence
part `carries` checks the native word, endpoints and complete inverse root.

## Finite source floor and a failed cancellation repair

Distinct nonnegative combinations of y_0,...,y_N with total coefficient
mass at most 127 have distinct values: their difference has both signed
masses at most 127. There are binom(N+128,127) such combinations, all
integers in [0,127y_N]. With N=140 and
y_N+1<=lambda^N(y_0+1), exact rounding yields

```text
y_0>=133638171050863207412629413687899246606.
```

This is a finite lower bound, not exclusion of every possible source.
The evidence part `endpoint_prices` recomputes the integer rounding.

Two heavier zero relations need not combine into a light one. On
epsilon=000000001010101011000101 take the single native original

```text
t_0=16719694752686614865702557574885342377590907194003,
y_0=1922764896558960709555794121111814373422954327310336.
```

The independent primitive vectors qX-p and X(qX-p) both evaluate to
zero and fit six zero columns. Their first nonzero residuals are 128 at
positions 7 and 6. Every nonzero integral point in their rational span
remains divisible by qX-p, even after removing its full primitive content.
Its first nonzero coefficient has absolute value at least 243. Thus no
light relation lies in this span. The exact input and native replay are
retained in `carries`; sampled combinations supplement this universal
first-coefficient argument.

The source consumer uses positive expanding centered endpoints. The
complete signed control cycles lose the positive leading constant;
the quinary native control cycles have multiplier 125/128. These failures
are separate from the purely algebraic carry identities. The native
quinary GE multiplier 3125/128 must be priced anew, as recorded in the
shared applications and evidence.
