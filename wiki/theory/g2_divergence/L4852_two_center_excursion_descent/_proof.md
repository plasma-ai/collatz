---
name: theory/g2_divergence/L4852_two_center_excursion_descent/_proof
title: A finite companion with both even and odd loops
desc: |
  Eight affine identities, ordinary endpoint guards and four paid initial
  sources prove the conditional two-center descent.
tags: []
sources: []
created: 2026-10-27T07:29:46Z
updated: 2026-12-09T08:21:53Z
---

# A finite companion with both even and odd loops

This is the author-recorded proof of
[[theory/g2_divergence/L4852_two_center_excursion_descent/_index|L4852's conditional original-source descent]].

For a finite binary word w of length L and with s ones, write
T_w(x)=(3^s x+C(w))/2^L. The specified branches are T_0(x)=x/2 and
T_1(x)=(3x+1)/2; a word is literal when these branches agree with the
actual parities. Define three affine relations:

    A(x)=(17x-95)/36,
    Z(x)=17x/4,
    P(x)=(17x+5)/12 = (17/12)(x+1)-1.

## Exact transitions

The word pairs are the following. Each row means T_v H = H' T_w.

| H | input w | output v | H' |
| --- | --- | --- | --- |
| A | 110 | 110 | A |
| A | 1110 | 0111 | A |
| A | E=110000010 | E'=100011101 | Z |
| Z | 0 | 0 | Z |
| Z | R=001111110110 | R'=111101000010 | A |
| A | F=1110000101 | F'=0100111110 | P |
| P | 1 | 1 | P |
| P | U=110000110111011110 | U'=010111110100110100 | A |

For direct checking, the nontrivial bridge data are:

| word | L | s | C(w) |
| --- | --- | --- | --- |
| E | 9 | 3 | 143 |
| E' | 9 | 5 | 1249 |
| R | 12 | 8 | 26500 |
| R' | 12 | 6 | 1705 |
| F | 10 | 5 | 1067 |
| F' | 10 | 6 | 3862 |
| U | 18 | 11 | 2118703 |
| U' | 18 | 10 | 284126 |

For H(x)=a x+b and a pair of equal-length words w,v with respectively
s,r ones, its target coefficients are

    a'=3^(r-s)a,
    b'=(3^r b+C(v)-a'C(w))/2^L.

Substitution proves every row, including both one-letter loops. No
occurrence assumption is used to prove these formal identities.

## Integer guards on the one actual input

At an A-boundary after a complete input token, the last input bits are at
least two ones followed by one zero. Their endpoint x satisfies x=4 mod 9.
The next token starts 11, giving x=3 mod 4. Thus x=31 mod 36 and x>=31,
so A(x) is an ordinary positive integer.

At a Z-boundary after E, the future is 0^gR, with at least two zeros.
Hence x is divisible by four and Z(x) is a positive integer. During each
inserted zero, at least three input zeros remain, including R's first two;
Z(x) is then even. The arbitrary 0/0 loop is literal.

At a P-boundary after F, the preceding input step is odd, so x=2 mod 3.
The future begins with at least two ones, from 1^rU and U's initial 11.
Therefore x=11 mod 12 and P(x) is a positive integer. During every inserted
one, at least three input ones remain. The identity
P(x)+1=17(x+1)/12 gives an odd output, and the next P-state is integral.
Thus the arbitrary 1/1 loop is literal.

For every fixed bridge, both the starting and ending transformed values are
positive integers by these guards. The affine identity implies

    3^r y_start+C(v)=2^L y_end.

Since 3^r is invertible modulo 2^L, y_start has the unique residue class
whose literal L-bit parity word is v. This uniqueness follows inductively
from the even and odd inverse branches. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) The actual positive orbit of
that start therefore follows v and reaches the displayed positive endpoint.
Consequently every finite bridge is literal, and all bridges concatenate
on this same integer orbit. Endpoints are never independently chosen.

## Paying the first token

The first A-state is not assumed integral. Instead acquire the output at
the end of the first fixed entry word, before any variable loop:

| first token | input time c | acquired output m |
| --- | --- | --- |
| 110 | 3 | A(T^3(n))=(17n-75)/32 |
| 1110 | 4 | A(T^4(n))=(51n-133)/64 |
| E0^gR | 9 | Z(T^9(n))=(459n+2431)/2048 |
| F1^rU | 10 | P(T^10(n))=(1377n+7753)/4096 |

The endpoint guards prove positivity and ordinary integrality in every row.
The first two expressions are strictly less than n. In the third row n
starts 11, so n>=3 and 2431<1589n. In the fourth it starts 111, so n>=7
and 7753<2719n. These inequalities prove m<n, without a later source restart.
The complete parity tape of m is exactly the recoded tape after discarding
its first c bits.

## Divergence, H2 and scope

Expand each of the finitely many fixed bridges into its individual affine
states. The two variable loops add no states. There are 47 distinct states,
all with positive slope; their slopes lie between 17/324 and 153/4. For the
infinite conclusion it is enough that the graph is finite and positive,
which also follows immediately from the coefficient update formula.

At every synchronous time after acquisition,
T^t(m)=a_s T^(t+c)(n)+b_s. Finite positive slope bounds give divergence
equivalence. The exact branch identities and positivity satisfy
[[theory/g2_divergence/L4553_finite_affine_h2_transport/_index|L4553's hypotheses for H2 equivalence]].
Discarding a finite initial prefix changes neither divergence nor H2.
If n were the least divergent H2 source, the smaller m would contradict
that leastness. This proves precisely the stated language exclusion.

The formal language admits unbounded lengths of both kinds of loop. Such a
formal tape is not thereby the parity tape of an ordinary integer. Nor does
H2 force this language, the specified bridges or their original entry guards.
The conclusion leaves the whole L528 source-coverage problem open.

## Controls and verification record

The unchanged bridge maps fail for the signed and quinary maps. For the
E/E' row, compare T_E' A with Z T_E: for 3x-1 their constant coefficients
differ by -2565/1024; for 5x+1 their linear coefficients differ by 2125/1152.
Thus the same operation has no asserted signed or quinary descent conclusion.
The positive inverse-chain rigidity comparison has a separate sign-sensitive
step; it is not used as a premise here.

The argument is author-recorded. The finite evidence reconstructs every edge,
checks the acquisition identities, replays 64 positive finite integer pairs,
and checks the stated cousin failures. It supplies no independent examination
or infinite ordinary realization.
