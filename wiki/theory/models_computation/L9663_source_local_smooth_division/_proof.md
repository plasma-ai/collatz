---
name: theory/models_computation/L9663_source_local_smooth_division/_proof
desc: "Actual backward and forward source segments compile smooth division with support at most five."
tags: []
sources: []
created: 2026-10-28T20:20:00Z
updated: 2026-10-28T20:20:00Z
---

# theory/models_computation/L9663_source_local_smooth_division/_proof

***

## Source identities and coefficients

Put A=3^j and B=2^b. Take the actual j preceding edges, with total
weight E, and a following segment of ell edges with total weight
L>=b. Segment composition gives

    A x_-=R x_i-S,        R=2^E,
    G x_i=H x_+-T,        G=3^ell, H=2^L.

The nonnegative integers S,T are the affine sums of these actual
segments; segments may wrap around the cyclic source. Choose centered
integers alpha,eta satisfying

    alpha R B=t (mod A),
    eta G A=t (mod B),

using alpha=0 when A=1 and eta=0 when B=1. The required inverses
exist because R,B are powers of two and G,A are powers of three.
Set

    beta=(t-alpha R B-eta G A)/(AB),
    gamma=eta H/B,
    kappa=(C+alpha B S-eta A T)/(AB).

The first two coefficients are integral by the congruences and L>=b.
For kappa, the numerator hypothesis and the actual source identities,
reduced modulo A and B, give

    C+alpha B S=0 (mod A),
    C-eta A T=0 (mod B).

For example R rho_i-S D=A rho_- implies
 t rho_i=alpha B S D modulo A. Combine it with t rho_i+C D=0
and cancel the unit D. The forward identity proves the other
congruence. Since A and B are coprime, kappa is integral.
Substitution now proves the exact identity

    y=alpha x_-+beta x_i+gamma x_++kappa.

Replace kappa by kappa u, where u=-3E_h+2E_(h+1) has image one.
This gives an integer vector supported on at most five rotations.
It uses congruences of compatible segments of the same source; it
does not assign independent residues to coordinates.

## Explicit cost

Since |alpha|<=A/2 and |eta|<=B/2, triangle inequalities give

    mass<= (|t|+5|C|)/(AB)
           +(A+R+G+H+5|S|+5|T|)/2,

    height<= (|t|+3|C|)/(AB)
             +(A+R+G+H+3|S|+3|T|)/2.

These remain valid if rotation indices or unit endpoints coincide.
For a quotient q_i=(x_i+1)/2^k, replace t q_i+C_0 by
(t x_i+t+2^k C_0)/2^k and add k to b. This is an exact use of its
original numerator. No inverse modulo D is involved.

If the resulting original numerator of y is odd, the representing
vector has odd coefficient sum because every original coordinate
numerator is odd. Therefore u-sign(y)*v has even coefficient sum,
image 1-|y|, mass at most mass(v)+5 and height at most height(v)+3.
It uses the same unit and endpoints, so support stays at most five.

For native p and offset c=+-1, replace 3 by p, use the signed affine
sums cS,cT, and substitute an actual native unit with its own costs.
These identities do not imply small norm on an integer control.

## Retained literal witnesses

On the [[theory/models_computation/L9660_pair_triple_supplier_counterexample/_index|complete counterexample]], the guarded q_164+1 channel
first enters its centered band at j=137. Its normalized form needs
b=7 and three-adic depth 138 after including the quotient denominator.
The backward window has weight 342 and the forward window length six,
weight seven. The endpoint rotations are 26,164,170, and the unit
uses rotations 160,161. The literal vector has support five, image
approximately 0.0624155438477168, and exact mass

    36005099153563837968684493947724717442623819551218013282446157535362655205006720278603282124442336211772.

This is 345 bits. The executable evidence regenerates its coefficients
from the retained original word, then evaluates them against a second
reconstruction of the original numerators. A second certificate from
q_160+1 has support four and mass of 818 bits. Neither is an optimality
claim. These rational examples certify the compiler and its costs;
the source-selection input on ordinary cycles remains open.
