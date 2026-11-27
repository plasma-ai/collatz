---
name: theory/models_computation/L7743_thue_morse_hull_parser/_proof
title: "A uniform source clock for the full Thue-Morse hull: proof"
desc: "Uniform finite squares, a nonzero valuation-height contradiction and a source-only literal parser bound."
tags: []
sources: []
created: "2026-10-28T09:30:00Z"
updated: "2026-10-28T09:30:00Z"
---

# A uniform source clock for the full Thue-Morse hull: proof

***

## 1. Two elementary combinatorial facts

Let t_i be the parity of the binary digit sum of i. Then

    t_(2i)=t_i,  t_(2i+1)=1-t_i.

An overlap of period p is a factor of length 2p+1 with period p.
The sequence t has no overlap.

Proof by induction on p. If p is odd, its first p+1 letters have the
same first and last letter, so they cannot alternate throughout. Some
adjacent pair in them is equal. The copied equal pair p positions later
also lies in the overlap. But an equal adjacent pair in t can start only
at an odd absolute index, because t_(2i) and t_(2i+1) differ. Adding odd
p reverses this parity, a contradiction. If p=2r, take the letters in
positions 0,2,...,4r of the alleged overlap. The recurrence above makes
them a factor of t, or its bitwise complement, of length 2r+1 and period
r. Complementing back if necessary contradicts induction. This includes
p=1, and proves the assertion.

In particular every length-five factor has an equal adjacent pair:
otherwise it would be 01010 or 10101, an overlap of period two.

For n=2^k, write mu^k(0) for t_0...t_(n-1), and mu^k(1) for its
complement. Binary digit sums give

    t_(jn+r)=t_j xor t_r,  0<=r<n.

**Uniform square.** Every length-(6n+1) factor of t has a prefix

    U V V b,   p=|U|<=4n, |V|=n, b!=V_0.

Indeed, from any start move to the next n-block boundary, a distance in
1,...,n. The next five complete n-blocks are determined by five
successive letters of t. Two adjacent ones agree; their first index
among those five is at most three. They give V V starting at p<=4n.
The next letter must differ from V_0, since V V V_0 would be an overlap.
The same assertion holds for every infinite word in the factor hull,
because it is an assertion about one finite prefix.

This proof supplies uniformity in an arbitrary shift; it never bounds
the shift index and never chooses a new arithmetic source.

## 2. Uniform irrationality from the square

Let q=u/v in lowest terms with 0<q<1, v odd, beta=v2(u)>0, and

    v^5 < 2^(6 beta).                                      (1)

For any word z in the one-sided factor hull of t, set
X=sum_(i>=0) z_i q^i in Q_2. Then X is irrational.

For n=2^k choose U,V,b as above. Define the polynomials

    Q=1-q^n,
    P=(1-q^n) sum_(i<p) z_i q^i + q^p sum_(i<n) z_(p+i) q^i.

The rational function P/Q has digit expansion U V V V ... . Its first
disagreement with z is exactly at index p+2n. The difference at that
index is +1 or -1. Every later term has strictly higher 2-adic
valuation. Since Q is a 2-adic unit,

    v2(Q X-P)=beta(p+2n).                                 (2)

Both P and Q have degree at most p+n, so v^(p+n) clears their
denominators. In the real numbers, independently of the 2-adic sum,

    0<Q<1,  0<=P<1/(1-q).

The bound on P follows by separately bounding the two nonnegative
finite sums; their sum is at most (1-q^n)/(1-q).

If X=f/t were rational in lowest terms, t would be odd because X is
2-adically integral. The nonzero integer

    E=v^(p+n)(f Q-t P)

would satisfy

    v2(E)=beta(p+2n),
    |E| <= v^(p+n)(|f|+t/(1-q)).

Since v>u>=2^beta and p<=4n,

    2^(beta(p+2n))/v^(p+n)
        >= (2^(6 beta)/v^5)^n.

This diverges by (1), contradicting |E|>=2^v2(E). This argument compares
one nonzero ordinary integer's valuation with its height. It does not
identify the real and 2-adic values of an infinite series.

Overlap-freeness is essential: it gives the exact first mismatch and
nonzero E. A generic square without that next-letter condition does
not suffice for this argument.

## 3. Effective bound for one literal source, independent of cursor

Use the existing literal top maps

    g(A)=(81A+65)/64, A=15 mod64; h(A)=A/2, A even;
    H=gggh, J=ggggh, P=HJ, Q=JH.

The words P,Q both have seven g moves, two h moves, nine macro letters,
and 44 native steps from 4A. Their affine triples are

    a=3^28=22876792454961, d=2^44=17592186044416,
    c_P=96984355239265, c_Q=87928940721505.

Put q=d/a, k0=c_P/d, Delta=(c_Q-c_P)/d, and

    Z(A)=-(A+q k0/(1-q))/(q Delta)=f/t,
    f,t coprime, t>0.

Here beta=44, v=a, v2(q Delta)=18, and the exact inequality

    3^140 < 2^264

is (1). After K legal P/Q blocks of this *same* source, with code
z_0...z_(K-1), the affine identity gives

    A+q k0/(1-q)+q Delta sum_(i<K) z_i q^i
       =q^K(A_K+q k0/(1-q)).

The right parenthesis is 2-adically integral, so

    v2(Z(A)-sum_(i<K) z_i q^i) >= 44K-18.                 (3)

In particular one legal block forces Z(A) in Z_2, hence t odd. Take
the first power of two n for which

    2^(264 n)(a-d) > a^(5n)((a-d)|f|+ta).                (4)

This search terminates. No legal prefix of K=6n+1 P/Q blocks can have
its code in the factor language of t. Otherwise its prefix contains
U V V b from section 1, with p+2n<=6n. Complete this finite factor by
any actual shifted tail of t. Equation (3) has strictly higher
valuation than 44(p+2n), so the same nonzero integer E of section 2
has valuation exactly 44(p+2n). Inequality (4) contradicts its height
bound. This is a bound from A alone, uniform over all occurrences and
all shifts of the finite code.

The numerical bound is intentionally conservative. Its purpose is total
termination of a source parser, not a sharp estimate of its clock.

## 4. Full macro factors, including arbitrary internal starting phases

Let L be the factorial language of the infinite g/h word obtained by
substituting P,Q for the letters 0,1 of t. Its words may start or end
inside either block. L is decidable directly, without a cursor.

For a requested macro factor of length ell, it suffices to consider
code factors of length ceil((ell+8)/9). Choose n=2^k at least that
large. Every length-at-most-n code factor is contained in one or two
successive mu^k blocks. The four pairs 00,01,10,11 all occur in the
first eight letters of t. Hence every such factor occurs in the first
8n code letters. Search their expansion into P,Q; this is an exact
membership test, not a sampled language.

There is no infinite g/h path from an ordinary positive top whose every
prefix lies in L. An alignment with complete P/Q blocks starts after
at most eight macro letters. If necessary, pass to one of these finitely
many alignments along arbitrarily long admitted factors. The resulting
positive top would have arbitrarily long legal P/Q factors, contradicting
section 3. One can avoid this compactness phrasing altogether: after at
most eight macro moves the top is at most 256(A+2). In fact each move
obeys A'<=2A+2. Use a common denominator for the affine rational function
Z(x) and bound its numerator on 1<=x<=256(A+2). Replacing |f|,t in
(4) by these upper bounds gives one n valid for every possible
alignment. A macro prefix of length 8+9(6n+1) is then impossible.

The implementation in `research/models_computation/automatic_order_compatibility/hull_compatibility/evidence/util/thue_morse_hull.py` implements this uniform bound and stops at the first failed
literal guard or the first prefix outside L. It retains every guard
of one actual positive source. In particular it does not switch between
CRT realizers when it changes the occurrence witnessing language membership.


## Controls and scope

The signed ternary pair has the same analytic inequality, with offsets of
opposite sign. The quinary pair does not satisfy this sufficient estimate:
5^140>2^264. This gives no rational quinary realizer and does not exclude
all alternative bounds. Periodic control cycles are untouched.

The proof is self-contained and imports no theorem about automatic sequences
or irrationality. It uses one ordinary source through every literal guard.
It constructs neither global Collatz descent nor a synchronous comparison.
The finite tests include the uniform square, overlap, rational approximants,
exact finite factor membership and six literal families up to 128 code blocks.
