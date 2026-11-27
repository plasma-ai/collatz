---
name: theory/g0_cycles/L2175_population_integer_closure/_proof
desc: >-
  Complete author-recorded proof, with exact hypotheses, controls and limitations.
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# theory/g0_cycles/L2175_population_integer_closure/_proof

***

## Conventions

Indices on the source cycle are cyclic. Put p_i=2^(e_i), and let F
send the coordinate vector u_i to p_i u_(i+1). Thus

    (F w).Y = m(w.Y)+c sum(w).

A corrected representation of a target row m z_t+c=2^(f_t)z_(t+1)
has sum(w_t)=1, w_t.Y=z_t and

    w_(t+1)=2^(-f_t) F w_t+d_t,
    sum(d_t)=0, d_t.Y=0.

Target exponents are positive integers. For signed weights the
positive bound on the mean is a separate hypothesis; it does not
follow from the coefficients. All value equations use one shared
ordinary value at both incident rows.

## Convex representation

Taking mass in the corrected equation gives
sum_i p_i w_(t,i)=2^(f_t). The value moment and nonnegativity
therefore place (z_t,2^(f_t)) in the stated convex hull.
Conversely choose weights for these two moments at each target
point, and define d_t by the corrected equation. Its mass is zero
by the multiplier moment; its value is zero by the affine row.
With rational source and target data the weights can be rational:
triangulate the rational polygon, using segments and vertices on
its boundary. A point needs at most three source vertices.

This is a characterization of representations. It does not refute
a procedure that might construct a new target trajectory.

## Multiplier-power integrality

Write w_t=n_t/r, with n_t an integer vector of mass r=m^h.
Nonnegative counts are optional for this part. Put S_t=n_t.Y.
Every S_t is odd, since the source entries and r are odd. The
exact shared rows and multiplier moments are

    m S_t+c r=2^(f_t) S_(t+1),
    sum_i p_i n_(t,i)=r 2^(f_t).

After h successive rows, composition gives

    2^A S_(t+h)=m^h S_t+c r B

for integers A,B. Since r=m^h is odd, r divides S_(t+h).
Thus S_(t+h)/r is an odd ordinary integer. This also covers h=0.
A recurrent vertex has h predecessors, which proves the periodic
conclusion. The proof uses neither a proposed target period nor
a sign-specific cycle exclusion.

The corrections may have denominators involving both 2 and m:
d_t=n_(t+1)/r-2^(-f_t)F n_t/r lies in Z[1/(2m)] coordinatewise.
They need not lie in Z[1/m]. Pure populations r u_i reproduce the
source cycle, so nonemptiness alone provides no descent.

## Fixed-clock alternative

Fix the target length K and exponent total E, and put
D=2^E-m^K. Let R_D consist of rational numbers whose reduced
denominators are coprime to D. Integer source values and weights
in R_D put every target mean in R_D. Composing the target cycle
from any phase yields D z_t=c N_t with N_t an integer. Thus its
denominator also divides D, and must be one. Each affine row
modulo 2 then forces z_t odd because m and c are odd.

The fixed K,E hypotheses are essential: a different clock has a
different conductor. Nonnegative weights bound the target by the
source interval; signed weights require a separate value bound.
For literal m=3,c=1 and y_i>1, the product of 3+1/y_i is less
than 4^K, so E<2K. A target with this same clock cannot be a
repeated presentation of the fixed odd point 1.

## Controls and remaining obligation

The integrality theorem works for both signs of c and for odd
multipliers including five. It preserves the required integer
controls and distinguishes no forbidden unit cycle by itself.
A second recurrent component, with a bound giving strict descent,
remains the unit-specific input. No rational convex hull or
separate edge lift is substituted for the shared integer means.
