---
name: theory/models_computation/burst_compression/L12745_gaussian_terminal_evaluated_spans/_proof
title: "Explicit Gaussian and terminal-bit evaluated spans \u2014 argument"
desc: "Complete author argument and exact scope of the stated result."
tags: []
sources: []
created: 2026-10-30T03:56:16Z
updated: 2026-10-30T03:56:16Z
---

# Explicit Gaussian and terminal-bit evaluated spans — argument

***

Use the [statement](_index.md) and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/full_spans/conventions|the common conventions]].

The same algebra works for h=9 or 25. Define the integral homogeneous
Gaussian coefficient

    G_(n,l)(8,h)=h^(l(n-l)) [n,l]_(8/h),
    d_(j,l)=floor((l-j)^2/4).

The usual Gaussian recursion proves integrality and
0<[n,l]_q<=binom(n,l). For j=0,...,n define a vector supported on
j,...,j+n by

    Z^j_(j+l)=(-1)^(n-l) (8h)^d_(j,l) G_(n,l)(8,h).

Every coordinate is integral and

    F(Z^j)=h^(-j(n-j)) max_(0<=l<=n) q^d_(j,l) [n,l]_q
           <=2^n h^(-j(n-j)) <=2^n.

Indeed w_(j+l)=2d_(j,l)+l(n-l)+j(n-j). To check the equations set

    p_Z(T)=sum_k Z_k 8^(o_k+binom(k+1,2))
                        h^(-s_k-binom(k+1,2)) T^k.

After harmless row scaling the zero-word equations are p_Z(q^-i)=0,
i=1,...,n. The displayed Z^j give scalar multiples of

    T^j product_(i=1)^n (8^i T-h^i).

Their first supported coordinates are nonzero, so the n+1 vectors are
independent and span the rational kernel. They need not generate its full
integral lattice. Their exact coefficients, not only image ranks, are known.

## Terminal-bit replacement

A sole local bit at M+n-1 changes only equation n, column zero by q.
Thus Z^1,...,Z^n remain solutions. Put

    N=n(n-1)/2,
    D=product_(i=1)^(n-1)(h^i-8^i),
    f(T)=product_(i=1)^n(8^i T-h^i),
    g(T)=product_(i=1)^(n-1)(8^i T-h^i),
    beta=h D+(-1)^n(h-8)8^N,
    gamma=(-1)^n(h-8)h^n8^N,
    p(T)=beta f(T)+gamma g(T).

The first n-1 equations vanish. At q^-n, use

    g(q^-n)=h^N D/8^N,
    p(0)=(-1)^n h^(n(n+1)/2+1) D

to check p(q^-n)+(q-1)p(0)=0. In particular p(0) is nonzero.
Normalize its coefficients into a point row by

    Z_k=8^(n^2) h^(-(3n^2+n)/2) p_k
          h^(s_k+binom(k+1,2)) / 8^(o_k+binom(k+1,2)).

This is integral. The f summand is Z^0; the normalized h^n g summand is
integral by the same coefficient factorization and has F<=2^(n-1).
Consequently

    F(Z)<=2^n (h^(N+1)+(3/2)(h-8)8^N)
          <=2^(n+2) h^(N+1)       (h=9,25; n>=2).

Together with Z^1,...,Z^n this is a full integral rational span. At h=9
its leading log2 price is log2(3)n^2, well below the complete credit.
The construction and exact original-rank premise therefore price this
calibration uniformly. At h=25 all native 25^D and 5^E factors remain;
the complete binary-ramp credit is negative.

Exact formula checks at n=4,6,8,10,16,20 pass in both native bases. At base
three the primitive terminal replacement has log2 F approximately
19.276,47.192,87.104,139.310,375.518,597.455. These displayed numbers are
illustrations; the symbolic bound is the all-order warrant.

This evaluated calibration overlaps the ordinary-source classes already covered by [[theory/models_computation/burst_compression/L12106_sharp_edge_profile_cutoffs/_index|L12106]] and [[theory/models_computation/burst_compression/L12109_paid_constant_block_original_pairs/_index|L12109]]. It does not extend their source coverage.
