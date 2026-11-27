---
name: theory/g2_divergence/L10302_fixed_source_code_height/_proof
title: "Fixed-source height bounds on repeated block codes: argument"
desc: "Integer divisibility forces a quantitative factor-complexity bound and excludes eventual Thue-Morse codes in all three guarded block maps."
tags: []
sources: []
created: 2026-10-28T22:53:06Z
updated: 2026-10-28T22:53:06Z
---

# Fixed-source height bounds on repeated block codes: argument

***

The source g_0 is fixed. There is no new representative of a congruence
class when a window grows. Since c+e_j<=max(c+1,0)=(p-q)A,

    g_(j+1)+A <= r(g_j+A), hence g_j+A<=H r^j.         (1)

If the length-k words starting at i and j agree, iterate their affine
recurrences and subtract. Their digit sums cancel, giving

    q^k(g_(j+k)-g_(i+k))=p^k(g_j-g_i).

Coprimality implies q^k divides g_j-g_i. Strict increase makes this a
positive integer, and (1) yields

    q^k<=g_j-g_i<H r^j.                               (2)

Also g_j-g_i<=(r^j-r^i)H by applying (1) from time i first. For the
factor-complexity statement write d=P_e(k). Among the first d+1 windows
two agree at positions i<j<=d. Then (2) gives q^k<H r^d, exactly the
claimed lower bound. Dividing by k proves the limit inferior statement.
For the three dictionaries the slopes log q/log(p/q) are approximately
17.6548, 116.1103 and 7.5691; the exact logarithmic expressions govern.

## A specified nonperiodic exclusion

Define e_j as the number of binary ones in j, modulo 2. If k=2^m and
0<=i<k, then the binary expansion of 3k+i is that of 3 followed by the
m-bit expansion of i. Since 3 has even binary weight,

    e_(3k+i)=e_i.

Thus the prefix of length k repeats at position 3k. Inequality (2) would
force (q/r^3)^k<H. For all three triples, q^4>p^3, so q/r^3>1 and this
is impossible as k tends to infinity. For any fixed shift a, the matching
words have length k-a at positions 0 and 3k, for k>a. The same argument
gives (q/r^3)^k<H q^a and the same contradiction. Complementing all digits
preserves their equalities. A fixed finite prefix only changes the fixed
positive tail source and its finite H.

The native interpretations are exactly
[[theory/g2_divergence/L10300_native_block_ceiling_maps/_index|L10300]].
They exclude these specified codes in each language, not every code.
The signed 3x-1 cycle 5,7,10 repeats equal block states: its displacement
is zero, so the strict-positivity premise used in (2) fails. For the
native-five versions of the three-step words, the slope is 25/8 and
25^3>8^4; this particular self-similar rate comparison does not exclude
their Thue-Morse code. No finite native-five prefix proves divergence.

## Why the repetition bound does not close the languages

For fair independent binary digits, two length-k words at distance d>0
agree with probability 2^(-k), even when they overlap. The equality graph
on the k+d positions is a union of d paths, leaving d free bits and k
independent constraints. Set k_j=ceil(j/128)+16. A union bound gives

    Prob(some i<j matches the length-k_j word at j for some j>=1)
      <=sum_(j>=1)j 2^(-k_j)
      =2^(-16)sum_(a>=1)(16384a-8128)2^(-a)
      =385/1024<1.                                   (3)

Consequently a set of codes of probability at least 639/1024 has no such
match. Every repeated length k in those codes satisfies k<j/128+17.
All three ratios obey p^128>q^129, hence q^(1/128)<r. Choosing the
finite numerical allowance H=q^17 makes every necessary bound
q^k<H r^j in (2) hold for those abstract codes. This does not establish
the stronger displacement assertion or assign an ordinary source to any
such code. It shows that a universal violation of the simpler repetition
bound is false. A finite description of an orbit is not itself a bound
on factor complexity: a computable binary word can list all finite words.

The exact first tests realize the finite Thue-Morse prefixes of lengths
4,8,16,32,64 by their least positive residue modulo q^L. The source bit
lengths are respectively 6,24,46,96,191; 44,87,176,352,703; and
23,56,111,222,448 for the three triples. Each finite test has its own
source; none is used as an infinite fixed-source premise. The tests also
reconstruct the three original literal fixtures, verify their repeated
word divisors, and check (3), the integer rate comparisons and overlapping
word counts for k<=5,d<=6. The proofs above cover unbounded lengths.

The remaining arithmetic input is the location of the compatible residue

    -p^(-L) sum_(i<L)(c+e_i)p^(L-1-i)q^i modulo q^L.

For an infinite ordinary run it must have the same positive representative
g_0 for all L. Repetition bounds and finite CRT consistency do not exclude
that possibility, and no bound for the complete weighted Schur determinant
has been deduced from them.
