---
name: theory/g0_cycles/shifted_gcd/L11918_source_residual_compatibility
title: "L11918: Compatibility of complete source residuals"
desc: "Adjacent radii and arbitrary phase comparisons preserve the full closing gcd, with every representative-change term retained."
tags: []
sources: []
id: L11918
statement: "For the stated positive odd-offset A/B system, nested radius-j representatives satisfy A*B*c_(i,j+1)=c_(i,j)+A*t_i-B*t_(i+1). For a positive-closing complete word, E_(i,j)=(d*S_i-D*rho_(i,j))/M_(i,j) is integral, L_i*E_(i,j+1)=E_(i,j)-D*t_i, and gcd(D,E_(i,j))=gcd(D,d*S_i). The stated arbitrary-prefix identity holds at independently chosen endpoint radii. These identities preserve all multiplicities and do not imply that a fine zero is a coarse zero."
status: proved
tier: 0
depends_on: ["L11906"]
created: 2026-10-29T15:40:00Z
updated: 2026-10-29T16:10:22Z
---

# L11918: Compatibility of complete source residuals

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L11918_source_residual_compatibility/_proof|_proof]]: Adjacent radii and arbitrary phase comparisons preserve the full closing gcd, with every representative-change term retained.

***

Put a=3^266, b=2^422, s(x)=422+x, r(x)=266+x and
T_x^d(z)=3^r(x) z/2^s(x)+d for a positive odd integer d.
Use the full-context convention of
[[theory/g0_cycles/shifted_gcd/L11906_adjacent_source_coordinates/_index|L11906, which supplies the exact adjacent carry equation]].
For a compatible two-sided spelling, write rho_(i,j) and M_(i,j) for the least
source and modulus at phase i and radius j. Define

    rho_(i,j+1)=rho_(i,j)+M_(i,j)*t_i,
    L_i=M_(i,j+1)/M_(i,j),
    A=3^r(x_(i-j)), B=2^s(x_(i+j+1)).

If B*h_(i+1,j)=A*h_(i,j)+c_(i,j) is the full adjacent carry equation, then

    A*B*c_(i,j+1)=c_(i,j)+A*t_i-B*t_(i+1).           (1)

For a complete positive-closing word, let P,Q,S_i be its products and
rotated intercept, and D=Q-P>0. For every phase and radius,

    E_(i,j)=(d*S_i-D*rho_(i,j))/M_(i,j)

is an integer, and

    L_i*E_(i,j+1)=E_(i,j)-D*t_i,
    gcd(D,E_(i,j))=gcd(D,d*S_i).                    (2)

Let P_t,Q_t,U_t be the products and intercept of the prefix from phase zero
to phase t. At any separately chosen endpoint radii, suppress those radii
in rho_0,M_0,E_0 and rho_t,M_t,E_t. Then

    Q_t*M_t*E_t-P_t*M_0*E_0
      =D*(P_t*rho_0+d*U_t-Q_t*rho_t).              (3)

All gcds use the complete D and its prime-power multiplicities. If the
same positive ordinary source is zero at a coarse radius, it remains zero
at a finer compatible radius. The converse is not asserted. Equations
(1)-(3) alone supply no independent second divisor or height-range bound.


## Roadmap and standing

The [complete proof](_proof.md) is author-recorded, tier 0. The statement is
closed at that standing; it does not exclude the ordinary common-coast cycle
class. The [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/source_lifetime|source-lifetime argument]] states the
remaining source-conditioned selection problem.

From the repository root, run:

```sh
uv run --no-sync python wiki/research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/evidence/main.py
```

The [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/evidence/_index|evidence page]] states its exact finite
coverage, inputs and limitations. Passing it grants no independent tier.
