---
name: theory/g1_tower/L10544_proportional_gap_arithmetic_dual_lifts/finite_tests
desc: "Exact integral-fiber and restricted-dual certificates distinguish the arithmetic lift from its real relaxation."
tags: []
sources: []
created: 2026-10-28T17:00:00Z
updated: 2026-10-28T17:00:00Z
---

# theory/g1_tower/L10544_proportional_gap_arithmetic_dual_lifts/finite_tests

***

Use the actual source image, trace conventions and metric of the
[arithmetic lift proof](_proof.md). The evidence entry point reconstructs
all matrices; none of the following assertions relies on a saved success log.

## Exact finite tests and their scope

The following values are descriptive logarithms of exact rational
computations. A real relaxation is never substituted for an integer lift.

For beta=2^-n_h(nu,0) and2^-n_h(nu,nu), respectively:

| a,h | n_h | real-relaxed log norm | certified integral-fiber lower log norm | explicit integral-fiber upper log norm |
| --- | ---: | --- | --- | --- |
| 3,6 | 824 | -217.10793, -206.69592 | 539.14040, 538.93427 | 541.14994, 540.71330 |
| 3,12 | 2572 | -680.74812, -661.21695 | 1802.86248, 1802.56672 | 1804.38316, 1804.55486 |
| 5,6 | 824 | -327.81237, -305.81558 | 792.71475, 792.68516 | 794.25654, 794.25868 |

An exact HNF solves for an integral lift and a saturated rank15 pure-A
kernel. After a unimodular change of its basis, write its Gram matrix as
G and the continuous optimum's coordinates as c. For each integer z,

    norm^2 >= relaxed_norm^2
                +max_i dist(c_i,Z)^2/(G^-1)_(i,i).

Rounding c gives the stated upper bound. The retained check additionally
verifies integer lower exponents538 and537 at a3,h6,1801 for both
a3,h12 fibers, and791 for both a5,h6 fibers. Thus the lower bounds cover
every integral A lift of each specified B pair; they are not inferred
from a reduced basis's returned lengths. The lower bound does not hold
uniformly over all other B pairs by this computation.

Entire rank35 dual cuts also have exact finite lower certificates:

| a,h | gamma1=0 | gamma2=0 | gamma2=-(a/2)^10 gamma1 |
| --- | ---: | ---: | ---: |
| 3,6 | 98.26118 | 71.95271 | 98.86499 |
| 3,12 | 348.03526 | 302.17514 | 348.07859 |
| 5,6 | 147.28077 | 106.66960 | 145.90187 |

Each entry bounds the logarithm of every nonzero vector's norm in that
cut. For a saturated cut basis with Gram G, the certificate is
norm>=1/sqrt(max diag(G^-1)). All finite matrices retain the original
input quotient metric. No cofinal assertion for these rank35 cuts follows.
For example, merely bounding the B ideal in the same cuts at a3,h12
gives lower logs -767.36,-836.34,-767.68, much weaker than the full
arithmetic certificates. The A-lift information matters already there.

For (G5), at a3,h12 andh24 respectively, the exact common-ideal mean
log norms are -2881.37397,-9745.97513; log2 C_B is
-1875.18719,-6358.03674; and C_h is1011.50870,3393.26031.
Three tested full short duals have projective height lower bounds
855.90--856.34 and2962.92--2963.81. Their resulting lower log norms
are about -155 and-430, versus actual returned logs about -135 and-410.
These are finite paid bounds, not a cofinal estimate of their heights.

The fixed descent space has multiplication stabilizer exactly Q. The
integer matrix for r K5 contained in K5 has rank19 on the20 coefficients
of r, with the constant direction in its kernel. Thus arbitrary field multiplication does not preserve the entire
descent space, so it does not define an unrestricted field-scalar action
on the quotient. It does not classify other source operators.


## Reproduction

Run the common evidence entry point with --gluing-only, as specified on
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|the evidence page]]. The fibers and heights subdomains
reconstruct the tables. The moments subdomain includes the fixed stabilizer.
Finite decimal logarithms describe exact rational quantities; the accepted
inequalities compare those quantities with exact powers of two or one.

The [lift proof](_proof.md) states the remaining uniform gluing bound.
