---
name: theory/models_computation/burst_compression/L12731_elementary_cheap_profile_row/_proof
title: "An elementary first minimum gives a cheap nonzero point row \u2014 argument"
desc: "Pigeonhole and primitive specialization division give logarithmic height O(n log n) at cutoff n, without useful-original escape."
tags: []
sources: []
created: 2026-10-29T22:12:46Z
updated: 2026-10-29T22:12:46Z
---

# An elementary first minimum gives a cheap nonzero point row — argument

***

Use the [statement](_index.md) and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/joint_boundaries/conventions|the common profile conventions]].

Choose r linearly independent original rows of the full coefficient
matrix. Each has at most 2n+1 ones: each polynomial coordinate can
contribute at most one coefficient to a fixed equation and power.
Put B=ceil((2n+2)^(r/d)). The (B+1)^N integral vectors in {0,...,B}^N
have at most ((2n+1)B+1)^r<=((2n+2)B)^r images in these r rows.
Since B^d>=(2n+2)^r, their number is strictly larger than the number
of images. A difference is a nonzero integral kernel vector of
coefficient sup norm at most B. Every coordinate window has at most
floor(n^2/2)+t+1 coefficients, giving the stated H bound. Killing the
chosen rows kills every original row, by their rational spanning property.

The exact variable count is

    N=(2n^3-2n)/3+(2n+1)(t+1).

L12718 gives d>=(n+1)(t+1)-floor(n^2/4)-2. At t=n this is at least
3n^2/4+2n-1, so r/d=O(n) and log2 H=O(n log n). The leading
coefficient 118.5-66log2(3) of Credit is positive, proving the surplus
conclusion. For example 3^132<2^211 and 3^92<2^147 imply the exact
coarse bound Credit(n,n)>13n^2-4n+4. No unproved sharp lattice
product estimate is being imported.

If every coordinate vanishes at 8/9, the primitive polynomial 9Y-8
divides it in Z[Y], by Gauss's lemma. Division preserves its nonzero
lowest order and lowers its degree by one. The kernel equation is
preserved by division in the integral domain. The coefficient norm obeys

    ||(9Y-8)U||_1 >= 9||U||_1-8||U||_1=||U||_1.

Repeated simultaneous division terminates at a nonzero point vector
with no increased H or cutoff. This is only a first minimum. L12730
provides cheap nonzero point vectors that are also symbolically
nonzero but have zero complete originals. Pigeonhole has not escaped
the consumer's bad subspace or its actual rational pin line.
