---
name: theory/g1_tower/L12383_complete_cross_section/_proof
desc: All contact directions admit a unique polynomial cross coordinate and an exact integral congruence section.
tags: []
sources: []
created: '2026-10-29T17:26:18Z'
updated: '2026-10-29T17:26:18Z'
---

# theory/g1_tower/L12383_complete_cross_section/_proof

***

For a contact U, direct expansion gives

    q U_R-r U_Q = z^m J U_Q-q(U_Q F-U_R).

This is divisible by z^m. Set P equal to that quotient. The cross of
(q,r) and U+PV is zero. Coprimality of q,r implies U+PV=h(q,r) for a
polynomial h over Q: for example q divides q(U_R+P V_R)=r(U_Q+P V_Q),
so q divides U_Q+P V_Q, and the other component follows. Both U and V
have contact N. Hence z^m Jh has order at least N. Since J(0)!=0,
z^ell divides h. This gives U=-PV+KB0. Its coordinates are unique
because det(B0,V)=-z^N is nonzero. Conversely both generators have
contact N, so every such polynomial combination is a contact.

If U is integral, its cross quotient P is integral. Its degree is at most
max(deg(q)+n-1,deg(r)+n)-m. Now choose the shifted leading component
of B0. Polynomial division in that component defines the linear section
T(P). It preserves the cross, and its chosen component has degree less
than the corresponding component of B0. A grade-n U has this same strict
bound because n<delta(B0). The difference U-T(P) is a polynomial
multiple of B0 and has smaller degree in that nonzero component, so the
multiple is zero. This proves necessity. Sufficiency follows from the
contact and cross identities and the two imposed conditions.

Expand P in the finite monomial basis up to pmax. Every coefficient of
T(P) is a rational linear form in the integer coefficients of P. Coefficients
beyond grade n must be zero. For any remaining coefficient, choose an
integer denominator d and write the form as a.t/d. It is integral exactly
when a.t=0 modulo d. Intersect these finitely many equations and congruences
in Z^(pmax+1), using saturated integer kernels and HNF if desired. This
retains the full integral lattice; multiplying every P by a common
denominator would generally retain only a proper sublattice.

The existence of V is an explicit hypothesis. In the three-boundary
application, [[theory/g1_tower/L12382_coprime_boundary_jet/_index|L12382's
inverse-square and low-jet construction]] supplies it after its complete
nonzero scalar cross is normalized. The present result explains why
restricting P to a constant, or imposing the final grade separately on
PV and KB0, discards valid cancellations. It gives no norm bound.

The owner's util/cross_section.py independently compares the section's
full integral coefficient HNF with the direct contact kernel for all three
retained growing-boundary sources. It also reconstructs all nine retained
selections, including their full original prefixes and image contents.
