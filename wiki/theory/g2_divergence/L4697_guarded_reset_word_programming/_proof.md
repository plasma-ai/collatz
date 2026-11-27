---
name: theory/g2_divergence/L4697_guarded_reset_word_programming/_proof
title: A binary isometry in the ternary reset conductor
desc: Exact reset arithmetic programs finite source words, and zero-padded positive originals certify the stated full input depth and finite price floor.
tags: []
sources: []
created: 2026-10-28T08:40:00Z
updated: 2026-10-28T08:40:00Z
---

# A binary isometry in the ternary reset conductor

***

Write y=(43/256)3^delta(x+5)+q at a W boundary. At F,
delta=-3 and q=-1/27. The same source m=(129n-239)/256 is paid
at its original n, before any of the following transitions.
[[theory/g2_divergence/L4687_sparse_gap_positive_excess/_index|The reached F construction]]
and [[theory/g2_divergence/L4686_guarded_sparse_gap_descent/_index|the full original-price and reset identities]]
provide these premises at author standing.

## The exact reset

For W_r with r>=6, the first 3r-8 output bits are those of the
odd-denominator rational q. If their odd count is o and their endpoint
is q_K, the last nine bits are those of

    q_K-215*3^(delta+o-2r).

The final reference value is q_next and the final exponent is
delta+o-2r plus the odd count of those nine bits. The next I^6 guard
makes this an identity of the actual positive pair, not only of the
reference rational.

Choose r=6+256k and h=7+128k. The rational -1/27 has prefix 100101
and then alternates 10 at 1. Since 3r-14 is even, it has
(3r-14)/2 complete alternating pairs before the last nine steps and
its pre-tail value is 1. Its pre-tail exponent is -10-128k. The last
nine bits are always 010101000: the coefficient 3^(-128k) is 1
modulo512, so the whole rational tail has the same nine-bit cylinder.
This tail has three odd letters, and its affine map sends 1 to
101/512. It follows that

    a(k)=43/(256*3^h),
    q(k)=(101*3^h-215)/(512*3^h).                  (1)

These are both coordinates of the propagated comparison. In particular
the changing ternary denominator has not been dropped.

## Every binary residue occurs

Since 3^128=1 modulo512 and 101*3^7-215=220672 is divisible by512,
the numerator in (1) is divisible by512. For k!=l, cancellation in
the difference gives

    v2(q(k)-q(l))=v2(3^(128(k-l))-1)-9.

Repeated squaring of powers of three gives
v2(3^(128d)-1)=9+v2(d) for every nonzero integer d, with negative
d interpreted through its odd denominator. Therefore

    v2(q(k)-q(l))=v2(k-l).                        (2)

The map is well-defined and injective on k modulo2^K, hence bijective
on that finite set. A requested finite source word v has one binary
cylinder residue modulo2^K, K=|v|. Choose the unique k modulo2^K
that maps to it. Choose s>=6 with 3s-8>=K. At the W_r endpoint the
next W_s guard gives x'+5=0 modulo2^(3s), so a(k)(x'+5)=0
modulo2^K. The actual integer y' thus has the requested word v.

For exact depth L, take the residue 2^L-1 modulo2^(L+1) and
s>=max(6,ceil((L+9)/3)). Then d(y')=L, including the terminating
even step. This is a full finite-word assertion, not a statement about
the density of integer realizations.

## A genuine record cut immediately before the spike

Initialize slope records at F and count the source odd letters minus input
odd letters from that cut. On each
six-clock portion of the alternating middle this difference decreases
by one. For r=6 the complete words are

    input:  (110)^6 0,
    output: 1001011010 010101000.

Directly reading these nineteen letters puts the last strict running
minimum at clock 17. Each increase r -> r+256 inserts 768 clocks
of the alternating middle, a multiple of six, lowering its running
minimum without changing either end pattern. Hence the final record
of W_r is always at clock 3r-1, two before the boundary. Those last
two source steps are even, so the source value at that record is
4y'. Its full future includes y' two clocks later, and therefore

    D(source at record)>=3L-4.                    (3)

During the next L source odd steps the input follows I triples.
At each input even step the odd-count difference increases by one;
there are at least floor(L/3) such steps. The slope excursion above
its running minimum is therefore at least floor(L/3). This proves
unbounded record depths and drawups on the guarded family.

## Positive finite originals and the complete input depth

Let w=HEAD W_r W_s I^6 and N=|w|. Write its unshifted affine map
as F_w(n)=(A n+B)/2^N, with A positive odd. Appending 2N zeros
leaves A,B unchanged and increases the denominator to 2^(3N).
Choose

    rho=-B A^(-1) modulo2^(3N),
    n=rho+j*2^(3N),

where j is the least of 1,2,3 making n divisible by three. This is a
positive ordinary integer with exactly the entire prescribed finite
word and padding. The same fixed source is integral, positive and
J9-cheaper by the original entrance calculation; no new source is
introduced at the spike.

Every odd run in w has length at most four. The padding consists of
2N even steps. Its final value z satisfies z+1<=4*3^N+1: indeed
n<4*2^(3N), and the word intercept obeys B<3^N 2^N, so the integral
endpoint z is at most 4*3^N. Thus

    (z+1)^3<=2^(6N+12).

For the entire later future, T^u(z)+1<=(3/2)^u(z+1).
The literal inequality 27<32 bounds its depth score after the padding
by 12. Before the padding all odd depths are at most four, and during
the padding they are zero. Since the original has depth four, its
full D is exactly 12.

The finite original J9-floor also holds through w. At each position
t in HEAD, let d_t be the odd run length in HEAD I^6 and let P_t
be its homogeneous input product. Direct finite rational comparison
gives P_t^9 2^(8(4-d_t))>=1. The positive deposits then imply
J9(T^t n)>=J9(n) at each such cut, uniformly in the binary cylinder.
The exact finite table is reconstructed by the evidence. HEAD has 143
odd letters in 216 clocks, with 3^143/2^216>1; hence its final value
is above n. Subsequent W boundaries increase,
internal states stay above their starting values, and their depths
are at most two, so the same floor holds through the rest of w.
The floor is finite; it is not the complete global-minimum premise.

For compact checks, an I^r word has unshifted numerator
3^(2r)x+5(3^(2r)-2^(3r)), and the additional even step only adds one
denominator bit. The source alternating segment is checked by its
whole cylinder z=1 modulo2^(2q), then mapped to
3^q((z-1)/2^(2q))+1. This permits exact positive witnesses without
iterating their longest words. The retained examples are

| L | k | r | Original bit length |
| --- | --- | --- | --- |
| 2 | 6 | 1542 | 14642 |
| 4 | 2 | 518 | 5426 |
| 6 | 50 | 12806 | 116018 |

The proof, not these three examples, supplies every L.

The arithmetic uses the ternary reset, the coefficient 215, and the
positive-integer completion. The native signed and quinary cycles
have different reset data. The full-depth completion also uses
27<32, which cannot be substituted for the quinary growth factor.
This family does not refute cofinal H2 or an original-dependent
completion rate: the original changes with the finite requested
word. All conclusions remain author-recorded.
