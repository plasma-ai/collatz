---
name: research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/phase_filtration/finite_tests
desc: Exact lattice witnesses, interval sign tests and actual integer moment counts distinguish signed savings from complete return prices.
tags: []
sources: []
created: 2026-10-29T03:30:52Z
updated: 2026-10-29T03:30:52Z
---

# research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/phase_filtration/finite_tests

## Full lattice rather than a chosen sparse relation

Use [[theory/g1_tower/L11121_full_phase_harmonic_tail/_index|L11121's notation]]:
e_h=(h,valuations(v_h/v_0)) and w_vector=(1,valuations(3/2)).
At source 871, the head at time 52 has exact order 367 modulo the integer
lattice of w and all previous heads. One membership certificate is

    367e_52=-196w-367e_4-23e_18+367e_24-114e_31
                       +218e_38+57e_41+23e_45+92e_46.

A linear functional modulo 367 pairs to zero with every old generator and
to one with e_52. Its time coefficient is 16; its nonzero prime
coefficients are

    2:77, 3:61, 5:363, 7:117, 11:193, 13:41, 23:289,
    29:82, 47:1, 59:128, 73:355, 109:217, 127:50,
    131:177, 191:95, 599:223, 1063:226, 1889:229, 8501:335.

Together these prove exact order, independently of a floating or saturated
lattice calculation. This block has one row, so |r|<=sqrt(2)-1<5/12.
Its full signed mean at scale one has absolute value at most

    2(5/12)^367 / [367(1-(5/12)^367)] < 10^(-141).

The later heads at 54,57,76,84,90 have order one in their full old
lattices. A denominator from one selected relation is not generally the
conditional order.

## A dependent positive phase has no universal signed sign

For B=1+z and P=z^m, compare the actual logarithmic mass with the mass
after multiplying P by an independent uniform circle. Here |P|=1,
|B|^2=2+2cos(theta), and the fresh-phase mass is the mean of log D, with

    D=(2+|B|^2+sqrt((2+|B|^2)^2-4|B|^2))/2.

The difference is the signed mean of kappa. Deterministic interval
quadrature gives the following enclosing intervals.

| m | Integral of kappa |
| --- | --- |
| 2 | [-0.138961,-0.135891] |
| 3 | [0.022514,0.026351] |

These are positive-coefficient phase models, not claimed integer Collatz
prefixes. They refute a generic dependent-phase sign rule, not an
H1-specific rule. The evidence uses 4096 midpoint values with 40-decimal
outward interval arithmetic. The angular derivative of
log(1+|Q|^2) is at most |Q'|. It is therefore at most m+1 for
Q=1+z+z^m; the fresh mean can be represented with Q=1+z+zeta and has
derivative at most one. The total mean quadrature error is at most
pi(m+2)/(2*4096), bounded rationally using pi<22/7. This proves the
displayed signs without a sampling assumption.

## Signed credit at one actual integer

For source 97 the first heads are 0,2,4,8,9 with marks 98,74,56,95,48.
The exact normalized relation is eta_9=w eta_4^2. At the insertion from
cut 9 to cut 14, the old and new graphs are

    B=D_2(w)(1+eta_2)+eta_4 D_4(w)+eta_8,
    P=w eta_4^2 D_5(w).

The four variables w,eta_2,eta_4,eta_8 are independent characters.
Let d_k be the actual 2k-th moment minus the moment with an independent
circle multiplying P. Exact timed multiplicative counts give

| k | Actual moment | Fresh-phase moment | d_k |
| --- | --- | --- | --- |
| 1 | 14 | 14 | 0 |
| 2 | 822 | 714 | 108 |
| 3 | 79334 | 59144 | 20190 |

Every d_k is nonnegative: grouping the nonnegative coefficient counts
after forgetting the number of new-block factors can only increase the
sum of their squares. For lambda N^2<1 the signed mass difference is

    sum_(k>=1) (-1)^(k+1) lambda^k d_k/k.

At lambda=1/60236288 its leading nonzero term is -54lambda^2; the tail
has absolute value at most (196lambda)^3/[3(1-196lambda)], strictly
smaller than 54lambda^2. Thus the signed credit is strictly negative.
Its complete return cost is nevertheless positive: the mass from cut 9
to cut 14 increases by at least 5lambda-411lambda^2>0, using the first
two actual moments and log(1+y)>=y-y^2/2 for y>=0.

At the source-871 insertions 54->57,57->61,76->83,84->89,90->91, the
first three moment differences are exactly zero. This is a finite
low-order statement, not the vanishing of the entire signed mean.

## Every omitted harmonic remains charged

For a length b block of finite order q, retaining L multiples of q leaves
absolute signed-mean error at most

    2 rho_b^(q(L+1)) / [q(L+1)(1-rho_b^q)],
    rho_b=b/(sqrt(1+b^2)+1).

The finite tests use L=11 at source 97's head 9. At source 871 the
head/cutoff pairs are (52,0),(54,14),(57,19),(76,35),(84,26),(90,6).
All omitted contributions together are enclosed as follows. New independent
phases contribute zero signed mean; the initial block has r=0.

| Source | Complete cut | Absolute mean-tail upper bound |
| --- | --- | --- |
| 97 | 9 | 0 |
| 97 | 14 | 0.085237 |
| 871 | 76 | 0.006748 |
| 871 | 84 | 0.009236 |
| 871 | 91 | 0.012180 |

These bounds concern the truncation error only. No quadrature value for
the retained actual-source balance is asserted as a certified upper bound.
The infinite length-independent bound and summable choice of cutoffs are
the analytic theorem L11121.

## Complete polynomial controls

At source 4, cut 3, the correction

    h=1-(3/16)[s chi(3/5)+s^2 chi(2/5)+s chi(2/3)]

has complete energy 55/16, including graph-product rows through time four.
On the cycles with (a,c,n,p)=(3,1,1,2),(3,-1,5,3),(5,1,13,7), the
multiplier 1-s^p has complete energy 2+2p. These tests preserve both
norms, endpoints, and the original source. They do not turn a finite
improvement into the all-level upper estimate.

All listed finite calculations are recomputed by
[[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/phase_filtration/evidence/_index|the evidence entry point]].
