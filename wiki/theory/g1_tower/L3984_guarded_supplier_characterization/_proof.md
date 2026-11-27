---
name: theory/g1_tower/L3984_guarded_supplier_characterization/_proof
desc: "Guarded suppliers characterize exclusion of a positive integer source; full gcd division is charged exactly."
tags: []
sources: []
created: 2026-10-29T05:13:09Z
updated: 2026-10-29T05:13:09Z
---

# theory/g1_tower/L3984_guarded_supplier_characterization/_proof

***

For xi in Z_2, a guarded supplier is a sequence of nonzero integer
polynomials, none with a positive integer root, such that for every
fixed B>=1,

    v2(P_n(xi)) - log2 ||P_n||_1 - deg(P_n) log2 B -> infinity.

The value zero is allowed, with valuation infinity. It is essential to
keep that convention separate from the actual-nonzero consumer of L3979.

## A reduced basis need not be ambient primitive

The lattice Lambda_3 for a source xi congruent to 3 modulo 8 has the
Euclidean Gauss-reduced basis, in (constant,slope) coordinates,

    b1=(2,2), b2=(3,-1).

Their determinant is -8; both evaluations vanish modulo 8;
their squared lengths are 8 and 10 and their scalar product is 4.
The first vector has full coefficient gcd 2. An irrational lift of the
same residue class has exactly this congruence lattice. Thus being a
lattice basis or being reduced does not imply ambient coefficient
primitivity. Division by the gcd can lower congruence precision and
must be paid.

The supplier characterization does not require this ambient-primitivity
assertion. Its proof is as follows.

## A short basis plus a modular guard

Write D=2^H and

    Lambda_H={(u,v) in Z^2: u+v xi == 0 mod D}.

It has index and covolume D, since its defining map is onto. Assume xi
irrational. Let b1 be a shortest nonzero Euclidean vector in Lambda_H,
of length ell_H. Then ell_H tends to infinity: otherwise a fixed
nonzero integer vector would recur along unbounded H and evaluate to
zero at xi. Such a vector would make xi rational (or be the zero
constant vector), a contradiction.

A shortest vector is primitive *relative to this lattice* and therefore
extends to a lattice basis b1,w. Subtract a nearest integral multiple of
b1 from w to obtain b2 with parallel component at most ell_H/2.
Its perpendicular component has length D/ell_H. Hence

    ||b2||_2 <= sqrt(ell_H^2/4+D^2/ell_H^2).

An elementary pigeonhole bound gives ell_H^2<=2D: take all pairs in
{0,...,floor(sqrt(D))}^2, whose number exceeds D, and collide their
residues. Consequently

    ||b1||_2 <= 2D/ell_H,
    ||b2||_2 <= sqrt(2)D/ell_H.

The basis matrix has determinant +/-2^H, so it is invertible modulo
three. Choose c1,c2 in {-1,0,1} so that

    (u_H,v_H)=c1 b1+c2 b2 == (1,0) mod 3.

The polynomial Q_H=u_H+v_H X has no integer root at all, lies in
Lambda_H, and satisfies

    ||Q_H||_1 < 5D/ell_H,
    v2(Q_H(xi))-log2||Q_H||_1
       >= log2 ell_H-log2 5 -> infinity.

Irrationality also makes its source value nonzero. These polynomials
are eventually degree one, because nonzero constant integer
polynomials have gain at most zero. Fixed B therefore costs only
log2 B. This proves sufficiency for irrational xi.

If a primitive supplier is desired, divide the full gcd g. The guard
ensures 3 does not divide g; division preserves a nonzero constant class
modulo three, up to scalar. Gain increases by
log2(g)-v2(g)=log2 odd(g), so no uncharged loss occurs. The two-adic loss from division is therefore paid exactly.

For rational xi=a/b in lowest terms, not a positive integer, the
constant sequence P_n=bX-a is guarded and evaluates to zero. It is a
valid supplier under the stated convention. Finally, if xi=M is a
positive integer, the guard and the integer ceiling prohibit a supplier
at B=M. This proves both directions of the supplier characterization.

## Scope and integrality

The irrational case supplies actual-nonzero values; the rational case
uses an exact-zero form. These are different consumers. At xi=-1,
X+1 is guarded despite an exact-zero value. At a positive integer M,
the guard gives P(M)!=0 and 2^v2(P(M))<=|P(M)|<=M^deg(P)||P||_1.
The latter inequality is the only positive-integrality input.
This pointwise equivalence is not a method of deciding the source of
an arbitrary H1 word. Applying it on the domain in L601 merely gives
another equivalent formulation of L527, not a strictly weaker keystone.
The signed cycle source five and multiplier-five cycle source one are
positive integers, so the same ceiling correctly forbids a supplier.
The source-zero forms X-5 and X-1 fail the integer-root guard.
