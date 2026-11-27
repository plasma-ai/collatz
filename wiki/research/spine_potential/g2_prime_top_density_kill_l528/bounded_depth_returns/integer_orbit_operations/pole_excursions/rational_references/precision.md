---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/rational_references/precision
title: "Original forks and rational-reference precision"
desc: "Paid nonzero-reference bridges, exact original-quota ties, and the sharp ternary denominator exponent 27 at source 27."
tags: []
sources: []
created: 2026-10-28T03:20:00Z
updated: 2026-10-28T03:20:00Z
---

# Original forks and rational-reference precision

***

## The carry recurrence needs an original fork

Use T(x)=x/2 for even x and (3x+1)/2 for odd x. Write
F_W(x)=(3^A x+C_W)/2^t for a word of length t and weight A.
The integer carry saving Delta of [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/rational_references/carry_and_roots|the fixed-source carry potential]] is
nondecreasing and at most n-1 on a fixed positive original n.

There is a precise limit on trying to grow it by local tail replacements.
If a neutral operation changes the value after an unchanged original prefix
R of length k and weight a from x to x-q, pulling it back through R gives

    m=n-2^k*q/3^a.

Integrality requires 3^a to divide q. A nonzero saving therefore subtracts
at least 2^k. If 2^k>=n, it cannot leave a positive smaller original.
More generally, two ordinary integers following the same first k parities
are congruent modulo 2^k. Every smaller companion must fork from the
original within its first ceil(log2 n) bits. This does not restrict the
length of the subsequent excursion, and it does not restrict companions
whose original prefix is rewritten. It rules out amortizing arbitrary late
neutral local moves while leaving that prefix unchanged.

This fork restriction also holds for the odd-coefficient cousins. It is an
integrality constraint, not a special 3x+1 descent theorem.

## Exact decoding and a genuine equal-price option

A carry at a specified length and weight has at most one word. Decode it
from its first bit: b=C mod 2; if b=1 subtract 3^(A-1) and decrement A;
then divide C by two. Repeat t times. Acceptance means C=A=0 at the end,
with no negative intermediate carry or exhausted weight. This follows by
removing the first term of

    C_W=sum_(j=0)^(A-1) 2^(t_j)*3^(A-1-j).

It is a linear exact decoder, not an exponential word search. Prefix
multiplier floors can be checked on the recovered word.

The following two pairs both have length 34, weight 22, all prefix
multipliers at least one, and C_V-C_W=4*3^22:

    W1=1111111111011100011111001100001100
    V1=1101101101011011011010110110101101
    C_W1=39966604313, C_V1=165490842749

    W2=1111111111011011101101011000100100
    V2=1101101101011101010110110110110101
    C_W2=35940981785, C_V2=161465220221.

Thus every positive n following Wi has the literal smaller companion n-4
following Vi to the same endpoint, at equal complete price. The smallest
binary residues are 7435082751 and 15257926655 modulo 2^34.

An exhaustive original-quota decision finds no strict inverse competitor
using at most 22 odd divisions at either endpoint, for any original in its
binary cylinder. Here is the finite exhaustive reduction. A strict
competitor with a<=22 must have fewer than 12 even steps, hence length<34.
At inverse depth l, keep numerator z over 2^(34-l). The next even inverse
keeps z; the odd inverse replaces z by (z-2^(33-l))/3, when integral.
These are precisely the original's paid odd guards. Prune a node only when
granting every remaining odd division with no further even cost cannot
beat 3^22/2^34. The two binary recursions visit 1141 and 1032 nodes.
An independent ordinary block recursion at one original in each cylinder
visits 393 and 361 nodes and gives the same absence. These are finite
author certificates, not an unrestricted inverse classification.

Consequently the strict shortening of a different equal-price pair
does not show that every tie has a strict repair inside its original odd
quota. Ties remain useful after minimizing the original among equal
completions. They do not by themselves force occurrence.

## A paid negative-cycle bridge with a nonzero reference

The following general accounting permits rational references. Let n follow
W, of length t and weight A, and c!=n. Suppose

    F_W(c)=F_B(p),

where c is a fixed rational reference, p is a native negative cycle phase,
B has length L and weight a, and its formal endpoint is dyadic. Put
M=v3(n-c), allowing M<0. Let the native cycle through p have length ell,
weight h, and multiplier Q=3^h/2^ell>1. If

    a+r*h <= A+M,

then reverse B and r cycles at the actual positive endpoint T^t(n). All
odd guards are paid: before each division the difference from the formal
reference still has positive ternary valuation. Every inverse is an
ordinary positive integer. The resulting source and complete ratio are

    alpha=(3^A/2^t)/(3^a/2^L)*Q^(-r),
    m=p+alpha*(n-c).

If additionally 0<m<n and alpha<1, this is a literal strict original
contraction, transferring the entire future, divergence and H2. For c>=0
and p<0, alpha<1 already gives m<n; positivity follows from the actual
integral inverse history. Negative M consumes the original odd credit.
It cannot be replaced by freely chosen extra ternary digits.

For W2 above, take

    B2=011001100001010010010110110110101,
    (L,a)=(33,16), p=-1, c=1.

Exact coefficient calculation gives F_W2(1)=F_B2(-1). Reversing fifteen
native -1 odd steps after B2 requires M>=9 and gives

    m=2^14*(n-1)/3^9-1,
    T^48(m)=T^34(n), alpha=2^14/3^9<1.                 (1)

Thus (1) applies to every original following W2 with n=1 modulo 3^9.
The guard spends all 31 alternative odd divisions against 22+9 supplied
divisions. It does not change the original to meet a new residue.

For W1, the exact bridge

    B1=100101101011011011010110110101101,
    (L,a)=(33,20), F_W1(1)=F_B1(-10)

uses the native cycle 011 at -10. Thirteen repeats require M>=24 and give
m=2^38*(n-1)/3^24-10, length 72, weight 46, ratio 2^38/3^24<1.
More repeats may be used only while the same original's exact M pays them.
Six fixed CRT originals, three per bridge, give eleven literal paid
companions; their common finite futures were followed completely to 1.
Those examples are convergent and do not supply an infinite source.

The unchanged 3x-1 identities fail: their endpoint residual is
2*P_W*(p/alpha-1), nonzero for both bridges. In (1), the numerator of the
5x+1 residual at denominator 3^9*2^48 is 3 modulo five. General guard
transport has cousins; these specific identities do not transport unchanged.

## Exact moving-endpoint reduction for a fixed reference

For a nonnegative integer reference c<n fix k=v2(n-c), M=v3(n-c). After t>k original
steps the reduced binary denominator of F_W(c) is exactly 2^(t-k).
An initial integral portion of a head from a native phase must follow
its native cycle. Trim that portion and relabel the resulting phase p.
After the reference leaves the integers, every forward branch doubles
its reduced binary denominator. The remaining head therefore has length
t-k, and its reverse first reaches an integer at that clock. If its weight
is a, set j=a-A. Its actual clearing ancestor and ratio are the fixed values

    b=p+(n-c)/(2^k*3^j), alpha0=2^(-k)*3^(-j).

The guard permits j<=M. Even optimistically spending every remaining odd
guard at gain 3/2 gives alpha >=2^(M-j-k)/3^M. Requiring alpha<1 gives
a finite lower bound on j. Follow only this finite list of ordinary b,
with their exact relative clocks and odd-count differences. Any successful
head must satisfy T^(t-k)(b)=T^t(n) and O_b(t-k)-O_n(t)=j.
Native inverse cycle prefixes, limited by M-j, give the smaller candidates.
This replaces growing endpoint-word censuses for these fixed references.

This reduction alone does not supply a contact. The following all-time result
excludes every integer reference for one ordinary source, even when the
reference bank is unrestricted.

## The source 27 needs ternary denominator exponent 27

Fix the fifteen native phases

    P={-1,-5,-7,-10,-17,-25,-37,-55,-82,-41,-61,-91,-136,-68,-34}.

Suppose any actual histories W,V merge n=27 and an ordinary 1<=m<27,
with alpha=P_W/P_V<1. If p is in P and F_W(c)=F_V(p), then the reduced
denominator of c contains at least 3^27. This allows arbitrary positive
endpoint times, arbitrary integer references of either sign, arbitrary
dyadic factors in the reference denominator, and arbitrary cycle laps.

Proof: for a convergent ordinary source u let t_u,a_u be its first time
and odd count to 1, and H_u=2a_u-t_u. The 1,2 cycle adds zero to H.
The actual source 27 has (t_27,a_27,H_27)=(70,41,12). The following
small table retains all other necessary finite data; s_m=max_(p in P)
v3(m-p). Direct iteration to 1 supplies t_m,a_m.

| m | t_m | a_m | H_m | s_m |
|---|---|---|---|---|
| 1 | 0 | 0 | 0 | 2 |
| 2 | 1 | 0 | -1 | 3 |
| 3 | 5 | 2 | -1 | 0 |
| 4 | 2 | 0 | -2 | 2 |
| 5 | 4 | 1 | -2 | 1 |
| 6 | 6 | 2 | -2 | 0 |
| 7 | 11 | 5 | -1 | 1 |
| 8 | 3 | 0 | -3 | 2 |
| 9 | 13 | 6 | -1 | 0 |
| 10 | 5 | 1 | -3 | 3 |
| 11 | 10 | 4 | -2 | 2 |
| 12 | 7 | 2 | -3 | 0 |
| 13 | 7 | 2 | -3 | 4 |
| 14 | 12 | 5 | -2 | 1 |
| 15 | 12 | 5 | -2 | 0 |
| 16 | 4 | 0 | -4 | 1 |
| 17 | 9 | 3 | -3 | 3 |
| 18 | 14 | 6 | -2 | 0 |
| 19 | 14 | 6 | -2 | 2 |
| 20 | 6 | 1 | -4 | 4 |
| 21 | 6 | 1 | -4 | 0 |
| 22 | 11 | 4 | -3 | 3 |
| 23 | 11 | 4 | -3 | 1 |
| 24 | 8 | 2 | -4 | 0 |
| 25 | 16 | 7 | -2 | 1 |
| 26 | 8 | 2 | -4 | 4 |

For a merge at lengths t,L, write J=O(W)-O(V), D=L-t. Appending the
common remaining future to 1 proves 2J+D=12-H_m, including arbitrary
additional 1,2 laps. Hence

    alpha=2^(12-H_m)*(3/4)^J.

The reference equation gives m-p=alpha*(27-c). If d is the exponent of
three in the reduced denominator of c, then J<=v3(m-p)+d. The table gives

    min_(1<=m<27) 2^(-H_m)*(3/4)^s_m=9/16.

Consequently every such bridge obeys

    alpha >=2304*(3/4)^d.

At d=26 this lower bound is 22876792454961/17592186044416>1.
Thus a strict bridge requires d>=27. This is not a finite word-length
search. In particular no integer or dyadic reference suffices at any cut.

The bound is sharp. Use the actual 70-step history

    W=1101111101011011101111010011101101111110011110001010100010011100001000

of 27 to 1, and V=(10)^12, the 24-step actual history of m=1 to 1.
Take p=-17 and

    alpha=3^29/2^46=68630377364883/70368744177664<1,
    c=27-18*2^46/3^29=65153643739321/3^27.

Then F_W(c)=F_V(-17), and 41 original odd divisions minus the reference
denominator cost 27 leave 14, paying all twelve alternative divisions.
Here v2(27-c)=47: the rational reference buys large binary contact at a
real ternary cost. It is not an ordinary positive integer substituted for n.
The actual ordinary companion is 1 and forks from 27 at its second bit.

Among n>1, this is the first positive source requiring a nonintegral reference for
this phase set and strict smaller-source task. For 2<=n<27 the table has
H_n in {-1,-2,-3,-4}. Use m=1 and V=(10)^r with respectively
r=a_n,a_n+1,a_n+1,a_n+2. The corresponding (alpha,p,c) are
(1/2,-10,n-22), (1/3,-1,n-6), (1/6,-10,n-66), and
(1/9,-1,n-18), all integral references and strict ratios.

Also Delta(W_t)=0 for every actual prefix of 27: an equal-price smaller
merge would have J=D=0, hence H_m=12, contrary to the table. This source
has H2 and a large transient price, but converges and eventually loses
the multiplier floor. It refutes a blanket carry-growth claim on ordinary
H2 sources, not the divergent-H2 claim.

The terminal invariant uses the actual positive 1,2 cycle of 3x+1. The
3x-1 fixed point and the 5x+1 positive cycle do not preserve 2a-t in the
same way. The unchanged final contraction has residuals
-947374066409089299057/590295810358705651712 for 3x-1 and
-622752717476661786013675503149/590295810358705651712 for 5x+1.
The denominator bound is for the displayed fifteen phases, not all
possible negative cycles or all companion constructions.

## Remaining link

Integer reference optimization is not enough, even with unrestricted
moving endpoints. Rational references provide a tested repair, but each
denominator exponent d spends d original odd guards. The missing supplier
must force a rational contact with enough binary precision and native-cycle
credit to pay the complete original price on one divergent H2 source.

The sharp reference for 27 was obtained from its known finite merge; that
does not supply a reference before an unknown merge. The independently
decoded nonzero-reference bridges and the 34-to-27 shortening are
positive first tests of the arithmetic operation. The linear carry decoder
can test changing heads without a blind word census. No occurrence bound,
amortized rational-height bound, or whole-target proof is supplied. The
fixed-source carry-growth route remains open only at this global selection
step; its late unchanged-prefix and integer-reference shortcuts are closed
at the exact scopes above. Exhaustion of the arithmetic frame is not proved.


**Verification record.** Author-recorded arguments. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/rational_references/evidence/_index|The owned evidence regenerates the full small-source table, exact optimum, bridge histories and quota certificates]]. No independent tier is claimed.
