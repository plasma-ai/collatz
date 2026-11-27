---
name: theory/g0_cycles/shifted_gcd/L11919_complete_path_primitive_rays
title: "L11919: Primitive rays for complete same-radius paths"
desc: "A complete small-offset source strip has at most one primitive ray; all future and height conditions remain exact, while its reduced denominator is conserved."
tags: []
sources: []
id: L11919
statement: "For 0<Dmax<b, at radius j let a complete context include j past and j+t+1 future A/B inputs, t>=1. With offset-one least extended source R, modulus L and initial radius-j modulus M0, the ordinary initial zero sources at odd offsets 0<d<=Dmax are exactly z=dR-Lh in (0,M0). If L>Dmax*M0 they lie on at most one primitive (d,h) ray; if L>2*Dmax*M0 its reduced h/d is a continued-fraction convergent of R/L. All intermediate zero sources are exactly the odd scales satisfying the stated floor ceiling. At actual C the sole possible scale is C/delta, with delta=C/gcd(z,C), conserved under future extension and adjacent full-context transport. This does not prove a uniform lifetime bound."
status: proved
tier: 0
depends_on: ["L11906"]
created: 2026-10-29T15:40:00Z
updated: 2026-10-29T16:10:22Z
---

# L11919: Primitive rays for complete same-radius paths

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L11919_complete_path_primitive_rays/_proof|_proof]]: A complete small-offset source strip has at most one primitive ray; all future and height conditions remain exact, while its reduced denominator is conserved.

***

Put a=3^266, b=2^422 and T_x^d(z)=3^(266+x)z/2^(422+x)+d.
The actual normalized offset is

```text
C = 310369601280422700989674066019429196920747677297323405336958853511641,
K = 5C = 1551848006402113504948370330097145984603738386486617026684794267558205.
```

Use [[theory/g0_cycles/shifted_gcd/L11906_adjacent_source_coordinates/_index|L11906's complete source congruences and adjacent carry convention]].
Fix a cap 0<Dmax<b, j>=0, t>=1 and one word of length 2j+t+1, consisting of j past letters
and j+t+1 future inputs. At offset one let R be its least extended source
modulo L, and let M_0 be the initial symmetric radius-j modulus. Then

    L=M_0*2^(sum of the t appended dyadic exponents).

For a positive odd offset d<=Dmax, the initial zero sources with this entire
prescribed context are exactly

    z=d*R-L*h,  h an integer,  0<z<M_0.             (1)

If 0<d<=Dmax and L>Dmax*M_0, all such points lie on at most one ray

    (d,h,z)=g*(delta,eta,zeta),
    gcd(delta,eta)=1,  zeta=delta*R-L*eta>0,
    0<=eta<delta,  delta and g positive odd.         (2)

If L>2*Dmax*M_0, eta/delta is a continued-fraction convergent of R/L.
Both Dmax=C and Dmax=b-a satisfy this stronger condition after one appended
future. The possible initial scales are odd g with

    g<=min(floor(Dmax/delta),floor((M_0-1)/zeta)).

Let zeta_l be the actual primitive-source trajectory at offset delta and
M_l its radius-j modulus. Every endpoint 0<=l<=t is a zero source exactly
for the odd scales at most

    G_t=min(floor(Dmax/delta),
            min_(0<=l<=t) floor((M_l-1)/zeta_l)).    (3)

For original-K least-source qualification replace the endpoint floors by
floor((M_l-1)/(5*zeta_l)). At actual C require delta|C and take the one
fixed scale g=C/delta. No other scale can repair that source's failed future
or height condition.

For this fixed actual-C source,

    delta=C/gcd(z,C)

is conserved under successive future extensions and adjacent full-context
transport. It is a primitive offset, not the full cycle's closing denominator.
In particular, none of the ordinary q=1 closing cases is removed. No finite
or uniform upper bound on path lifetime is asserted.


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
