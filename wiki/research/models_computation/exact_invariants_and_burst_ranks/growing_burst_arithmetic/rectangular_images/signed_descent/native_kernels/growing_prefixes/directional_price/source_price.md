---
name: research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/source_price
title: "The native source price and its exact dual"
desc: "The full L529 sketch, fixed-dimensional scope, exact LP certificates, and the unresolved native distance bound."
tags: []
sources: []
created: 2026-10-28T18:30:22Z
updated: 2026-10-28T20:53:04Z
---

# The native source price and its exact dual

***

## One source and the end-to-end sketch

Fix a positive ordinary shortcut orbit n_j. Write epsilon_j for parity, S_j for the number of odd steps before j, E_j=j-S_j, and

    g_j=3^E_j, Y_j=g_j n_j, d_j=epsilon_j g_j,
    2Y_(j+1)=3Y_j+d_j, g_(j+1)=3g_j-2d_j,
    C_j=(2/3)^j Y_j=2^j n_j/3^S_j.

For N>=2 set L=floor(3N/4), b=N+1, M=b+L, and T_(k,i)=d_(k-i) for b<=k<M, 0<=i<=N. On its integer kernel K put Gamma=sum a_i g_(b-i), s=sum a_iY_(b-i), and B_Y=sum |a_i|Y_(b-i). The native recurrences give

    sum a_i g_(M-i)=3^L Gamma,
    sum a_i Y_(M-i)=(3/2)^L s,   2^L divides s.

The full original lift is A_o n_0+B_o=2^b s, with positive bill 2^b B_Y; [[theory/models_computation/growing_burst_arithmetic/L8202_normalized_directional_optimum/_proof|the displayed lift in L8202]] retains every bank coefficient and its primitive-content distinction.

[[theory/models_computation/growing_burst_arithmetic/L8199_native_two_functional_consumer/_index|L8199 supplies the finite inequality and the exceptional-rank alternative]]:

    B_Y/(2^L|Gamma|) >= mu_N/R_N,
    mu_N=min_(L+1<=j<=M)n_j,
    R_N=max_(1<=j<=b) C_(j+L)/C_j.

If the joint rank of (Gamma,s) on K is at most one on dense cofinal scales N_next<=5N/4, its local recurrences glue and the positive ordinary orbit is eventually cyclic. If the rank is two, a source-zero but Gamma-useful integer row exists; its price is not bounded by this existence assertion.

A noncyclic ordinary orbit is distinct and n_j tends to infinity. Conditional on [[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000's author-standing distinct-prefix reciprocal bound]], C_j is bounded above and R_N is bounded. Therefore a sourcewise finite upper bound B_Y<=C(n_0)2^L|Gamma| on the required rank-two scales would contradict the lower bound. This is the open assertion [[theory/models_computation/growing_burst_arithmetic/L8200_native_bounded_directional_price/_index|L8200, the BQ supplier]]. The sourcewise equivalence in L8203 does not prove it.

## Exact optimization and its first tests

Put w_i=Y_(b-i), u_i=g_(b-i), u^M_i=g_(M-i), and

    D_N=min_c max_i |u^M_i-(T^t c)_i|/w_i.

When Gamma is nonzero, L8202 proves

    min_(integer a in K,Gamma!=0) B_Y/(2^L|Gamma|)
       = 2^(-L) min_(real a in K,Gamma=1) B_Y
       = (3/2)^L/D_N.

Rational optimization, clearing every denominator, and primitive reduction preserve this ratio. A proposed positive saturation premium for it is false. Integer Gamma=1, a primitive quotient generator, and small raw coordinates are different objectives. The source determines T,u,w, so the equality does not remove its arithmetic information.

The exact remaining input is D_N>=(3/2)^L/C(n_0) on the selected rank-two scales. The easy choice c=0 gives only the reverse-direction estimate D_N<=(3/2)^L R_N/mu_N. This restates the consumer; it is neither a supplier nor a no-go theorem for a future source-specific construction.

| Original | N | log2 finite lower bound | log2 certified integer and rational optimum | Largest primitive coefficient in bits |
| --- | --- | --- | --- | --- |
| 27 | 24 | 7.3068498172 | 10.0281611080 | 49 |
| 837799 | 80 | 19.2837663831 | 20.7248208338 | 489 |

The first optimum is 28393263606255/27191803904. Its primitive Gamma is 2268542295 and its original-image content is 6561. The second content is 282429536481. Complete primal rows, rational subgradients and original lifts are retained in the evidence asset. The checker proves exact primal feasibility, row-space duality, all dual inequalities and equality of objectives; floating search output is not used as a certificate.

For original 27, the short companion on d starts with coefficient row (-255,9,3,162,-201,27,94). It annihilates starts 0 through 5 and fails at 6. Its determinant is 255/94=3*5*17/(2*47). These extra primes are retained; it is not a valid long-prefix relation at N=24. The held native rows are also replayed on the two primitive L5198 short-chain originals, long Mersenne bursts and actual noncontracting prefixes. They calibrate scope and do not supply an unbounded estimate.

For any useful row the normalized price factors into

    F1=(3/2)^L sum |a_i|Y_(b-i)/sum |a_i|Y_(M-i),
    F2=sum |a_i|g_(M-i)n_(M-i)/sum |a_i|g_(M-i),
    F3=sum |a_i|g_(M-i)/|sum a_i g_(M-i)|.

Here 1/R_N<=F1<=1 and F3>=1. The weighted future mean F2 gives the lower bound. This factorization does not show that a source-specific upper bound is impossible.

## Tail and simultaneous-approximation repair

A positive ordinary orbit has infinitely many odd steps, so iteration of the g update gives

    g_j=(2/3)sum_(t>=0)3^(-t)d_(j+t).

If C_j converges to C_infinity, the other update gives

    Y_j=C_infinity(3/2)^j-(1/3)sum_(t>=0)(2/3)^t d_(j+t).

L6000 supplies that convergence on a hypothetical divergent orbit. Let K'=K intersect ker(A(2/3)), where A(z)=sum a_i z^i. The finite kernel deletes the first L convolved tail terms and the extra condition deletes the homogeneous term. With C_*=sup C_j, transport from M back to b gives

    |s(a)|<=tau_N B_Y(a),
    tau_N=(C_*/(3n_0)) sup_(j>=L+1) sum_(h>=j,epsilon_h=1) 1/n_h.

To see the weight, divide the tail at index j by Y_j=C_j(3/2)^j. Its relative size is at most C_*/(3C_j) times the reciprocal tail. Moving its weight back by L uses Y_(j+L)/Y_j=(3/2)^L C_(j+L)/C_j; the factors cancel to the displayed C_*/(3n_0). Under L6000, tau_N tends to zero. Thus any integer row in K' with nonzero s costs B_Y>=2^L/tau_N.

If a full rational spanning family in K' could be found strictly below that bill, s would vanish on K'. Row-space duality would give Y_j=H(S)d_j+c(3/2)^j, deg H<=L-1; applying 2S-3 yields the nonzero recurrence ((2X-3)H(X)-1)(S)d_j=0. Dense-scale gluing would give cyclicity. The full spanning supply is unknown. Small-vector existence and the finite rows do not provide it.

The proposed simultaneous real/2-adic Padé repair also has a quantitative gap. For the paired chart p=243,q=128,R=115, lambda=q/p, take integer A,B of degree at most N and height H with AF-B=O(z^M). The integer coordinates p^N A(lambda), p^N B(lambda) have height O(NHp^N). The real approximation and the 2-adic source identity have error bounds O(NH)p^N lambda^M and q^(-M), respectively. The proposed two-coordinate, two-place product is bounded by O(N^2 H^2)p^(2N-M). At M=N+floor(3N/4)+1, the exponent 2N-M is positive for large N (5 at N=24, 19 at N=80). This upper estimate does not deliver a negative height exponent. It is not a lower bound on the actual product or a refutation of all stronger approximations. Algebraicity of the real tail is itself unknown; the held rational-form theorem cannot be silently replaced by an algebraic-coefficient version.

## Fixed-dimensional scope and controls

The exact fixed-r multi-run identities and valuation minima of [[theory/models_computation/sparse_transport/L5196_fixed_burst_arithmetic_budget/_index|L5196 retain every offset and exceptional-space hypothesis]]. The replay checks r=2,4,8,16 on original sources 1,27,837799,2^127-1 and the two L5198 originals 3832445420437052149982714874822651 and 74402956057151348434456331992187273211. The imported [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|Corvaja--Zannier rational Subspace Theorem]] in *On the length of the continued fraction for values of quotients of power sums*, J. Théor. Nombres Bordeaux 17 (2005), pp.737--748, theorem on p.741, fixes its finite-dimensional rational forms. It does not bound their constants uniformly as r grows. The proposed increasing-dimensional use remains an open source-price problem; no density statement or changing-source tape fills it.

Actual cycle controls at N=80 have joint rank zero for 3x-1 sources 5 and 17, 5x+1 sources 13 and 17, and the ordinary 3x+1 source 1. The source 2^255-1 has joint rank one at that scale. Each uses its actual multiplier and carry, with complete intermediate parity and affine banks. The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/binary_words|binary controls]] additionally retain the differing literal block normalizations.

All these calculations preserve one positive ordinary source per assertion. No infinite 2-adic or real path is promoted to a positive integer trajectory. No bound required by content_crosslevel, variable_gap or pair_trace_r5, and no positive-boundary occupation estimate, has been obtained.

[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/native_borders|The completed two-update border calculation]] supplies the mixed identity and its aggregate future-mean formula. Its scalar maximum principle is false on an ordinary source, and bounded aggregate variation alone leaves the future source magnitude unpaid. The native price remains open at that precise point.
