---
name: research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/newton_filters/interfaces
desc: "Exact coincidence transport, the four integer Cantor exceptions and rational price bounds clarify what the positive-filter formulation does and does not imply."
tags: []
sources: []
created: 2026-10-29T14:12:56Z
updated: 2026-10-29T14:12:56Z
---

# research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/newton_filters/interfaces

***

All statements below are author arguments. They qualify the scope of
the [[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/positive_filters|positive-filter route]] and its
[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/newton_filters/_index|mixed-order extension]].

## Two-sided coincidence transports to one earlier start

Let two positions u<v have equal a-symbol pasts and equal b-symbol
futures in one complete native path. The past offsets cancel, giving

    8^a(g_v-g_u)=9^a(g_(v-a)-g_(u-a)).

The future equality implies 8^b divides g_v-g_u. Hence the joint
divisibility is precisely

    9^a 8^b | g_v-g_u   iff   8^(a+b) | g_(v-a)-g_(u-a).

Also 8^a g_v=9^a g_(v-a)+P with P>=0, so

    (9^a 8^b)/g_v <= 8^(a+b)/g_(v-a).

Thus this exact-coincidence joint bill is no stronger than its shifted
one-sided bill. The same transport works for linear combinations whose
past offsets really cancel. This does not classify nonlinear conditions
or rule out all ternary arithmetic. The evidence checks every one of
1024 ten-digit cylinders and its 46080 ordered start pairs.

## Four ordinary integers in the binary 2-adic set

Let S be the set of 2-adic sums sum_(n>=0)e_n(8/9)^n with binary
digits. Full digits 0,...,7 give the unique extraction map

    x -> 9(x-(x mod8))/8.

An ordinary integer's first image x' is a multiple of nine. If x<0
or x>9 and its expansion is binary, the subsequent native source
g=-x'/9 is respectively positive or at most -2. Reflection
g -> -1-g complements the binary digits and converts the latter case
to a positive source. Within [0,9], the only guarded states and arrows
are 0->0, 1->0, 8->9 and 9->9. Conversely an infinite positive
native source gives the integer x=-9g in S. Therefore

    E_9   iff   S intersect Z = {0,1,8,9}.

The exclusion of all other integers remains open. The four exceptional
codes are 0..., 10..., 01... and 1.... In particular a claim that every
nonconstant code has infinitely many zeros and ones would be false:
10... has integer value one and 01... has value eight. The evidence
checks these arrows and all periodic words of periods one through eight;
that finite check supplies no general integer exclusion.

## Rational prices do not close the construction route

For a nonzero nonnegative integer polynomial c with constant binary
output at m+1 starts, the proof of
[[theory/models_computation/L11859_positive_native_filter_price/_index|L11859]]
gives Z>0, 8^(m+1)|Z and Z<=c(r)(g+1).
On a positive rational native path in (1/b)Z, b odd and g=a/b in
lowest terms, the same reasoning applies to bZ and yields

    8^(m+1)/c(r) <= a+b.

For the unrestricted integer 8-ary system, g_j+7<=r^j(g+7), giving
instead 8^(m+1)/c(r)<=g+7. Every positive integer has such an
unrestricted tape. These are necessary bounds for actual tapes. They
do not show that constructing unbounded prices on hypothetical binary
integer tapes is impossible. The latter supplier is an equivalent form
of E_9, not a refuted route.

Complementing a binary tape preserves every feasible positive-filter
kernel and hence C_m(e)=C_m(1-e). Its unique 2-adic native source
changes from g to -1-g. Consequently a proposed criterion that every
bounded-price tape has a positive rational source would itself imply
that no binary tape has bounded prices: apply it to both complements.
The two sources cannot both be positive. The converse would be
vacuous. A sign-symmetric rationality criterion would have to permit
both signs and remains unproved. No family-closing theorem follows
from the rational price identity.

A sparse-code test also rules out a specific degree heuristic. Put zeros
at (n+1)(n+2)/2-1, n>=0. At m=48 the height-one filter with taps

    91,92,113,171,172,173,174,175,188,189,
    190,204,205,206,207,219,220,221,222,223

has constant output for all 49 starts. Its exact price is
8^49/sum_(j in taps)r^j-1. The checker realizes all 272 digits on
one positive source and checks every output. Thus the position of a
late constant raw run does not supply a lower bound on all positive
filter degrees. Uncertified optimizer failures are not retained as
nonexistence claims.

## An absolute-monotonicity shortcut and its limit

If a hypothetical infinite native path had Delta^q K_0>=0 for every
q, integer Newton expansion would give K_(2q)>=binom(2q,q)>=2^q
whenever Delta^q K_0>0. But K_(2q)<=(g+1)r^(2q)/8 and r^2<2.
All sufficiently high Newton coefficients would vanish, making K_n
a polynomial in n, contrary to positive exponential native growth.
This conditional exclusion is valid.

Its finite positivity premise is false at source 231303, word 101010,
where Delta^5 K_0=-1. The sharp source-sized threshold in
[[theory/models_computation/L11867_sharp_native_difference_threshold/_index|L11867]]
repairs the finite assertion. No eventual all-orders positivity theorem
on an actual infinite integer path is proved.
