---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/original_ancestors/inverse_limits
title: "Inverse guards and their exact coverage limits"
desc: "Negative-cycle guards, a complete cycle-prefix exclusion at 507, finite cover tests and an all-length single-burst compact noncover."
tags: []
sources: []
created: 2026-10-27T23:10:00Z
updated: 2026-10-27T23:10:00Z
---

# Inverse guards and their exact coverage limits

***

All original orders below mean (u(x),d(x)) with d=v2(x+1).
[[theory/g2_divergence/L4548_original_inverse_tail_price/_index|L4548 supplies the full inverse-tail normal form and original threshold]].
The constructions here require ordinary positive sources; a product-adic
point is only a test of a proposed compact cover.

## Negative cycles give guarded original ancestors

Let -b, b>1, be a literal negative shortcut cycle of length L and weight s.
Write alpha=v2(b-1)<L and assume 3^s>2^L. If 3^s | n+b, then

    z=-b+(2^L/3^s)(n+b)

is integral, congruent to -b modulo 2^L, and T^Lz=n along the cycle's
word. Require z>0. Its depth is alpha, and z<n. If d(n)<=alpha then
u(z)<u(n), giving an original-price descent.

For -5 the word is 110, and the guard d(n)=2, n=4 modulo 9 gives
z=(8n-5)/9 with order ((2n+1)/9,2). For -17 the word is 11110111000;
the cycle states are -17,-25,-37,-55,-82,-41,-61,-91,-136,-68,-34.
Its direct guard is

    2187 | n+17, 2<=d(n)<=4,
    z=(2048n-2363)/2187,
    (u(z),d(z))=((128n-11)/2187,4).

Positivity holds for positive n satisfying this guard. Attaching the same
word to the even predecessor 2Tn=3n+1 instead gives

    d(n)=2, 729 | n+6,
    z=(2048n-105)/729,
    (u(z),d(z))=((128n+39)/729,4),
    T^12z=Tn, word 111101110000.                    (C17)

The inequality is 512n+156<729n+729. On n=8^N-5, odd N, this is
N=81 modulo 162: elementary cubic factorization gives
v3(8^N+1)=2+v3(N). The ordinary fixture n=723,z=2031 has orders
(181,2),(127,4) and common endpoint 1085.

A second guard is

    n=11 modulo 16, 243 | 32n+21,
    W=(32n+21)/243, z=32W-1,
    T^14z=T^4n, word 11111001001100.                (C29)

After five odd steps z reaches 32n+20. The remaining word 001001100
visits 16n+10,8n+5,12n+8,6n+4,3n+2,(9n+7)/2,(27n+23)/4,
(27n+23)/8,(27n+23)/16. The source congruence proves each parity,
and the last is T^4n on the input word 1101. W is positive odd and
128n+84<243n+243 proves original payment. On the shadow family this is
N=29 modulo 54, using ord_243(8)=54. The fixture n=3819,z=16095
meets at 6446.

**Controls.** At the C17 clocks the native 3x-1 endpoints are (40,1084)
and 5x+1 endpoints (62,1808). For C29 they are (2147,716) and
(383749,5968). The corresponding signed inverse of the 17-cycle fixes
17 itself: (2048*17+2363)/2187=17. No signed cycle is excluded.

## The complete cycle-prefix family fails at 507

Allow any phase of the negative 5-cycle or 17-cycle, any prefix length L
of its periodic word, and any suffix of k zero branches. Attach the word
to any state x_t with 0<=t<=3N of n=8^N-5. If the cycle starts at -b
with depth a=v2(b-1) and reaches -b' after L steps with s odd branches,
the candidate is

    z=-b+2^L(2^k x_t+b')/3^s.

Once the prefix includes its first zero, d(z)=a. Integrality makes z+b
a positive multiple of 2^L. Payment therefore requires

    2^L<=2^a u0+b-1,
    2^(L+k)x_t<=3^s(2^a u0+b-1)-2^L b'.            (1)

These inequalities bound L and k without a chosen word cutoff. Pure odd
prefixes have L<=a and are handled separately by their exact depth and
price; an even suffix again bounds k.

For N=3, n=507, u0=127, no member of this entire family pays at any
of the ten states

    507,761,1142,571,857,1286,643,965,1448,724.

The evidence checks all candidates allowed by (1). A separate exhaustive
forward method does not use the inverse formula: the initial cycle phases
have at most four odd branches, and these ten input states have depth at
most two. Thus every candidate has depth at most six and every paid one
is at most 64*127-1=8127. There are exactly 505 smaller-order positive
sources in that interval. For each, its possible agreement with a cycle
phase -b has length at most v2(z+b); check each length and every literal
even suffix. None joins the ten states. This finite exhaustive check,
with derived bounds, proves the stated all-length family failure.

The repair is outside this family: z=15231 has depth seven, core 119,
and T^23z=965=T^7(507), with word 1^7 0011101100000000. L4548
proves its infinite guard N=3 modulo 486. A second finite repair is
n=32763,z=15497215, orders (8191,2),(7567,11), with
T^40z=Tn and word 1^11 00100100010011001101000010000. Neither
witness establishes coverage for all odd N.

## Finite all-tail cover tests

Use L4548's least strict-leading surplus and exact threshold. For every
tail V through length 18, include every attachment allowed by its exact
valuation bound, without a time cutoff. Intersect its ternary guard with
3+9 Z_3. The union has relative measure 28223/59049, represented by
1987 disjoint cells. Each of 2030 inserted word witnesses is independently
reconstructed and replayed on an ordinary positive CRT source satisfying
both the binary prefix and source threshold. The largest admissible
attachment is 20, and the largest attachment adding a guard is 10. The
sample values 3,39,48,66,75,84,93 escape this finite union.

The larger restricted test, tails through length 24 with 1<=t<=7 and t<l,
has relative measure 2842042/4782969, in 83562 reduced cells with 85573
inserted witnesses. All witnesses are replayed. Independent direct residue
arrays check that compression loses or introduces no covered residues.
The evidence regenerates both computations; no saved success is read.

These figures measure compact ternary cylinders, not integer density,
orbit frequency, or an all-length obstruction. Escaping a finite list
is not escaping every inverse word. The guards themselves include an
original binary condition and a threshold that these ternary figures do
not assert for every integer.

## One arbitrary odd burst is still insufficient for a compact cover

Restrict to words 1^d 0^l attached at Tn. Set p=2^(l-1), d=r+1.
The inverse formula is

    W=(pn+(p+1)/3)/3^r, z=2^(r+1)W-1.              (2)

For strict leading contraction take the least 3^r>4p. On the cylinder
n=3 modulo9, integrality first requires l even. Then r>=2, and reduction
of 3pn+p+1 modulo27 forces 10p+1=0 modulo27. Since ord_27(2)=18,
this is exactly l=4 modulo18. The first permissible l has r=4.
Increasing l by18 increases its least r by at least11, because
2^18>3^11 and minimality gives 3^r<=12p. Each compatible depth-r guard
has relative measure 3^(-(r-2)). Hence their entire union has measure at most

    (1/9)/(1-3^-11)=19683/177146<1.                 (3)

Larger r supplies a subcylinder. Thus this entire strict-leading one-burst
family fails to cover 3+9 Z_3, at any length. Formula (3) does not name an
ordinary shadow input that lacks a predecessor, and does not exclude
noncontracting leading coefficients that pay by a finite additive term.
The first twelve guards have positive literal CRT tests; the first is
n=435,W=43,z=1375,T^9z=T(435). General tails with separated odd groups are
outside this obstruction and have already supplied C3 and C9.

## Why finite ternary support cannot replace source coherence

The mixed point (n_2,n_3)=(-5,3) meets a leading guard with t=7,
V=000100000010010101001100,r=12,d=10 and

    W=(131072n+138225)/531441.

At the ordinary integer n=3 this gives W=1,z=1023, whose order(1,10)
is above(1,2). The strict threshold is n>3. Moreover the required binary
prefix1101101 fails for the actual integer3, whose first seven bits are
1100010. A compact argument cannot substitute the ordinary representative
of a ternary coordinate without retaining the other coordinate and price.

The remaining selection problem uses all tails and one fixed ordinary
source. The full minimum and H2 hypotheses may force a successful guard;
no such implication, or all-tail compact cover, has been proved here.
