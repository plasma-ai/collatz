---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/native_sections/fibre_obstructions
title: "Exact fibre and circuit-module obstructions"
desc: "An expensive prescribed constant fibre, a one-bit degree jump, and large circuit quotients delimit the complete-module repair."
tags: []
sources: []
created: "2026-10-30T13:55:00Z"
updated: "2026-10-30T13:55:00Z"
---

# Exact fibre and circuit-module obstructions

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/native_sections/_index|Native sections]] supplies the unchanged-source scope; [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/native_sections/conventions|the complete profile conventions]] fix all normalizations.

All results have author-recorded standing. None refutes the unrestricted useful-original supplier. The evidence retains full integer coefficient bases or witnesses; decimal logarithms describe exact inequalities and are not used for decisions.

## An expensive small constant fibre

For n=10, put the block 11000001000111111111111110011 at positions 61,...,89 and zero elsewhere. The complete weighted-cutoff-two coefficient lattice Lambda_2 has rank 12 and constant image ker_Z B(0), of rank 11 and index 1. Its zero-constant kernel is T Lambda_1, of rank 1.

Prescribe V(0)=e_20. This gives U(0)=1. The retained vectors x and z are an integral lift and a primitive generator of the zero-constant kernel. The checker proves

    2|x dot z| <= z dot z,
    x dot x > 21 * 2^840.

Every lift is x+t z for integer t. The first inequality says x is closest to zero on that affine lattice. Since ||V||_2<=sqrt(21) max_k ||V_k||_1, every such lift has coefficient mass M>2^420. The nearest norm has log2 ||x||_2=422.392374... .

In contrast, the same complete Lambda_2 already contains an unrestricted native-unit row of coefficient mass below 2^43 and primitive point norm below 2^45. Small prescribed constants therefore need not yield a small section at a chosen cutoff. This is not a lower bound for the primitive point norm of every lift and does not disprove a uniform quadratic bound. The retained cutoff-three row has the same constants e_20 and coefficient mass below 2^43; its complete ternary original is paid. Thus one extra weighted degree repairs this exact fibre. A uniform extra-degree bound remains unknown. One must price the enlarged complete module rather than insist on keeping a short basis of its lower-degree layer.

At n=6 mask21845, cutoff 7, the constant image has index 8 in ker_Z B(0). The vector (1,0,-1,1,0,...,0) has no integral lift at this cutoff. The image nevertheless has full rank modulo 3. Integral lifting of every constant vector is stronger than native-fibre generation even before height enters.

## A one-bit degree obstruction

For the zero word the Gaussian rows, indexed by j=0,...,n, are

    V^j_(j+l)=(-1)^(n-l) T^floor((l-j)^2/4) [n choose l]_T,
    V^j_k=0 outside j<=k<=j+n.

The exponent in an imposed row simplifies to binom(l,2)-a*l plus a constant independent of l. The Gaussian binomial identity makes the row sum a monomial times product_(r=0)^(n-1)(1-T^(r-a)), which vanishes for 0<=a<n. Elementary maximization gives weighted degree -j(n-j); the nonnegative Gaussian coefficients sum to binom(n,l), giving mass at most 2^n. For a=n the least-order term is unique (l=n), so relative native depth is zero at bases three and five. The rows are rationally independent because their first nonzero columns are distinct. The finite checks for 2<=n<=12 verify these formulas at base three. At n=4 they give five independent rational directions with maximal weighted degree zero.

Change only epsilon_35 from 0 to 1. The four rows j=1,...,4 remain in the kernel, have first coordinate zero and degrees -3,-4,-3,0. Their shifts through cutoff 5 have total dimension 34. A modular constraint rank together with these exact independent rows proves that they exhaust the rational coefficient kernel through cutoff 5. The retained cofactor row on columns 0,...,4 has degree 6 and nonzero first coordinate. Hence d_max changes from 0 to 6. In particular, a bound of at most n for each one-bit change is false.

This does not refute d_max<=n^2. It also does not force an expensive useful row: the surviving Gaussian row j=n is already a degree-zero native escape.

## Independent circuits can miss most of the polynomial module

Start with all n+1 primitive consecutive cofactor circuits. Cancel repeated weighted leading positions using integral combinations, then divide the full common polynomial factor. At n6 mask21845 this produces a degree-one row with native depth 4 and log2 F=6.139328... . Its complete price improves on the tested circuits.

For both order-ten stress words the starting circuits already have distinct weighted leading positions. Ordinary leading-position reduction makes no move. They span over Q(T) but form a proper Q[T] submodule:

| Word | Sum of circuit degrees | Sum of complete minimal degrees | Q-dimension of the quotient |
| --- | ---: | ---: | ---: |
| mask237124727 | 1501 | -6 | 1507 |
| expensive | 1578 | 21 | 1557 |

Distinct leading positions give the predictable-degree formula for the circuit module. The complete cutoff-zero space for the first word has rank 17 and constant rank 11; the expensive cutoff-two space has rank 12 and constant rank 11. The constant ranks prove full rational-module spanning at those cutoffs. The complete sums of minimal degrees are therefore 11-17=-6 and 33-12=21. Subtracting Hilbert functions for large cutoff gives the stated quotient dimensions. This is a rational polynomial quotient; it does not remove any integral coefficient prime.

## Tested local repair and remaining link

Integral constant relation vectors produce combinations divisible by T, T-1 or T+1. Divide exactly, remove further common factors, and reduce again. On mask237124727 the tested sequence reduces the degree sum from 1501 to 1496. On the expensive word it reduces 1578 to 1545. The final families have full evaluated rank at 0,1,-1, so these three factors offer no further relation. Their best prices do not improve the initial useful circuits. Every retained final row satisfies the native escape threshold.

The exact final families are checked independently for integral polynomial kernel membership, weighted leading positions, native cancellation and these three evaluation ranks. They are not claimed complete; neither is the tested saturation procedure claimed canonical. Repeating these three linear factors cannot establish the missing uniform result.

The best surviving repair permits replacement of the entire coefficient basis and additional degree, retaining only a relative native escape rather than a prescribed constant vector. The complete finite coefficient spaces already succeed on both order-ten stress words. What is missing is a uniform bound on degree and coefficient cost for that repair, along with control of higher initial coefficients in cancelling path components.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/native_sections/polynomial_geometry|The integral fibre and conditional rational height arguments]] separate existence from price; [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/native_sections/relative_initial|the relative escape theorem]] states the needed native condition. H, N and GE1-GE3 in [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/native_sections/_index|the end-to-end sketch]] remain independently open.
