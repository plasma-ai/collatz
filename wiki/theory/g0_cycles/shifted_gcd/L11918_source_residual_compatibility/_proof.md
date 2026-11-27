---
name: theory/g0_cycles/shifted_gcd/L11918_source_residual_compatibility/_proof
title: "Proof: Compatibility of complete source residuals"
desc: "Adjacent radii and arbitrary phase comparisons preserve the full closing gcd, with every representative-change term retained."
tags: []
sources: []
created: 2026-10-29T15:40:00Z
updated: 2026-10-29T15:40:00Z
---

# Proof: Compatibility of complete source residuals

***

Use the [claim page](_index.md) conventions. Its full context modulus is

    M_(i,j)=2^(1+sum_(k=0..j) s(x_(i+k)))
             *3^(266+sum_(k=1..j) r(x_(i-k))).

The adjacent carry equation is the exact identity from
[[theory/g0_cycles/shifted_gcd/L11906_adjacent_source_coordinates/_index|L11906]],
with the same source at both endpoints. It also defines an integral
intercept on compatible contexts whose least source is not reachable.

## Nested representatives

The fine congruences extend the coarse ones, so
rho_fine=rho_coarse+M_coarse*t with 0<=t<L. Here

    L_i=B*3^r(x_(i-j-1)),
    L_(i+1)=A*2^s(x_(i+j+2)).

Substitute h_coarse=t+L*h_fine at both endpoints in the coarse carry
equation. The two fine-carry coefficients have the common factor A*B;
dividing it out yields (1) exactly. If an actual ordinary source equals
rho_coarse, it is smaller than M_coarse and satisfies the fine congruence,
so it also equals rho_fine. A fine least source can exceed M_coarse and
have positive coarse carry. The retained 844-bit lift in L11906 is an
explicit example of the latter situation.

## Closing residuals and multiplicities

The complete return divisor D is prime to six. The rational closed phase
d*S_i/D therefore has a well-defined residue modulo every full M_(i,j).
Following the complete periodic word forward gives its exact dyadic future;
following it backward gives its ternary past. Hence its residue is rho_(i,j),
which proves that E_(i,j) is integral. Subtracting the two expressions for
d*S_i at nested radii proves the first identity in (2).

Since gcd(D,M_(i,j))=1, multiplying a residue by M_(i,j) cannot change its
gcd with D. The equation M*E=d*S_i-D*rho proves the second identity in (2),
prime by prime and with every multiplicity retained.

## Arbitrary endpoint radii

The prefix map is (P_t*z+d*U_t)/Q_t. Apply it to the complete closed phase
d*S_0/D. The result d*S_t/D implies

    Q_t*S_t=P_t*S_0+D*U_t.

Substituting d*S_i=D*rho_i+M_i*E_i gives (3). Since P_t,Q_t and both
moduli are units modulo D, the full endpoint residual gcds coincide.
Choosing minimum and maximum phases does not alter this identity. If the
closed orbit is ordinary and both endpoints are least sources, both E's
are zero and (3) is precisely its physical path equation.

## Controls and scope

These statements are algebraic compatibility identities. They hold on
rational closed words as well as ordinary ones; only identifying a source
with its least positive representative uses the ordinary integer. Native
3x-1 and 5x+1 cycles satisfy the corresponding identities and are not
excluded. The finite tests cover 396 squares and closing residuals, their
non-nested prefix identities, and 56 native squares. They support the
implementation but are not the proof of the general identities.
