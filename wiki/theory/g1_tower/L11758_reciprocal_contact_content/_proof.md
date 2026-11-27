---
name: theory/g1_tower/L11758_reciprocal_contact_content/_proof
desc: "Conjugated reversal preserves the full integral pencil; exact content formulas identify every primitive output class."
tags: []
sources: []
created: 2026-10-29T13:35:00Z
updated: 2026-10-29T13:35:00Z
---

# theory/g1_tower/L11758_reciprocal_contact_content/_proof

***

## Integral reciprocal map and its paid size

For a codeword p g, padded reversal gives rev_(b-2)(p) H(X,1)^t.
Conjugation by H times the swap matrix sends it to
rev_(b-2)(p)H(1,X)^t. Thus tau preserves the code and hence its full
integer lift L_b. Its square is the identity modulo d. The inverse of H
is taken modulo d, justified by L11757; there is no discarded rational
denominator. Subtracting d-multiples from individual coordinates
preserves L_b. Reconstruction then pays delta/2 exactly.

Centring gives ||z||<=d sqrt(2b)/2. The unweighted symbol estimate of
L11755 gives ||U(z)||<=sigma||z||/d. It also gives
||U(z')||>=2||z'||/sigma because the symbol determinant is |delta|=2d.
Every representative z' of the centred class has ||z'||>=||z||,
proving both bounds. The centred construction is therefore within factor
sigma^2/(2d) of the best unreduced representative of this class.

The integer linear map tau and the nonlinear centring operation are
distinct. Neither implies transversality. For example U_1 has coordinate
in dZ^(2b), so its centred image is zero. This is an actual-source
counterexample to universal nonzero or transverse output. Nor does the
upper bound imply o(kT) height: it retains the minimal-pair scale.

## Complete coefficient content

The congruences defining the full pencil, after applying H^(-1), are

    e_0=0,    a_(b-1)=0,    e_i=a_(i-1) (1<=i<b).

Therefore e=d/gcd(d,kappa(z_0)) is the additive order of z_0 in
Z^(2b)/L_b. Since r z_0 lies in L_b, e divides r. The integral coordinate
isomorphism says U(z)/q is integral iff z/q belongs to L_b. This is
equivalent to q|r and e|(r/q). Its largest possible value is r/e.
This proves the claimed formula for BOTH pair components together.

In particular, gcd(d,z)=1 implies gcd(r,d)=1, hence e=1 and full pair
content r. Content is not in general the coordinate gcd for other
classes.

## All primitive representatives

Suppose gcd(d,v)=1, and write a raw reconstruction as gW with W primitive.
The congruence g u=tau(v) modulo d forces gcd(g,d)=1. Its inverse yields
u=s tau(v) modulo d. Conversely, for such a unit s choose any positive
g with gs=1 modulo d. Then gW is in the original reciprocal class and
has full content exactly g. These g are arbitrarily large. Thus a bound
on the raw representative's content cannot replace a bound on W.

The class tau(v) has additive order d. Adjoining it to dZ^(2b) divides
that lattice's determinant by d, giving det Pi_v=d^(2b-1). An arbitrary
short vector of Pi_v need not have a unit scalar or an independent
evaluation, so determinant alone is insufficient.

For general v let eta=gcd(d,v). If g is the full raw content, set
a=gcd(g,d). Then a|eta. Divide g u=tau(v) modulo d by a; g/a is a
unit modulo d/a and the stated stratum follows. Conversely, given a
stratum choose l s=1 modulo d/a and set g=a l>0. Then g u is in the
original class and gW has complete content g. The relevant ambient
lattice is

    L_b intersect ((d/a)Z^(2b)+Z tau(v)/a),

with the unit-scalar restriction retained. No determinant estimate for
these intersections is being assumed.

For eta=d the class is zero. For ANY primitive target contact W, dW is
a representative of that zero class with content d. Allowing unrestricted
representatives and arbitrary content in this case can encode the target
selection itself; it supplies no quantitative construction.
