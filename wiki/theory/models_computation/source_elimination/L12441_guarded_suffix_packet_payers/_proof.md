---
name: theory/models_computation/source_elimination/L12441_guarded_suffix_packet_payers/_proof
title: "Guarded packet suffix payers with a nonpower entrance: argument"
desc: "Two exact suffix guards pay their unchanged packet originals; one also has a canonical nonpower entrance with its full independent clock."
tags: []
sources: []
created: 2026-10-29T22:55:00Z
updated: 2026-10-29T22:55:00Z
---

# Guarded packet suffix payers with a nonpower entrance: argument

***

Put D=3^23, C0=452462283127, N0=181549864782, P=188286357654,
N=N0+Pj, A=2N/3+2 and R=(2^(N+36)-C0)/D+1. The packet prefix and
price inequalities consumed from
[[theory/models_computation/source_elimination/L12433_exit_coalescence_payer/_proof|L12433's full-divisor source construction]] are

    W0=(OOE)^10 EOOO,
    T^34(R-1)=2^(N+2)-5,
    T^(N+36)(R-1)=3^A-10,
    2^(N-1)<R<2^N,  R positive, even and 3-free.

The long source word is (OOE)^(N/3) OO, and the total source odd count
through the peak is A+23. All original divisors and clocks are retained.

## Exact exit identities and guards

The retained parity words have these parameters:

| representative | k | length i | source odds a | donor odds b |
| --- | --- | --- | --- | --- |
| j*+2^256 | 1 | 1691 | 871 | 870 |
| j*+2^1160 | 51 | 1846 | 1017 | 966 |

For a word W the physical affine constant starts at zero and obeys
beta(WE)=beta(W), beta(WO)=3beta(W)+2^length(W). The checker reads each
word from evidence/assets/payer_words.json, reconstructs it from the actual
z=3^A modulo 2^(i+3), and verifies

    a=b+k,  beta(U)-10*3^a=beta(V)-3^b=K.

Thus 3^a(z-10)+beta(U)=3^b(3^k z-1)+beta(V) exactly. Both words
have length i, so the actual exits meet. The canonical power donor
Q=2^(A+k) follows O^(A+k) to 3^(A+k)-1. The full clocks are therefore
N+36+i and A+k+i. Since A+k<N-1, both donors are below the original R.

A length-i parity word depends only on its initial value modulo 2^i.
The exponent difference A(j)-A(j0)=4*3^22*(j-j0) shows that z modulo
2^i is constant for j=j0 modulo 2^(i-4): elementary repeated squaring
gives v2(3^(4r)-1)=4+v2(r) for nonzero integers r. Thus the first
guard is modulo 2^1687 and the second modulo 2^1842. The evidence
also recomputes a second representative of each guard.

## A literal nonpower entrance

On the first guard put h=A+1 and Q_np=(2^(h+2)-2)/3. The packet has
A=2 modulo 3 and A=2 modulo 4. Thus h is odd and 3 does not divide
h+1. Factoring powers of 4 gives
v3(2^(h+1)-1)=1+v3(h+1)=1. Hence Q_np is 3-free, has v2=1 and
odd part (2^(h+1)-1)/3>1. It is canonical and not a power of 2.
Its head follows

    Q_np-1 --O--> 2*(2^h-1) --E--> 2^h-1 --O^h--> 3^h-1.

All parities and divisions are literal. The inequality
Q_np<2^(A+2)<2^(N-1)<R retains the full original price. Appending the
first donor suffix gives full clocks N+1727 and A+1694. Its tail after
its initial odd run has length of order A and cannot be erased from the clock.

The source and donor odd counts are A+23+871 and A+872. Substituting
R-1=(2^(N+36)-C0)/3^23 and Q_np-1=(2^(A+3)-5)/3 into the full
cross-multiplied formulas gives homogeneous defect

    2^1691 * 3^(A+871) * (5*2^(N+36)-C0*2^(A+3)) > 0.

Its constant part is the negative of this quantity. This is a numerical
cancellation at the actual original price. The successful parameter set
is that of the underlying suffix: the new entrance first meets the same
power orbit and does not add ordinary coverage by itself.

## Evidence and scope

Both finite suffix words, their exact constants and odd counts are retained.
The astronomical source and donor runs are justified by the parameterized
literal identities rather than materialized. The evidence checks the full
divisor D, guard representatives, canonical ranks and prices. It replays
the complete 3x-1 cycles through 5 and 17 and 5x+1 cycles through 13 and 17
with their own letters and never infers their termination.
