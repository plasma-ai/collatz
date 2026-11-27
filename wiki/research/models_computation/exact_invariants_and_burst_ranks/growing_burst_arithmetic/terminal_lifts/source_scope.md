---
name: research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/terminal_lifts/source_scope
title: "Original sources, burst products and native prices"
desc: "Exact multiplier and carry normalization, fixed-dimensional scope, and native coset price limitations."
tags: []
sources: []
created: 2026-10-29T09:07:23Z
updated: 2026-10-29T09:07:23Z
---

# Original sources, burst products and native prices

***

For an ordinary odd source n_i with n_i+1=2^k_i*v_i, a complete odd burst followed by its even tail e_i obeys

    2^(k_i+e_i)n_(i+1)=3^k_i(n_i+1)-2^k_i.

The multiplicative correction is1+[1-(2/3)^k_i]/n_i. Its logarithm is at most 1/(n_i log 2). On a distinct prefix this may be summed using [[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000's reciprocal bound]], with that premise's recorded qualification. On the cycle at 1, every burst has k=e=1 and the deficit r(2-log2 3) is unbounded; the error is exactly that deficit. Positivity without distinctness cannot justify a uniform error bound.

For fixed r the forms in [[theory/models_computation/sparse_transport/L5196_fixed_burst_arithmetic_budget/_index|L5196's fixed-burst estimate]] give

    X+sum_j U_j=2^D*v_(r-1),
    X=3^(sum_(i<r-1)k_i)*v_0,
    U_j=(2^e_j-1)*2^A_j*3^B_j,
    product=[v_0/3^v3(v_0)]*2^(-D)
            *product_j[(2^e_j-1)/3^v3(2^e_j-1)]
            <=2^(log2(n_0+1)-sum_i k_i).

Here A_j=sum_(1<=i<=j)k_i+sum_(i<j)e_i, B_j=sum_(j<i<r-1)k_i, and D=sum_(1<=i<r)k_i+sum_(i<r-1)e_i. All intermediate partial-sum valuations are exact. Fixed exceptional hyperplanes may be eliminated by connecting gaps tending to infinity; bounded gaps can be fixed and grouped on a subsequence. The grouped constants depend on those fixed gaps. Neither step bounds their accumulated size when r grows. A quantitative count of exceptional spaces is not a bound on all solution heights.

The evidence replays the products for r=2,4,8,16 on27,837799,2^20-1 and three actual primitive short-chain originals from [[theory/models_computation/sparse_transport/L5198_primitive_short_chain_grouping/_index|L5198's changing-source control]]. It keeps the coordinate gcd and each intermediate valuation. These short chains do not refute an odd-excess-only supplier and do not supply one unchanged-source estimate.

## Actual affine controls

For the odd update(mn+c)/2 put h=(m-2)n+c. An odd step multiplies h by m/2. Thus the correct complete-burst identity is

    (m-2)2^(k+e)n'=m^k((m-2)n+c)-c2^k.

For 5x+1 the substitution is3n+1, not n+1. At source 1 the actual burst has k=2,e=3 and gives 96=100-4; the expression with n+1 would give 32=46. The fixed-dimensional product can be transported to places infinity,2,5 only with its actual source height and congruence guard. It is not a descent theorem. The native multiplier-three argument must use its drift beyond identities also valid for 5x+1.

Actual 3x-1 cycles at5,17 and 5x+1 cycles at 1,13 have rank-zero source/direction images at N24. A finite five-map prefix from 7 is only a finite prefix. The evidence never labels it divergent.

## What a native representative can and cannot change

[[theory/models_computation/growing_burst_arithmetic/L11605_native_price_factorization/_index|L11605 gives P=F0*W*X]], with F0 between 1/R_N and 1, W an endpoint orbit mean, and X>=1. The exact original 27,N24 and 837799,N80 canonical and retained optimal rows are included as input witnesses. Their full original banks, conductor, nonzero Gamma and factorization are checked. Optimality itself remains the separate [[theory/models_computation/growing_burst_arithmetic/L8202_normalized_directional_optimum/_index|L8202 primal-dual result]].

Both retained optimal rows have nonzero source value. Rescaling one rationally to the canonical row's source value preserves P but produces a nonintegral vector in each example. It therefore does not show that a fixed integer source-value coset attains the unrestricted optimum. This leaves affordable alternative integer representatives open.

The original 27 companion is(-255,9,3,162,-201,27,94), with determinant ratio 255/94. It annihilates its six original windows and fails at the seventh. The primes 5,17,47 are real charges for that representation. Calling a local companion primitive does not remove them; finding a saturated scalar image elsewhere also does not price its preimage.

The exact pair and triple image bases from [[theory/models_computation/growing_burst_arithmetic/L11604_source_conductor_image/_index|L11604 the source-conductor identity]] are retained for both originals, the Mersenne burst, the primitive short chains and the actual cycles. Native source 27,N24 has pair index 9565938 and source-coordinate gcd 81. Source 837799,N80 has pair index 38766491335360039793593446 and source-coordinate gcd 14348907. These finite data neither prove a general prime-support statement nor bound the norm of a useful lift.
