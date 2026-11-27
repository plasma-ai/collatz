---
name: theory/models_computation/growing_burst_arithmetic/L8202_normalized_directional_optimum/_proof
title: "Proof of L8202"
desc: "The exact normalized directional optimum at its stated scope."
tags: []
sources: []
created: 2026-10-28T18:30:22Z
updated: 2026-10-28T18:30:22Z
---

# Proof of L8202

***

Write K_R=ker_R T. All w_i are positive. If Gamma is nonzero, the affine set Gamma(a)=1 in K_R is nonempty and closed. The positive weighted norm B_Y is coercive, so it attains its minimum p_R. Splitting each coordinate into positive and negative parts makes this a rational linear program. A rational feasible optimum exists: equivalently, intersect the optimal face of its pointed rational polyhedron with a vertex. Thus a minimizing row a* is rational.

Clear the least common multiple of all coordinate denominators of a*, including primes other than 2 and 3, and divide the resulting integer row by its coordinate gcd. This gives a primitive integer row in K with nonzero Gamma. Both B_Y and |Gamma| scale by the same factor. Its normalized ratio is p_R/2^L. Conversely, dividing any useful integer row by its signed Gamma gives a real feasible row with objective B_Y/|Gamma|. The claimed integer minimum therefore equals p_R/2^L and is attained. Integer Gamma=1 is a different constraint and is not asserted.

Let T_t=(d_(b+t-i))_i for 0<=t<L. The native update g_(j+1)=3g_j-2d_j gives the coordinate identity

    u = 3^(-L) u^M + (2/3) sum_(t=0)^(L-1) 3^(-t) T_t.

The dual norm to B_Y is ||v||*=max_i |v_i|/w_i. The norm of a linear functional restricted to K_R equals its distance in this dual norm from the row space of T. This follows either from finite-dimensional norm extension or from the primal-dual linear programs for the unit B_Y ball. Row-space components vanish on K_R, so the restricted norm of u is 3^(-L)D. When this norm is positive, rescaling a maximizer on the compact unit ball gives p_R=3^L/D. When it is zero, u belongs to the row space, as does u^M, and D=0. This proves every case.

There is no discarded source charge. For the cleared row and the original shortcut source n_0, let 2^j n_j=3^S_j n_0+B_j. Define v_j=a_(b-j)g_j2^(b-j), 1<=j<=b. Then

    A_o=sum v_j3^S_j=sum a_i3^(b-i)2^i,
    B_o=sum v_j B_j,
    A_o n_0+B_o=2^b sum a_iY_(b-i),
    sum |v_j|(3^S_j n_0+B_j)=2^b B_Y(a).

The finite kernel also gives 2^L dividing the integer source functional. Dividing the row by its coordinate gcd divides all these quantities together. Image content is recorded separately and is not substituted for conductor precision.

The first tests certify the exact rational primal and dual values at original 27, N=24 and original 837799, N=80. For 27 the normalized optimum is 28393263606255/27191803904, with primitive Gamma=2268542295. The complete larger certificate is retained as an exact evidence asset. The integer and rational optima coincide in both tests; no finite sample is needed for the general equality proved above.
