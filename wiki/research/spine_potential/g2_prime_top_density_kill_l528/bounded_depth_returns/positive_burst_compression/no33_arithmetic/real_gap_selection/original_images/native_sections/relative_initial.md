---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/native_sections/relative_initial
title: "Relative initial forms and native escape"
desc: "A signed path-matching formula controls noncancelling circuits; higher native multiplicity and complete-module price remain open."
tags: []
sources: []
created: "2026-10-30T13:55:00Z"
updated: "2026-10-30T13:55:00Z"
---

# Relative initial forms and native escape

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/native_sections/_index|Native sections]] supplies the unchanged-source scope; [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/native_sections/conventions|the complete profile conventions]] fix all normalizations.

These statements and computations are author-recorded. For an integral polynomial kernel row V, let

    m=min_k(e_(n,k)+ord_T V_k),
    W_k=T^(-m) B_(n,k)V_k,
    R=sum_k W_k.

Suppose some W_k(0) is prime to the native base b, and the first nonzero coefficient of R, in degree r, is also prime to b. Evaluation at T=b^2/8 gives

    delta_b=2r.

Indeed each denominator is a power of 8, the least individual native valuation is 2m, and the first term of the sum has valuation 2(m+r), strictly below every later term. Common integer clearing and primitive division subtract the same valuation from numerator and denominator. Thus r<=6n+1 suffices for L12758. The full bound F_b<=M(b^2)^D still holds. This replaces a sufficient native-unit constant term with a relative criterion; it does not remove the height bill.

## Initial determinant coefficient as a path matching sum

Take consecutive rows 0,...,m-1 and sorted columns k_0<...<k_(m-1). The diagonal assignment has exponent

    tau=sum_a e_(a,k_a).

For adjacent rows and adjacent integer columns the swap cost is

    kappa_s=1+epsilon_(9n-s-1)-epsilon_(9n-s-2),  s=a+k.

It belongs to {0,1,2}, and two consecutive kappas cannot both vanish. A general inversion-rectangle cost is the sum of these adjacent costs. It is positive if either rectangle dimension exceeds 1. Uncrossing therefore proves that tau is minimal and that every optimal nonidentity permutation is a product of disjoint adjacent swaps. Such a swap is allowed precisely when k_(a+1)=k_a+1 and kappa_(a+k_a)=0.

Make a path on the m diagonal positions with exactly those allowed edges. Then

    [T^tau] det = sum_(path matchings M) (-1)^|M|.

On a connected component of l vertices, the value is f_l, where f_0=f_1=1 and f_l=f_(l-1)-f_(l-2). It is zero exactly for l congruent to 2 modulo 3, and otherwise is 1 or -1. Multiply over components.

If an extended (n+1)-row minor has nonzero first coefficient, its signed cofactor circuit has delta_3=delta_5=0. To see this, expand in the last row: all term orders are at least tau, and a nonzero sum at tau forces a term there. Every cofactor's first coefficient is itself 0 or a unit by the same path argument. Full common polynomial-factor removal and point clearing leave relative cancellation unchanged.

This is an initial-coefficient theorem only. When a path component cancels, subsequent coefficients can have native factors. The retained checker reproduces 168 minors, including nonconsecutive column sets, and the following exact witness.

## A native resonance beyond constant depth six

For the retained n=16 binary prefix and consecutive support 15,...,31, the primitive circuit has minimum individual order 0, with leading coefficients -1 and 1. Its row-zero polynomial begins

    U=T^3(-3-21T-50T^2+T^3+261T^4+534T^5+40T^6-1649T^7+...).

At T=9/8 its relative native depth is 7: the leading term has valuation 7 and every later term valuation at least 9. At T=25/8 the depth is 6. The extended determinant has tropical exponent 328 but actual order 333 and leading coefficient 3. Thus the heuristic delta_3<=6 is false. This does not refute the sufficient threshold 12n+2=194.

The complete weighted degree is 648 and original exponent E=18144. The primitive point norms have log2 F_3=2062.680332... and log2 F_5=3015.429380... . The ternary original is paid at pin 129; the native-five direct bill is not. Both complete originals escape the pin. The data contain the entire prefix and polynomial row, and the checker recomputes the native valuations, full originals and exact bill inequalities.

## Scalar polynomial normalization with its price

If V=g(T)W with g and W integral and d=deg g, weighted degrees satisfy D(V)=D(W)+d. For g(b^2/8) nonzero, the complete point rows before primitive reduction satisfy

    Z(V)=H_g Z(W),
    H_g=8^d g(b^2/8) in Z,  H_g != 0.

Consequently F_b(Z(W))=F_b(Z(V))/|H_g|<=F_b(Z(V)), with unchanged relative native cancellation. This is a point-norm identity; coefficient mass need not decrease. If H_g=0 the input point row is zero and supplies no useful comparison. For g=T-1 the factors are 1 at base three and 17 at base five.

The integer combination needed to create a common factor still has to be priced. The open repair is to preserve a nonvanishing relative initial form while reducing and saturating the complete weighted module, with the cost of every combination retained. Native depth of the higher terms in cancelling path components and the uniform degree-height estimate remain open.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/native_sections/fibre_obstructions|The exact circuit quotient and local saturation tests]] explain why independent consecutive circuits alone do not complete this repair.
