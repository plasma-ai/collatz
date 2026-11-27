---
name: theory/models_computation/growing_burst_arithmetic/L11604_source_conductor_image/_proof
title: "Proof of L11604"
desc: "Complete author argument at the displayed scope."
tags: []
sources: []
created: 2026-10-29T09:07:23Z
updated: 2026-10-29T09:07:23Z
---

# Proof of L11604

***

Put z_t=sum_i a_i*y_(b+t-i). At the L annihilated windows, q*z_(t+1)=p*z_t. Thus q^L*z_L=p^L*s and coprimality implies q^L divides s. Write phi=s/q^L. The last homogeneous endpoint is z_L=p^L*phi, and the next update is

    q*z_(L+1)=p^(L+1)*phi+c*R.

Its left side is divisible by q. When gcd(c,q)=1, the map(phi,R) -> p^(L+1)*phi+c*R modulo q is surjective, so its kernel has index q.

For the native direction put G_t=sum_i a_i*g_(b+t-i). Its recurrence is G_(t+1)=m*G_t-(m-1)*sum_i a_i*d_(b+t-i). The annihilated windows give G_L=m^L*Gamma, and the next one gives the stated formula. The two updates retain the same residual R and the same original source; there is no substitution of a point evaluation for Gamma.

If the scalar image equals the entire congruence lattice, (phi,R)=(q,0) has an integer preimage. This is an existence statement with no norm estimate. On the fixed positive ceiling source 2 the exact scalar images at N24,60,120 are

    span_Z{(1,1),(0,2)}.

The image at N16 instead has index 8. At N120 the saturated image coexists with the strict weighted last-minimum bound in L11603. In the control's own weight, every source-nonzero lift also obeys the conductor lower bound stated there. Thus removing an image-index obstruction does not by itself remove a height obstruction.

For native sources 27 and 837799 the retained saturated pair and triple images include all their original affine banks. Their source-coordinate gcds at N24 and N80 are respectively 81 and 14348907. The actual 3x-1 cycle controls 5,17 and 5x+1 cycle controls 1,13 have rank-zero pair and triple images at N24. These finite facts are checked separately and are not hypotheses of the general identity. In particular no uniform prime-support or cumulative-index theorem is inferred.
