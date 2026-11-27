---
name: theory/models_computation/source_elimination/L5266_two_primitive_rank_paying_families/_proof
desc: "Two explicit progressions have primitive incoming mergers before any forward rank decrease, including a family outside the earlier packet form."
tags: []
sources: []
created: 2026-10-27T00:40:00Z
updated: 2026-10-27T00:59:37Z
---

# theory/models_computation/source_elimination/L5266_two_primitive_rank_paying_families/_proof

***

Use T(n)=n/2 for even n and (3n+1)/2 for odd n. For an odd n write
n+1=2^i 3^b v with gcd(v,6)=1, and put pi(n)=(i+b,v),
rho(j,v)=2^j v and Q(j,v)=pi(3^j v-1). Extend pi through odd part.

## Family A

Set n_0=1317690363, p_0=950880807, d_n=3*2^35 and
d_p=3^19*2^6. The displayed words have lengths 34,5 and odd counts
22,4. Exact affine composition yields

    p=(3^18 n+1273338477)/2^29,
    T^34(n)=T^5(p)=2406917045+2*3^23 j.

The two increments are even multiples of 2^34 and 2^5 respectively,
so every prescribed parity, including the meeting parity, is retained.
Both heads are positive odd multiples of three. Hence their ranks are
n+1 and p+1. The two integer inequalities

    9(p_0+1)<8(n_0+1), 9d_p<8d_n

prove the uniform strict contraction. This family retains a negative
dyadic shadow: with B=10 and C=1286807+3*2^25 j,

    n=2^10 C-5,
    p=2^(-19)3^18 C-648207/2^19.

Neither a nonnegative clock charge nor only ternary denominators covers
this representation.

The incoming word also has a local constructor. For a positive odd
meeting z=2 mod 9, put s=v3(4z+1)>=2. The first two inverse macros
give I_2(I_1(z))=(8z-7)/9. Its value plus one is 2(4z+1)/9,
of valuation s-2. Appending exactly s-2 inverse O letters therefore
gives the canonical head

    p+1=2^(s-1)(4z+1)/3^s.

It pays a threshold R exactly when 2^(s-1)(4z+1)<3^s R. At the
base meeting z=2406917045, s=4 gives p=950880807. This constructor
has a precise literal guard; no assertion forces an arbitrary unpaid
original to reach that guard with the required rank inequality.

## Family B

Set n_0=48127, p_0=48125 and d_n=d_p=3*2^23. The two words both
have length 21 and 14 odd letters. Their carries are 6037369 and
15603307, whose difference is 2*3^14. Therefore the inverse heads
differ by two and the meeting is 109766+57395628j. The increment
preserves all prescribed parities, including the even meeting.

Here n=1 mod 3, so rho(pi(n))=n+1; p+1=n-1 is divisible by three.
Consequently

    rho(pi(p)) <= 2(n-1)/3 < 2(n+1)/3.

The valuation of p+1 is allowed to increase: it is 1 at j=0 and 3 at
j=1. Keeping only a fixed exact valuation would miss this family.
Since n+5=48132+3*2^23j has exact 2-adic valuation 2, no member has
the earlier packet form with B=3l+1, l>=1 and odd C.

## Uniform absence of forward payment

For either word, generate its finite base path x_i and the increment
d_i=d_n*3^(q_i)/2^i, where q_i counts odd letters before clock i.
The evidence checks every one of the 35 and 22 rows. With
h_i=v2(x_i) and nu_i=v3(x_i/2^h_i+1), each row satisfies

    2^(h_i+1) divides d_i,
    3^(nu_i+1) divides d_i/2^h_i,
    rho(pi(x_i)) >= n_0+1,
    (d_i/2^h_i)(2/3)^nu_i >= d_n.

The divisibilities make both valuations exact for every j>=0. The
rank at clock i is affine in j with the displayed base and slope.
Their two inequalities prove no forward rank payment throughout either
prefix for every parameter. This finite symbolic reduction, not sampling,
establishes the universal assertion. The witness inputs are the displayed
words and four base/increment pairs; every row is recomputed from them.

## Primitive intersections and quotient clocks

Every original and incoming state is affine in j. For each pair of
prefix positions, excluding the final meeting pair, solve its equality
over the rationals. The exact finite evidence checks that no solution is
a nonnegative integer, or that equal slopes have unequal intercepts.
This excludes every earlier intersection uniformly in j.

An O step arriving at an even value completes one odd burst and applies
Q; O steps arriving at an odd value and E steps retain pi. Counting
these completed bursts from the prescribed parity words, including the
meeting's parity, gives (11,1) in family A and (4,5) in family B.
Thus the quotient mergers have the stated clocks. The identity of L5250
gives a signed cochain of norm at most the sum of these clocks, 12 or 9.
Both uniform contractions satisfy its 8/9 consumer. No further
uniformity over all sources is inferred.

## Controls and integrality

Both original progressions are 3 mod 4 and their words begin OO. For
the native 3x-1 and 5x+1 maps the first odd step is even, so the second
O is illegal. Thus the word identities do not transfer to those maps.
All states above are literal positive integers attached to one fixed j.
Varying j establishes a guarded family, not inevitability of that guard
for an arbitrary integer orbit.
