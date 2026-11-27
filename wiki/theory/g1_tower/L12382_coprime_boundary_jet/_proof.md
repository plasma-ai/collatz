---
name: theory/g1_tower/L12382_coprime_boundary_jet/_proof
desc: Independent contacts from coprime boundary inversion and a finite jet.
tags: []
sources: []
created: 2026-10-29T15:06:18Z
updated: 2026-10-29T15:06:18Z
---

# theory/g1_tower/L12382_coprime_boundary_jet/_proof

***

Direct multiplication gives

    qF-r=(AC-B^2)t^3-BCt^4.

The assumed nonzero residual therefore has finite order m>=3d, so
v>=0. Also q(0)=A(0)!=0. A Bezout identity SA+TB=1 yields

    B(St+T)=1-Sq,

so BI is congruent to 1 modulo q. Modulo q, A=Bt and
r=A+(A^2-B)t is congruent to B^2 t^3. Consequently

    r z^v I^2 = z^v t^3 = z^m modulo q.

This proves exact polynomial division defining R0 and the identity
qR0-rQ0=-z^m. Replacing (Q0,R0) by (Q0-kq,R0-kr), for any rational
polynomial k, preserves it. Partial high-degree division is one possible
choice; its cost and degree must be counted rather than presumed cheap.

Since J(0) is nonzero, its inverse exists modulo z^ell. Division by
q is also valid there. Choose the finite rational polynomial h of degree
below ell specified in the statement; when ell=0 choose h=0. For
U=(Q0+qh,R0+rh), exact multiplication gives

    q(U_Q F-U_R)=z^m(J U_Q+1).

The selected jet makes the bracket zero modulo z^ell. Since q(0) is
nonzero, division by q in the local power-series ring preserves order.
Thus U has contact through N. Adding h(q,r) has not changed the
monomial cross, so the pair is independent at every nonzero specialization.

There are finitely many rational coefficients. Their least common
positive denominator clears both components, and dividing their full
integer gcd makes the result primitive. These operations preserve contact
and a nonzero scalar multiple of the monomial cross. The actual grade,
including deg U_R+1, is computed after these operations. The full old
contact is z^ell(q,r); its own grade may be larger and must also be paid
when the two contacts are used as a pair.

The construction depends on the complete A,B,C, the chosen Bezout
polynomials and the low residual jet. Coprimality supplies an inverse,
not a small denominator or an inexpensive polynomial representative.
In the retained growing-boundary sources, the actual output grades are
23,37,53, the denominator bit lengths are 27,68,107, and the complete
original coefficient norm bit lengths are 39,79,115. The original
primitive actual margins are -6,-35,-62. Better finite selected contacts
exist in their full lattices, so these failures do not bound all outputs.

[[research/spine_potential/g1_tower_kill_l527/direct_confluence/boundaries|The
boundary analysis]] retains those exact sources and their selected
comparisons. This polynomial construction is multiplier-blind; the
positive-integer hypothesis enters only when a literal source is chosen,
a complete original prefix is transported, and its integer value is
priced. A cofinal source-conditioned estimate remains open.
