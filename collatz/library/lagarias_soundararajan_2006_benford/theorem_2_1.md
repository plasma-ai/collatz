---
name: library/lagarias_soundararajan_2006_benford/theorem_2_1
title: "Theorem 2.1: finite-prefix Benford discrepancy"
desc: |
  An exceptional-set estimate for first N iterates, for fixed integer base and X at least 2^N.
tags: []
sources: []
created: 2026-09-05T00:00:00Z
updated: 2026-09-05T00:00:00Z
---

# Theorem 2.1: finite-prefix Benford discrepancy

[[library/lagarias_soundararajan_2006_benford/_index|Source digest]]

***

Fix an integer base `B>=2`. Use the shortcut map `T(n)=n/2` for even
positive integers and `T(n)=(3n+1)/2` for odd integers. For an integer
seed `x0`, put `xk=T^k(x0)`. For a list `Y=(y1,...,yN)`, define normalized
interval discrepancy by

    D(Y) = sup_{0 <= a <= b <= 1}
           | #{k : a <= fractional_part(yk) < b}/N - (b-a) |.

The list counts multiplicities. This is interval discrepancy, not unnormalized
count discrepancy or only the star discrepancy over intervals starting at zero.

For every integer `N>=1` and every real `X>=2^N`, all but at most
`c(B) N^(-1/36) X` integer seeds in `1<=x0<=X` satisfy

    D((log_B(x1),...,log_B(xN))) <= 2 N^(-1/36),

where `c(B)>0` depends only on `B`. The first iterate is `x1`; both odd and
even iterates are used, and bases that are powers of two are included.

**Read status: claims checked; proof not verified.** This is Theorem 2.1,
p. 5 of the [August 2006 version](https://arxiv.org/pdf/math/0509175v2), with
discrepancy defined on p. 4. Sections 3–4 develop exponential-sum and random-walk
estimates; Section 5 supplies the approximation to actual iterates and the
proof of the theorem. No independent proof audit is recorded here.

The dependence `X>=2^N` is essential to the retained statement. It does not
permit taking `N` to infinity while holding an individual seed fixed, or
conclude convergence, digit independence, or a distribution law for an entire
infinite Collatz orbit.
