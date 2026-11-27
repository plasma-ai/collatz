---
name: theory/g1_tower/L10781_integer_mean_unit_toll_cycles/_proof
desc: |
  An integer mean valuation in a positive unit-toll cycle forces the constant bank-one cycle.
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g1_tower/L10781_integer_mean_unit_toll_cycles/_proof

***

**Proved.** Let Q>1 be an odd integer, s in {1,-1}, and let a positive
integer unit-toll cycle have N/t an integer c. Then every bank is 1,
every letter is c, and 2^c=Q+s.

Indeed, multiplication gives

    Q^t < 2^N <= (Q+1)^t                 (s=1),
    (Q-1)^t <= 2^N < Q^t                (s=-1).

Thus the integer 2^c lies in (Q,Q+1] or [Q-1,Q). It must equal the
included endpoint. Equality in the product bound forces every bank to
equal 1; then each edge forces K_i=c.

For Q=3^d, native 3^d+1 is a power of two only at d=1. If d is even,
3^d+1 is 2 mod 8, forcing the impossible value 2. If d is odd it is
4 mod 8, forcing 4 and d=1. For negative three, odd d gives 3^d-1=2
and d=1. Even d factors as (3^(d/2)-1)(3^(d/2)+1); two consecutive
even powers of two must be 2 and 4, giving d=2. For natural five,
5^d+1 is 2 mod 4, which would force the impossible value 2.

Consequently a cyclotomic test restricted to Phi_j(2^(N/t),Q) at native
d=2,...,6 is empty for every period and every floor, before divisibility
is considered. The controls are exactly the bank-1 repetitions at
native (d,K)=(1,2), negative (1,1) and (2,3), and none for five.
This is an all-parameter statement about the proposed test, not a
large-depth cycle exclusion when N/t is nonintegral.
