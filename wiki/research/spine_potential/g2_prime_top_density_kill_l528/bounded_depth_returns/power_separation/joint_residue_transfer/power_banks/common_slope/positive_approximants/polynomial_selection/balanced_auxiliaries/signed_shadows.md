---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/signed_shadows
title: "Signed binary coordinates and nearest-integer shadows"
desc: "The signed coordinate has residue 98 modulo 115; class-free paths are equivalent to a 243/128 nearest-integer confinement problem, with no classical Mahler implication."
tags: []
sources: []
created: 2026-10-28T17:07:03Z
updated: 2026-12-09T06:46:49Z
---

# Signed binary coordinates and nearest-integer shadows

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/_index|..]]

***

The unsigned literal dictionary is
[[theory/g2_divergence/L4791_binary_macro_paid_exclusion/_index|L4791]]:

    128 y'=243 y+115 e, e in {0,1}, y=106 mod115.

Its correct signed change is Y=2y+1 and s=2e-1. Thus

    128 Y'=243 Y+115 s, s in {-1,+1},
    Y=98 mod115, Y=-s mod256.

For the actual 32 macro z=680 to z'=1292, y=2176 and y'=4131.
Replacing e=0 by s=-1 while retaining y makes the recurrence wrong by
115. The signed states are Y=4353 and Y'=8263. Coordinates, cosets and
source prices must change together.

## Class-free equivalence

Let p=243, q=128, R=p-q, r=p/q, x=q/p. In this section consider the
class-free signed system qY'=pY+Rs, s in {-1,+1}.

Write Y_k=q m_k-s_k. The next equation gives

    q m_(k+1)-p m_k=s_(k+1)-s_k.

Since q is even and p odd, every m_k is even on an infinite path. Put
m_k=2n_k and d_k=(s_(k+1)-s_k)/2. Then q n_(k+1)=p n_k+d_k.
For a sign word set R_k=(R/p) sum_(j>=0) s_(k+j)x^j. The real limit
xi exists with Y_k=xi r^k-R_k, |R_k|<=1. Hence

    rho_k=(xi/(2q)) r^k-n_k=(R_k-s_k)/(2q).

For s_k=+1 this is in [-1/p,0], and for s_k=-1 in [0,1/p]. An endpoint
of absolute size 1/p requires the opposite constant sign at all later
positions. An eventually constant integral tail is a fixed point: iterating
q(Y'+s)=p(Y+s) forces q^h to divide Y+s for every h. A predecessor
using the opposite sign would be plus or minus (p-2q)/p, which is not an
integer. Thus a nonfixed integer path gives |rho_k|<1/p. Its xi is
nonzero; xi=0 would force |Y_k|<=1 and hence a fixed point.

Conversely suppose eta != 0 and ||eta r^k||<1/p for all k. Let n_k be
the nearest integer, rho_k=eta r^k-n_k, and

    d_k=p rho_k-q rho_(k+1)=q n_(k+1)-p n_k.

This integer has absolute value less than (p+q)/p<2. Also
p rho_k=sum_(j>=0) d_(k+j)x^j. Consecutive nonzero d's must alternate:
two consecutive +1 entries at distance h>=1 would give

    p rho_k=1+x^h(1+x p rho_(k+h+1))>1,

since |p rho_(k+h+1)|<1 and x<1; the negative case is symmetric.
The nonzero d's are therefore differences of a sign word. The integers
Y_k=2q n_k-s_k satisfy the signed recurrence and are unbounded because
eta != 0. This proves the class-free equivalence.

Standing: **proved at author standing for the class-free system**. GE_bin
additionally requires Y>1 and Y=98 modulo 115. A class-free exclusion
would suffice for GE_bin; the converse is not proved. L528 implies the
literal GE_bin statement, not automatically the class-free statement.
Nor do open coverage links prove that GE_bin is strictly weaker than L528.
Strict weakness remains unproved and not independently confirmed.

Every real lambda and sign word gives
real solutions Y_k=lambda r^k-R_k, but the error bound is <=1, not <1;
constant signs attain equality. Such solutions need not be integers.
This defeats real convergence alone, not every possible argument combining
real shadows with integer heights. No published width theorem is imported
as a premise here.


## Recognized problem scope

For the literal positive coset, Collatz convergence implies L528, which
implies [[theory/g2_divergence/L4792_ordinary_binary_macro_exclusion/_index|GE_bin]].
If S denotes the assertion that every hypothetical ordinary infinite
binary path has the 8^m bounded pairs of L4791 at unbounded balanced
orders, S implies GE_bin by that consumer. GE_bin implies S vacuously.
This logical equivalence does not construct a bound on a wider word class.
No converse to L528 or Collatz is established.

The published ambient problem is identified in
[[../library/lagarias_1985_generalizations/_index|Lagarias's survey]],
American Mathematical Monthly 92(1) (1985), 3-23, pp. 4-5, DOI
10.2307/2322189. The implication here is derived from the literal macro
dictionary, not attributed to the survey.

Beyond that ambient implication, none is known here. In particular no
implication in either direction with the classical Z-number problem is
proved. That problem uses multiplier 3/2 and fractional-part interval
[0,1/2), as in definition (1), p. 313, of
[[../library/mahler_1968_powers_three_halves/_index|Mahler's 1968 paper]],
Journal of the Australian Mathematical Society 8, 313-321, DOI
10.1017/S1446788700005371. The different multiplier, confinement interval,
positivity and coset conditions prevent identification by resemblance.
