---
name: theory/models_computation/guarded_mod8/L1236_fixed_denominator_joint_bracket_failure/_proof
desc: "All nonzero numerator cosets and all 125 eligible length-25 words fail the specified mixed brackets."
tags: []
sources: []
created: 2026-10-25T02:32:00Z
updated: 2026-10-25T02:32:00Z
---

# theory/models_computation/guarded_mod8/L1236_fixed_denominator_joint_bracket_failure/_proof

The tested cells, top rates and identical-kernel pooling are those of
L1233. Complete-period enumeration gives a finite obstruction to this
specific wall-supply test. It supplies no termination certificate.

Let a parity word w have k ones and length m, and write its affine map
as (3^k x+b_w)/2^m. Put D=3^k-2^m>0. Its rational center is -b_w/D.
If w'=w[1:]+w[0] is the left rotation and e=w[0], then EXACTLY

    2 b_(w')=3^e b_w-eD,
    b_(w')=3^e 2^(-1)b_w modulo D.                          (R)

Indeed the rotated center is T_e(-b_w/D); it is the unique fixed point
of the rotated affine map. Thus parity rotation can multiply the
numerator's <2>-coset by 3. Deduplicating parity rotations before checking their actual cosets
is false without a further test.

An explicit witness is w=(110)^7(10)^2. Here

    D=9492289, b_w=135541829, b_(w')=198566599,
    -b_w mod D=6842506, -b_(w') mod D=771470.

The denominator is prime, ord_D(2)=296634, and
3^296634 mod D=2398701, not 1. Hence 3 is not in <2>, and these two
rotations have genuinely different binary-tail cosets. The order of
3 in F_D^*/<2> is 16. All cyclic phases were retained in the test.

In contrast, deduplicating ACTUALLY IDENTICAL <2>-cosets is sound.
Normalized carries c in (-D,0) update by

    c -> (c-(c mod 2)D)/2,

which is multiplication by 2^(-1) modulo D. The reduced period is
ord_(D/gcd(b,D))(2). Two numerators in the same orbit therefore give
cyclic cuts of the same binary tail, after removing their finite
preperiods. A common reset fixes the cyclic base and backward column
paths. Over the complete joint group/phase period, changing the cut
only permutes the global group label and adds fixed phase offsets.
The base, bit and terminal-column labels stay attached to the same
physical cuts. Their fair rates are constant in group/phase labels,
and the reverse pooling condition is unchanged. Thus the multiset of
brackets and its extrema are invariant. This is a group-labelled
statement, not merely equality of unlabelled digit frequencies.

The program enumerates all cyclic phases of words with A copies of
110 and B copies of 10, computes their actual b_w, then classifies
their attained <2>-cosets. It verifies finite positive integral unit
witnesses for two complete parity periods plus the guard lookahead.
Every represented binary tail contains the common reset 10010.
It then computes all 1944 forward and 1458 exactly pooled reverse
brackets. It also checks the 324 single-type marginals separately;
reverse mixed pooling alone was not used to infer them.

For a coset C, write M_12(C)=max_d f_(C,d)/a_d in the forward
direction, and similarly M_21 for the pooled reverse direction.
The last two columns below are MINIMA over all attained cosets of
these maxima; they may be attained at different cosets. Every entry
exceeds the corresponding certified UPPER bound on k log2(3)/m.

| A,B | k,m | D | Distinct parity necklaces / phases | Actual cosets | Binary periods | Upper growth allowance | min M_12 | min M_21 |
|---|---|---:|---|---:|---|---|---|---|
| 5,2 | 12,19 | 7153 | 3 / 57 | 3 | 1705 | 47549/47500 | 2205/682 | 882/341 |
| 6,2 | 14,22 | 588665 | 4 / 77 | 7 | six 15180; one 138 | 44379/44000 | 1575/1012 | 147/92 |
| 7,2 | 16,25 | 9492289 | 4 / 100 | 32 | 296634 | 50719/50000 | 216825/197756 | 53900/49439 |
| 7,1 | 15,23 | 5960299 | 1 / 23 | 1 | 594604 | 47549/46000 | 174825/148651 | 174195/148651 |

**Standing: all 43 tested cosets fail, with strict negative brackets
certified at an upper logarithm bound.** No failure is inferred merely
from a failed sufficient lower-bound test. The log bounds are obtained
from exact integer powers. The K7 row and the imprimitive K3 coset in
the second row agree with the separately enumerated single-wall calculations.

## Complete failure at (k,m)=(16,25)

The 32 distinct unit cosets in the third row have period 296634 and
their sizes sum to 9492288=D-1. They therefore cover EVERY nonzero
numerator modulo this prime D, not just a selected set of numerators.
On each coset, both mixed directions have a strict negative bracket.
There are between 570 and 824 negative forward cells, and between
360 and 588 negative pooled reverse cells, depending on the coset.
The strongest compact certificate of failure is

    min_C M_12(C)=216825/197756 > 50719/50000,
    min_C M_21(C)=53900/49439   > 50719/50000.

This also exhausts all cyclic 111-free parity words with 16 ones and
length 25. Such a word has nine zeros; the nine intervening runs of
ones have lengths in {0,1,2} and sum to 16. The deficit from nine
two-runs is two. Therefore either two runs have length one (the 100
phases already tested) or one run has length zero. The latter case
is a rotation of (110)^8 0 and has 25 distinct phases. Exact affine
evaluation verifies b_w nonzero modulo D in each of these 25 cases,
so every one is covered by the complete nonzero-coset test. Their
finite positive unit witnesses and guards were checked as well.

**Standing: the assertion that one of these 125 walls has all of
the specified joint brackets positive is false.** This is a failure
of that fixed-denominator supply test. It is not a failure of every
wall-supply mechanism, every possible pooling, the earlier successful
K8 comparison, or the whole conjecture.

The classification and count checks include 268 exact instances of
(R), three fresh tail-cut tests retaining the structural base labels,
an independent scalar enumeration of an entire 828-step joint period,
and exact agreement with the previously computed K3 and K7 counts.
