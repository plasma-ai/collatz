---
name: theory/g0_cycles/shifted_gcd/L2760_mixed_return_closure/_proof
title: "Exact mixed-return closure and rational cycle controls"
desc: "Author-recorded argument for L2760."
tags: []
sources: []
created: 2026-10-27T17:10:00Z
updated: 2026-10-27T17:10:00Z
---

# Exact mixed-return closure and rational cycle controls

***

Composition gives

    R_(t_(m-1)) ... R_(t_0)(u)=(3^T u+N_m)/Q.

Its unique fixed point is N_m/(Q-3^T). Since N_m>0 and Q-3^T is odd and nonzero, it is positive exactly when D>0. The same expression applied to each cyclic rotation gives all phases.

In the cyclic numerator starting with t_j, its first forcing term has valuation t_j+5. Every later term has strictly greater valuation, since it includes earlier denominator exponents. Hence v2(u_j)=t_j+5. Write u_j=2^(t_j+5)z_j with odd rational z_j of odd denominator. The recurrence gives 3^t_j z_j+1=8u_(j+1), and v2(u_(j+1))>=16; in particular 3^t_j z_j=-1 modulo eight. These are exactly the valuation and residue conditions of the return words.

The valuation calculations apply over rationals of odd denominator. They establish compatible cyclic return domains, not ordinary integrality. The explicit rational controls below have their physical positivity checked separately. For the conditional integer construction, the bound U>=1 supplies the positivity used in L2759.

If D divides N_m, u_0 is integral. Every next u has at worst a power-of-two denominator from its affine formula, while its established valuation is positive; it is therefore integral. All shifted values along the allowed words are positive ordinary integers. If m is odd the two roles have swapped at closure, so concatenate the two paths to obtain one periodic orbit. If m is even, each path closes separately, and either is a periodic orbit. In the even case the two paths need not belong to the same orbit. Passing to a primitive period preserves ordinary U>=1; thus n=6U-1>=5 and 6 divides every n+1. This refutes the bound with q=1. Conversely an integral closing sequence necessarily makes D divide N_m.

The exact finite test uses positivity itself to bound T. For m=1,...,6 its maximum is 13,27,41,54,68,82. Enumerating all ordered t_i>=11 under those bounds gives 3,21,165,1001,8568,74613 words, a total of 84371. Every reduced closing denominator is greater than one. This is a complete bounded-m test, not a proof for arbitrary m.

For (13,14), u_0=2353338253312/1170495537221; one closed path has 27 distinct physical values and total exponent 43. For (13,14,14),

    u_0=15867629930532831232/420491770248316829,
    min x=72273399988737783907/420491770248316829.

The odd number of swaps concatenates to one 82-phase orbit with total exponent 130. Both full numerator and exponent words are retained in `mixed_return_controls.json`. A separate replay reads those words and verifies positivity above one, odd common reduced numerators, distinctness, every literal row including closure, and G=6. Their U values in the raw cell equation are nonintegral; clearing their denominators does not put them in d<3. Both obey G<=2q.

The unbounded nondivisibility problem remains open. Its proof would exclude only this return family, leaving other returns and the crossing-free branch. No equivalence to the global bound or strict-weaker keystone claim is made.
