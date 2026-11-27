---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/profile_sections/conventions
title: "Polynomial and evaluated profile conventions"
desc: "Complete fixed-prefix profiles, native originals, prices and source distinctions."
tags: []
sources: []
created: 2026-10-30T01:34:00Z
updated: 2026-10-30T01:34:00Z
---

# Polynomial and evaluated profile conventions

***

Fix one infinite binary word epsilon_j, j>=0, C_j=sum_(a<j)epsilon_a,
n>=2, M=8n, d=2n, and b in {3,5}. Put h=b^2, q=8/h, z=128/b^5, and

    Phi(v)=binomial(v,2)+C_(M+v)-C_M,
    o_k=n^2-floor(k^2/4),
    s_k=floor(n^2+nk-3k^2/4), w_k=s_k-o_k,
    E=68n^2+46n, V=120n^2+75n+7, W0=V+3n(n-1)/2.

For the polynomial supplier, L_t consists of the integral rows R with
ord R_k>=o_k, deg R_k<=s_k+t and every identity
sum_k Y^Phi(i-k)R_k=0, i=1,...,n. Clear a Laurent equation by a monomial
if necessary; retain every coefficient equation. Define H(R)=max_k||R_k||_1.

The evaluated supplier retains the same coefficient windows and requires
only sum_k q^Phi(i-k)R_k(q)=0. It is a larger lattice. No statement about
its cheap rows is silently transferred to L_t.

For rational coefficient vector r set

    Q_r(X)=sum_k r_k(q^M X)^k,
    S_j(X)=sum_(a=0)^j q^(binomial(a,2)+C_a)X^a,
    P_r(X)=sum_k r_k(q^M X)^k S_(M-k)(X).

The n equations are exactly the vanishing of coefficients M+1,...,M+n
of Q_r F-P_r, where F(X)=sum_(j>=0)q^(binomial(j,2)+C_j)X^j.
The real and two-adic evaluations of the infinite series are not identified.
Only rational prefix sums enter the real height bound.

The uniform original map of a profile row is

    Omega_t(R)=b^(E+2t)(P_(R(q))(z),Q_(R(q))(z)).

It is integral. If a common polynomial degree D is used in computation,
first form h^D R(q), keep b^E and h^D, and divide both complete integers
by b^(2D-2t) exactly. Native row-relative savings are additional proved
divisions, not replacements of this linear map.

For b=3 the coefficient-height credit is

    Credit(n,t)=(118.5-66log2(3))n^2+(73.5-46log2(3))n
                 +7-log2(5)-2tlog2(3).

Its leading coefficient is positive; replacing 3 by 5 makes it negative.
These are binary increasing-ramp prices, not prices for arbitrary schedules.
The base-five evaluated equations must be built at q=8/25 separately.

An eligible ordinary positive source enters through L4467 as one fixed
pin F_2(128/243)=1+b_0>=129. The signed-three pin is 1-b_0. Formal binary
words, changing finite realizers, rational shadows and densities do not
supply this source or its cofinal future. H, arbitrary no33 beyond ramps,
and the three separate language exclusions remain open.

The finite structured word is 0^(n-2)1^(2n-1)01 in positions
6n+1,...,9n-1, with every other prefix bit zero. The irregular order-ten
word is 11000001000111111111111110011 on those positions, again with
all other prefix bits zero. A right-edge word has its sole bit at 9n-1;
a left-edge word has its sole bit at 6n+1. The retained TM and seeded
random fixtures use their complete explicit prefixes in the assets.
They are finite fixtures, not an assertion about one cofinal realization.
