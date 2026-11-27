---
name: research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/block_merging_and_shadow_returns
title: "Fixed-total mergers and zero-shadow returns"
desc: "A fixed-denominator merger identity, its primitive counterexample, and an exact paired-return construction with a missing small-cell shadow."
tags: []
sources: []
created: 2026-10-27T18:20:42Z
updated: 2026-10-27T18:20:42Z
---

# Fixed-total mergers and zero-shadow returns

***

These are attempts at the uniform block-count and crossing gaps in the
[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/closure_route|closed ordinary recurrence]].
The global shifted-gcd bound remains open. The identities and exposed
counterexamples below have author standing, without independent review.

## Merging while preserving the closing denominator

Write a block as 1^(a-1),(1+b). Merge adjacent blocks (a,b),(c,f) into
(a+c,b+f), keeping all other blocks. This preserves K, E and D=2^E-3^K.
Fix delta dividing every drop, and M=2^delta-1. The shifted numerator T
here uses this same delta before and after merging, even if the exact
exponent gcd increases.

Rotate to start at the first merged block. With t_b=(2^b-1)/M, direct
expansion of the two affected terms gives

    T_old-T_merged = 2^(a-1) 3^(K-a-c) (3^c-2^c) t_b.

Indeed t_(b+f)=t_b+2^b t_f. This identity does not compare unrelated
denominators. Nevertheless neither T_merged<T_old nor D being fixed
implies that gcd(D,T_merged) is larger.

The primitive word 1^5,3,1,3,1,3 has blocks (6,2),(2,2),(2,2),
D=6487 and exact H=2. For its three possible adjacent mergers, in the
corresponding rotated coordinates, the pairs (T_old,T_merged) are

    (15392,13952), (44642,37352), (25922,13952).

Every old gcd with D is 13; every new gcd is one. All merged words
still have exact H=2. Thus every merger lowers G/(2q) from 3/499 to
3/6487. The original cycle's primitive shifted values are

    (1184,1776,2664,3996,5994,8991,3434,5151,1994,2991),

and its physical values are (6U_i-499)/499, all greater than one.
The row calculations also appear in
[[theory/g0_cycles/shifted_gcd/L2750_crossing_free_rotation/_index|the crossing-free control]].
So primitivity, a minimum above one, and even absence of crossings do
not repair universal monotonicity under adjacent merging.

A restricted implication remains open: if the original word has d<M,
must some sequence of mergers retain a failure? This control has d=499>M
and does not refute that implication. The displayed difference identity
alone supplies no such divisor bound. Restricting a failed monotonicity
statement to unknown counterexamples is not a proof of the restriction.

## Constructing switched returns from an auxiliary negative path

Put B=2^delta and r=d/(B-1). The ordinary row is

    F_k(U) = (3U+d(B^k-1)/(B-1))/(2B^k).

Only the k selected by the exact physical numerator valuation is allowed.
Suppose the auxiliary negative integer -a follows a finite allowed word A
to zero. Write L for its length and h=sum k for its total drop count.
Because each branch is affine, for sufficiently divisible ordinary u the
paired paths from u and B^l u-a follow, respectively, L letters one and A.
Their values then have ratio B^(l-h). The divisibility threshold must
preserve every valuation of A; the negative orbit alone is insufficient.

Consider a tail consisting of further letters one and one final drop k
on the second path, while the first path continues with letters one.
A swapped return to the original relation has to satisfy

    h=2l-k,
    a = d 2^(delta(l-k)-1) (B^k-1)/(B-1),
    l>k.

These are coefficient and constant equalities, not a claim that the
required negative word exists. When the branch congruences also hold,
the full simultaneous length N gives the smaller returned coordinate

    R_N(u) = 3^N u / 2^(N+delta l) + a/B^l.

The negative prefix and the final tail must both use their exact ordinary
valuation domains. Repeated returns additionally require full cyclic
closure and integrality; a positive rational fixed point does not suffice.

At (delta,d,l,k)=(2,1,4,1), a=32. The allowed shadow is

    -32,-48,-72,-108,-162,-243,-91,-34,-51,-19,-7,0,

with exponents (1,1,1,1,1,3,3,1,3,3,7), L=11 and h=7=2l-k.
This recovers
[[theory/g0_cycles/shifted_gcd/L2759_unbounded_same_state_returns/_index|the existing expanding switched-return mechanism]]
and its separate congruence restrictions.

For the least consumer cell (delta,d)=(3,5), the natural corresponding
state l=5,k=1 has a=10240. Its shadow takes eleven letters one to
-885735 and an exponent-four row to -166075. There

    v2(21*(-166075)-5)=v2(-3487580)=2,

which is forbidden because delta does not divide two. Thus this specific
negative shadow does not give the required return. This failure does not
exclude the crossing state itself: ordinary paired starts with smaller
valuation can diverge from the shadow before its forbidden row.

## Why appending more drops to just one tail fails

For a prescribed positive tail, normalize its affine constant by r and
call it z. Starting with z=0, its update is

    z_next = (3z+B^k-1)/(2B^k).

The first nonzero k gives 1/3<z<1/2 since B>=4. Every subsequent row
puts z above 1/2: k=0 multiplies it by 3/2, and k>0 gives
z_next=1/2+(3z-1)/(2B^k)>1/2. Thereafter it stays above 1/2.
But a crossing offset requires a/B^l<r/2. Therefore a longer tail
on just that path cannot repair the single-final-drop construction.

Allowing tails P and Q on both paths changes the necessary equations to

    h_A+h_Q-h_P=2l,
    a=B^l beta_Q-beta_P,

where the tails have equal length and beta is their affine constant.
If P ends at its first drop while Q has already continued past its first
drop, beta_P<r/2<beta_Q, forcing a>r(B^l-1)/2. This is outside the
crossing interval too. A possible repair must let both paths continue
past their first drop, retain the exact integer offset and negative
shadow, and check all simultaneous branch congruences. Such a uniform
construction or exclusion is not supplied here. Even a complete return
family would leave the other crossing families and the crossing-free
height obligation open.

## Long tails: the missing divisibility condition

The following calculation allows arbitrarily many trailing letters one in
one specific two-tail template. Set delta=3, B=8, M=7, and use drop letters
k, meaning exponent 1+3k. Suppose the shadow has h_A=l+j with 1<=j<l.
Let P be 3j zero letters, one drop h, and s>=1 zero letters. Let Q have
the same length, one drop k at position zero and a second drop f at
position v>=1, all other letters zero. The slope equation forces
k+f=h+l-j. Positions are numbered from zero.

Write beta_P=d*b_P and beta_Q=d*b_Q. These b are dyadic rationals, so
an ordinary offset a=d(B^l*b_Q-b_P), with odd d, forces A=a/d to be an
integer. Put g=3j and t_k=(B^k-1)/M. Exact affine composition gives

    A = [3^s C + 3^(g+s-v) 2^(v+3k) t_f] / 2^(s+1+3h),
    C = 3^g t_k-t_h.

If v<=g, then at P's sole drop, Q is already past its second drop.
Its normalized constant exceeds 1/2 while P's is below 1/2. Both paths
then have only zero letters. Thus the final A exceeds (B^l-1)/(2M),
and is not a crossing offset.

For v>g, put w=v-g, X=B^h, Y=B^(j+k), and
Z=3^g(B^k-1)+1. At Q's second drop, the offset A_v satisfies

    2M A_v = B^l-Y/X+(3/2)^w*(Z-X)/X.

Here Z>Y. If Z>=X, subtracting B^l-1 leaves

    [( (3/2)^w-1 )(Z-X)+(Z-Y)]/X > 0.

The remaining s-w common zero letters multiply A_v by (3/2)^(s-w).
Consequently a crossing requires Z<X, equivalently C<0. This sign
condition is essential: without it the following valuation inference
would not be valid.

Since 0<Z<X=2^(3h), V=v2(C)=v2(Z)<3h. In the numerator for A the two
summands have valuations V and v+3k. Integrality of A forces them to be
equal, since otherwise their minimum is below s+1+3h. Hence every
integral crossing of this template requires

    v2(3^(3j)*(8^k-1)+1) = v+3k > 3(j+k).

The left side being greater than 3k also forces
v2(3^(3j)-1)=3k. Thus j is even and 2+v2(j)=3k; there is at most one
possible k for each j. The exact first test for 1<=j<=1024 rejects all
of them: 731 fail the first condition, and the remaining 293 fail the
displayed strict inequality. This excludes the stated template for those
j with no bound on l, h, f or s. The unbounded-j inequality remains
unproved. A bound for unrestricted exponents cannot be substituted:
v2(3^2*(2^3-1)+1)=6>2+3, outside the common-delta domain.

Allowing two drops on each path is a distinct repair. Its declared finite
first test has l=2,...,8, j=1,...,min(2,l-1), both P drops in {1,2},
their separation one through five, and zero through three trailing zero
letters. Q has two positive drops, starts with a drop, and has the matching
length and total drop. The 52920 templates have 17 integral offsets and
no crossing offset. This supplies no exclusion for arbitrary such tails.
The shared [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/evidence/_index|evidence entry point]]
recomputes both tests and the exact affine identities.

## Why zero shadows cannot repair the remaining fifth-level states

An ordinary negative path from -a to zero obeys 3^L*a=d*S for an integer
S, by clearing its accumulated powers of two. Since gcd(d,3)=1, d divides
a. Of the nineteen remaining fifth-level (3,5) offsets identified in
[[theory/g0_cycles/shifted_gcd/L2758_pair_terminal_families/_index|the terminal-family calculation]],
only five are divisible by five. Dividing the shadow by five reduces it
to the d=1 recurrence. Each reaches the following forbidden row. The
word lists drop letters k, not exponents; 0^r means r zero letters.

| Offset a | Start -a/5 | Allowed drop word | Last value | Forbidden valuation v2(21U-1) |
| --- | --- | --- | --- | --- |
| 9840 | -1968 | 0^4,1,0^2,1,0^2 | -1773 | 1 |
| 10240 | -2048 | 0^11,1 | -33215 | 2 |
| 10455 | -2091 | 1,0^3,1,0^3 | -837 | 1 |
| 10880 | -2176 | 0^7,1,1,1 | -245 | 1 |
| 11200 | -2240 | 0^6,1,0^4,1 | -4541 | 1 |

Thus no negative shadow from any of those nineteen offsets reaches zero.
No choice of tails repairs a construction requiring such a shadow there.
This does not exclude the positive paired states: sufficiently small
initial valuations let their actual paths depart from the auxiliary
negative shadow before its forbidden row. A construction for those states
must retain those ordinary residue branches, or use a different prefix.
The bounded paired trees do not already cover them, and the global closing
argument remains open.
