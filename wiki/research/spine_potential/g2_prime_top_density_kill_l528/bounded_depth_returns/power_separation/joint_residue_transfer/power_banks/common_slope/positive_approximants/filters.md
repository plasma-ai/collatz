---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/filters
title: "Polynomial filters with every source multiplier paid"
desc: "The exact transport retains one power or nonpower source; recurrence and dyadic filters expose coefficient costs, and an S-unit repair still leaves growing arity."
tags: []
sources: []
created: 2026-10-28T07:20:00Z
updated: 2026-10-28T07:20:00Z
---

# Polynomial filters with every source multiplier paid

***

This author argument tests a supplier for the
[[theory/g2_divergence/L4780_uniform_macro_price/_index|open uniform macro price]].
The identities are exact. The prices below diagnose particular
constructions; they are not uniform exceptional-space estimates or
refutations of W6/D12.

## General source transport

Let u,v share (t,o), set a=3^o, b=2^t, Q=a-b and
Delta=E_u-E_v>0. For V=Qz+E_v and epsilon=1 for u, 0 for v,
b V_next=a V+Q Delta epsilon. Suppose the original source is
z_0=(A_0 U+B_0)/D, and an actual preceding prefix has data
(T_p,O_p,E_p). Put

    D_p=D 2^T_p,
    S=Q 3^O_p A_0,
    J=Q(3^O_p B_0+D E_p)+D_p E_v,
    K=D_p Q Delta.

For m actual macros, P(X)=sum_(j<m) epsilon_j X^j and
P_hom=sum_(j<m) epsilon_j b^j a^(m-1-j). Iteration gives

    b^m D_p V_end=S U a^m+J a^m+K P_hom.            (1)

For integer coefficients A_i, 0<=i<=d, define

    C_A=sum_i A_i b^i a^(d-i),
    d_j=sum_i A_i epsilon_(j-i),

with epsilon zero outside its finite range. Multiplication is exactly

    C_A b^m D_p V_end=S C_A U a^m+J C_A a^m
        +K sum_(j<m+d) d_j b^j a^(m+d-1-j).         (2)

A filter with C_A=0 erases the source. With C_A nonzero, the right
side gains v_2(C_A) in valuation and the source coordinate gains
the same amount. Terms j>=m have a factor b^m; moving them to the
endpoint preserves only the precision their coefficients justify.
It supplies no independent congruence.

For Z_N, keep U=3^N and (A_0,B_0,D)=(7,-7,22). For a periodic-past
endpoint, keep U=3^(o_p n) and (A_0,B_0,D)=(C_0,-E_p,Q_p), with
the original period, n and C_0 unchanged. An ordinary nonpower
retains U itself and its entire source core. This derives the same
instrument separately for slopes 7/5, 10/7 and 11/8.

For empty prefix and (u,v)=(23,32), (S,J,K)=(805,2187,91080).
The coefficientwise common divisor is

    gcd(C_A,91080 gcd_j(d_j)).

Both source and initial coordinates contain C_A. The outside-S
core must be paid in both unless a justified common divisor
removes it. An archimedean estimate must additionally control

    (sum_i |A_i| (b/a)^i)/|A(b/a)|.

No such cost disappears merely because the convolution is sparse.

## Finite recurrence and dyadic-product tests

Exact rational elimination checks least recurrence starting indices
for all 1022 binary words of lengths one through nine. The starting
index is also the homogenizing degree; its last coefficient may be
zero. For code 0101101001101011, one index-eight recurrence is

    A=(17,-5,-1,3,-10,-1,-14,12,-5),
    C_A=164410162956941469361.

It leaves seven interior coordinates. With finite places
S={2,3,5,11,23,331}, the product of coefficient cores, including
source and initial coordinates after their common refund, costs
approximately 144.90698 bits against time 112. A trial fee of
12 per interior coordinate raises this to approximately 228.90698.
This particular compression is not cheap.

For 01101001 the corresponding core cost is approximately
51.28681 bits and its trial total 87.28681, against time 56.
The alternating length-32 code does compress to one interior
coordinate under 1-X^2, with trial total approximately 31.87791.
Success on periodic codes is not a language cover.

Consider the dyadic product

    A_r(X)=product_(j<r)(1-X^(2^j)),
    C_r=product_(j<r)(a^(2^j)-b^(2^j)), m=2^r.

The first nonzero coefficient of A_r P for a nonzero binary P is
one. For 23/32 the pulse is an S-unit, so there is no outside-S
coefficientwise refund of C_r in this representation. For 223/232
and 233/323, the correct refund includes Q and is

    gcd(7Q C_r,(22E_v-7Q)C_r,22Q Delta).

The source core after this refund is at least the core of C_r in
each displayed test. At m=64 the 23/32 multiplier core alone has
approximately 456.51786 bits, exceeding time 448. At m=16 the
223 and 233 costs are approximately 160.43467 and 180.20617 bits,
exceeding times 160 and 176. Exact integer comparisons check
these inequalities; rounded displays do not decide them.

For 23/32 the asymptotic cost is explicit. At powers-of-two lags,
the only S divisors of a^ell-b^ell are 5 and 23, each once.
LTE gives those multiplicities from a-b=115. Modulo 11 and 331,
the ratio a/b is neither 1 nor -1; their group orders 10 and 330
have two-primary part two. Thus their orders do not divide a
power of two. The primes 2 and 3 do not divide either difference.
Consequently, with kappa_S denoting the outside-S core,

    log_2 kappa_S(C_r)=5 log_2(3)(m-1)-r log_2(115)
        +sum_(j<r) log_2(1-(128/243)^(2^j)).

The sum is bounded, while 5 log_2(3)>7. This explains the growing
source charge in this representation. Different regroupings or
quotients are not ruled out by it.

## The S-unit repair and its limit

The alternative A(X)=(1-X)^r has C_A=115^r, an S-unit. Its
convolution coefficients and arity still count. On the length-32
Thue-Morse code, orders one and three leave 21 coordinates;
orders two, four, six and eight leave 31. For r=1,...,8 the
smallest tested trial total is approximately 254.80735 bits,
above time 224. Higher differences can also destroy the strict
opposite valuation orders needed by a fixed-run bank argument.

No one fixed filter with A_0 nonzero uniformly reduces arity:
after earlier bits are chosen, the next convolution value is
either s or s+A_0. At most one is zero. Choosing the other bit
keeps every interior coordinate nonzero. Every finite chosen
word has an ordinary-power realizer by binary lifting, with a
potentially different source for each length. This does not
refute adaptive filters with paid coefficients.

The [positive-certificate construction](_index.md) is a live
alternative: use a positive rational approximation to make a
nonzero ordinary integer, rather than expecting multiplication
alone to create another precision. The
[[theory/g2_divergence/L4778_common_slope_power_bank/_index|held common-slope bank and period quotient]]
remain valid; a uniform cost after all quotients is still missing.

## Literal tests

The [evidence](evidence/_index.md) replays N=122420 on macro code
00 for 23/32 and N=5334230 on code 11 for 223/232. Mixed
realizers retain their own original N at every cut. For periodic
pasts, the seven fixed (u,n,C) values and their accepted futures are:

| past u | n | C | accepted future | depth at first rejected endpoint |
| --- | ---: | ---: | --- | ---: |
| 23 | 58 | 68 | empty | 8 |
| 23 | 59 | 76 | empty | 1 |
| 223 | 151 | 268 | 33 | 0 |
| 223 | 149 | 352 | 23 | 0 |
| 223 | 213 | 940 | 3 | 0 |
| 233 | 33 | 2512 | empty | 1 |
| 233 | 37 | 2044 | empty | 0 |

Only the fourth row contains a full 23/32 macro here. An empty
future contributes no invented accepted macro. Both ordinary
nonpowers retain their complete source, and the literal quinary
prefix 332223 is transported from 14743768. Formula (2) holds
there too, without excluding the prefix. The signed positive
cycle has its native zero centre. These controls isolate the
claimed algebra from any unproved separation inequality.
