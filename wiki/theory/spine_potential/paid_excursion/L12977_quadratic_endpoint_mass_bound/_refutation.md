---
name: theory/spine_potential/paid_excursion/L12977_quadratic_endpoint_mass_bound/_refutation
title: "L12977: Quadratic window price fails on a positive original"
desc: "Author argument for the stated scope of L12977."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# L12977: Quadratic window price fails on a positive original

***

Take m=27, B=5, n=24. Direct native arithmetic gives

    x_n=668, p_n=387420489, c_n=376183812,
    L_n=125394604/129140163, U_n=2252/2187,
    beta_n=11109/8192, Z_n=8098461/6913>36.

The cylinder is nonempty, and every coefficient through 24 is at least one.
The first coefficient drop is at step 59. L12976's exact identity evaluates
the complete source-relative mass, so this refutes the stated bound.
The evidence reconstructs every step, both endpoints and the residue identity.
It does not refute a source-dependent upper bound or an exponential window
price. The source is one ordinary positive integer throughout.
