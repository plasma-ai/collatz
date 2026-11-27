---
name: theory/g0_cycles/L2560_positive_window_box_obstruction/_proof
desc: "An exact fractional-linear bound excludes E below twelve for two admitted targets throughout a specified positive-window rounding box."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L2560_positive_window_box_obstruction/_proof

***

Let w=(1^12,2,3,7), v1=(1,1,1,1,1,1,4,1,3,2,1,2,2,1,2) and v2=(2,1,2,1,3,1,1,2,1,2,1,1,2,3,1). All are normalized positive 3x+1 rational cycles.

Both full-period harmonic targets v1 and v2 admit strictly positive
source windows from the existing L2553 rounding construction with
center B_t=3^t. The exact criterion holds with

    kappa = 2134522749587852474686474101698755178591
            /409329962752709348197607649477621022317.

The first constructions used the existing ascending and descending
source-height labels. A repair matched the ordered target heights to
the ordered source-window center means. All six certificates have
full native admission, positive coefficients, every affine edge and
closure, but fail E<12. The maxima E lie respectively in (194,195),
(193,194), (190,191) for v1, and (44,45), (42,43), (43,44) for v2.
The height-matching repair was actually tested; it is not a proposed
untested supplier.

There is an exact obstruction for this entire rounding box, beyond
the six individual failures. Let F be the positive window matrix,
F_{jt}=2^{S(j-t)}, C_t=3^t, Z=FC, rho=2^24/3^15, and let
L_{jt}=F_{jt} x_{j-t}. For U=FB the source means are

    mean_j = (L F^(-1) U)_j / U_j.

The independent rounding rule requires
Z_j/sqrt(rho)<=U_j<=sqrt(rho)Z_j. Scaling U by sqrt(rho), which does
not change these ratios, gives a box Z_j<=V_j<=rho Z_j. Put
W=L F^(-1). For each j the exact maximum of mean_j over this larger
box is computed as follows:

    C_j = sum_{l!=j} W_{jl} Z_l * (rho if W_{jl}>0 else 1);
    bound_j = W_{jj} + C_j/Z_j                 if C_j>=0,
              W_{jj} + C_j/(rho Z_j)          if C_j<0.

For fixed V_j every other coordinate is chosen at the endpoint with
the sign of W_{jl}; then choosing V_j at its appropriate endpoint
maximizes the remaining quotient. Positivity of F^(-1)V was not
imposed, so the bound remains valid for the positive-window subset.
The exact rational matrix calculation, including F F^(-1)=I, gives

    max_j bound_j = 19571675527308097573489/503677990982184994989,
    38 < max_j bound_j < 39.

Both target maxima exceed this number plus twelve. Bijective labeling
must assign the target's maximum to some j, and the exact transport
identity then gives E_j=target_max-mean_j>12. Thus proved at author standing:
no labels and no lap choices inside this particular center's entire
independent rounding box can give the E<12 certificate for either
target. The gap is not a missed label in the six first tests.
Changing the center or using correlated windows outside this box is
not excluded. No theorem about all higher-support selectors follows.
