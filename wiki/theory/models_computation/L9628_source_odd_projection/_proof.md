---
name: theory/models_computation/L9628_source_odd_projection/_proof
title: "Argument for L9628"
desc: "source odd projection gives finite native descent certificates."
tags: []
sources: []
created: 2026-10-29T11:15:00Z
updated: 2026-10-29T11:15:00Z
---

# Argument for L9628

***

Assume d is positive, odd and coprime to 3. At an actual odd phase x, the projection is (x-1)/2 when x=3 modulo 4
and (x-3)/2 when x=1 modulo 4. Skip nonpositive values. The offset in
the choice law is literally 1; the subsequent orbit always uses the
original native offset d. There are at most M-1 positive integers below
M. Stop on exit or the first repeat. A repeated segment is an ordinary
cycle, with its actual least period and every phase known. It therefore
satisfies its full divisor equation, not just a shared-factor congruence.

Process source phases in the displayed order and retain the first cycle
with p_prime<2*k_prime. Complete reconstruction gives:

| d | Source word | Source phase x | Seed | Transient length | Target word at its minimum | Target min | Source max | Target max |
| ---: | --- | ---: | ---: | ---: | --- | ---: | ---: | ---: |
| 235 | 11100 | 893 | 445 | 0 | 1110010 | 445 | 3572 | 2060 |
| 233 | 0011001101111 | 2449 | 1223 | 0 | 1111010111000 | 1223 | 10540 | 9784 |
| 233 | 0000101111111 | 1489 | 743 | 17 | 11111001111011011000011100 | 1015 | 23824 | 16624 |

The evidence examines every earlier seed, so these are source-derived
outputs, not targets selected first and fitted afterwards. It verifies
all source and target parities and every transient and cycle height.
At offset 1, p_prime<2*k_prime is exactly the nonterminal test for a
positive integer cycle: if any odd phase is 1 the cycle is {1,2};
otherwise the accelerated odd-cycle identity gives
2^p_prime=product(3+1/x)<4^k_prime. Powers of a displayed cycle do not
alter this ratio. Native success alone does not imply unit success.

## Proper arc and ordinary costs

In these positive-offset cycles the maximum is even and its next step is
M/2, so R=0 is an actual nonempty proper source arc. Rotate the output
to its minimum Z, delete its final 0 to get U, and put

    Delta=2*Q_U-A_U,
    J=Q_U*M-A_U*(M/2)-d*S_U,
    h=J/Delta=M/2-Z.

For each U-prefix j write
C_j=(A_j*(M/2)+d*S_j)/Q_j and B_j=A_j/Q_j. Add the retained arc
phase M-2h. All heights lie in (0,M) precisely when
max_j((C_j-M)/B_j)<h<min_j(C_j/B_j), with the retained row included.
Substitution reconstructs every native phase, establishing full Delta|J.

| Source max | h | Full open interval | Native exponent e | Unit-prefix exponent e |
| ---: | ---: | --- | ---: | ---: |
| 3572 | 1341 | (893,1786) | 33 | 57 |
| 10540 | 4047 | (954749/243,5270) | 1150 | 2989 |
| 23824 | 10897 | (1825513259/177147,11912) | 21320004 | 18627459 |

Every canonical seed is y=(2^e-d*S_U)/A_U>1, ending at
2^(e-|U|), with full prefix values

    (A_j*2^e+d*(A_U*S_j-A_j*S_U))/(A_U*Q_j).

For unit-prefix cost set d=1 independently; this does not normalize a
native output. The native signed shift
t=(A_U*Z+d*S_U-2^e)/(A_U*Q_U) is integral and negative in all three
cases. Its sign does not lower the actual ordinary seed cost.

For example U=111001 has A_U=81,S_U=89,Q_U=64. Its native seed is
(2^33-20915)/81 and its complete prefix maximum is
(27*2^33-203040)/648 after three steps, rather than 2060.
The other maximizing expressions are reconstructed exactly by the evidence.

To obtain large exponents without materializing 2^e, lift the discrete
logarithm of d*S_U to base 2 modulo 3,9,...,3^k. At each step exactly
one of e,e+o,e+2o works, where o is the previous order. The identity
v_3(4^(3^j)-1)=j+1 proves the order 2*3^(k-1). Choose the least
representative with e>=|U| and 2^e>A_U+d*S_U. Parity is checked in its
finite residue cylinder modulo 2^|U|. Comparing the exact affine forms
above selects the largest prefix without expanding enormous powers.

## A certificate produced after the target

For the middle output, the integer source quotient G_w has ascending
coefficients

    B=[28463104,9328640,3030016,970240,313472,99520,32552,10540],

while the target quotient has

    C=[3299840,1080064,350080,114208,37448,12172,3902,1223].

They satisfy B*F_g=C*F_w modulo Y^8-8192 by L9627, and
B(3)=206271628 is coprime to the full 1631. The generating rule comes
before this certificate. It remains unknown whether complete ordinary
unit closure forces any accepted output.
