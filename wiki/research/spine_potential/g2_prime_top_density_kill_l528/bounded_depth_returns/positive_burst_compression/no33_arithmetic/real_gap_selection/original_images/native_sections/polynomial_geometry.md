---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/native_sections/polynomial_geometry
title: "Polynomial kernel geometry and its remaining price"
desc: "Integral constant fibres and a conditional rational spanning estimate separate existence from an affordable native section."
tags: []
sources: []
created: "2026-10-30T13:55:00Z"
updated: "2026-10-30T13:55:00Z"
---

# Polynomial kernel geometry and its remaining price

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/native_sections/_index|Native sections]] supplies the unchanged-source scope; [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/native_sections/conventions|the complete profile conventions]] fix all normalizations.

All arguments here are author-recorded. They give no ordinary-source acquisition and no uniform supplier. Put R=Z[T], let B consist of the imposed rows a=0,...,n-1, and let B+ include a=n. Write K=ker_R B and

    B_(a,k)=T^e_(a,k),
    e_(a,k)=floor((k-2a-1)^2/4)+C_(9n-3a)-C_(9n-a-k),
    w_k=nk-ceil(k^2/2).

## Exact constant fibre

The even-column square block of B+(0) is tridiagonal with diagonal 1. A superdiagonal 1 requires its two bits to be 00; the opposite subdiagonal 1 requires overlapping bits to be 11. Opposite entries therefore cannot both be 1. Every nonidentity tridiagonal permutation includes an adjacent transposition, whose product vanishes. The determinant is exactly 1. The imposed even block E, using columns 0,2,...,2n-2, likewise has det E(0)=1.

Partition B=[E F] and set f=det E. For any c=(c_E,c_F) in ker_Z B(0), define

    V_F=f c_F,
    V_E=-adj(E)F c_F.

Then BV=0, all coefficients are integral, and V(0)=c. Conversely, a kernel row with zero constant terms is T times another integral kernel row. Thus

    K/TK = ker_Z B(0),
    K/(3,T)K = F_3^(n+1).

The extended even cofactor row has row-zero image 1 at T=0. Consequently c -> B_n(0)c maps ker_Z B(0) onto Z. Any family spanning the displayed fibre modulo 3 contains a native-unit row. This proves existence of exact polynomial lifts, with no bound on their weighted degree or coefficient height. The crude adjugate construction has cubic degree.

## Hankel identity

Define

    c_k=3k^2/4-k/2-[k even]/4,
    r_a=(2a+1)^2/4+a^2/2+C_(9n-3a),
    eta(s)=-s^2/2-C_(9n-s).

Expansion gives e_(a,k)=c_k+r_a+eta(a+k). Over Q(T^(1/4)), B is diagonally equivalent to a Hankel matrix. With L(x^s)=T^eta(s), a row V corresponds to p(x)=sum_k T^c_k V_k x^k satisfying L(x^a p)=0 for a<n; row zero is T^r_n L(x^n p).

This identity does not prove all Hankel minors nonzero. A full orthogonal-polynomial construction needs every minor it divides by; the two even unit minors alone do not supply those premises.

## Conditional short rational spanning family

Let K_Q=ker_Q[T] B and let d_max be the least cutoff whose weighted-degree-bounded rows span K_Q over Q(T). For D>=d_max, let Lambda_D be the complete integer coefficient lattice, N its number of coefficient slots and r its rank. Put s=D-d_max and m=r-s.

For a proper saturated Q[T] submodule M of K_Q of rank at most n, select a row g of degree at most d_max outside M. Its shifts g,Tg,...,T^s g are independent modulo M: any nonzero polynomial relation would contradict saturation. Hence M_D has codimension at least s+1 in K_D. Any m independent constant-coefficient lattice vectors must therefore span K_Q over Q(T).

Let lambda_i be the Euclidean successive minima of Lambda_D. Each is at least 1. Choose independent rows of the coefficient constraint matrix. Each has at most 2n+1 unit entries. The primitive-kernel covolume formula and Hadamard give

    det Lambda_D <= (2n+1)^((N-r)/2).

Minkowski's second theorem, together with lambda_i>=1, now gives

    log2 lambda_m <=
      ((N-r)/2 log2(2n+1)+log2(2^r/vol(B_r))) / (s+1).

The first m vectors span rationally, and each component's coefficient mass is at most sqrt(N) times the Euclidean norm. Conditionally on d_max<=c n^2, taking D=d_max+ceil(n^(3/2)) gives

    log2 M + D log2 9 <= c log2(9)n^2+O(n^(3/2)log n).

The constants in this conditional estimate are uniform over binary words. Two premises remain distinct: a useful uniform bound on d_max, and an affordable row whose native specialization escapes. Rational spanning does not imply generation of K/(3,T)K. A coefficient index divisible by 3 can destroy that implication. Neither premise is proved here.

## Layer identity and its limit

Constant evaluation on Lambda_D has primitive kernel T Lambda_(D-1), since its quotient embeds in Z^(2n+1). Coefficient shifting is an isometry, so the orthogonally projected quotient lattice has covolume det Lambda_D / det Lambda_(D-1). A small quotient determinant need not bound its last minimum or the cost of lifting a projected vector. The exact constant-fibre examples below isolate this second issue.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/native_sections/fibre_obstructions|Exact affine fibres and circuit quotients]] give the failure points; [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/native_sections/relative_initial|relative initial forms]] give a weaker escape condition that can avoid prescribing constants.
