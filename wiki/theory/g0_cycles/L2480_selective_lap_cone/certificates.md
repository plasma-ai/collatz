---
name: theory/g0_cycles/L2480_selective_lap_cone/certificates
desc: >-
  Explicit signed occurrence comparisons on small-denominator unit cycles,
  a mechanical word, and the retained long word check selective transport.
tags: []
sources: []
created: 2026-10-27T09:00:21Z
updated: 2026-10-27T09:00:21Z
---

# theory/g0_cycles/L2480_selective_lap_cone/certificates

Every index refers to an actual occurrence of the same closed word;
y_(j+K)=y_j numerically, while their affine prefix coordinates differ.
The checks reconstruct the rational values from the word, without taking
decimal approximations as inputs. The
[[research/g0_cycles/shared_integer_values/cyclic_transport/evidence/_index|shared
evidence]] retains the supports and checks both the value and the affine
identity for every certificate below. These are construction tests on
nonintegral sources, not exclusions of an unknown integer cycle.

## Small-denominator exact-zero fixtures

Use these words and their phase-zero numerators:

| Name | Word | Numerators in orbit order | Denominator |
| --- | --- | --- | ---: |
| Four-state | (1,1,1,4) | (65,121,205,331) | 47 |
| Ten-state | 1^4 2^6 | (7789,11933,18149,27473,41459,31219,23539,17779,13459,10219) | 499 |
| Seventeen-state | (1,1,1,1,1,2,1,1,2,1,2,3,2,1,1,1,5) | (187,283,427,643,967,1453,1091,1639,2461,1847,2773,2081,781,587,883,1327,1993) | 5 |

The following comparisons are supported on two actual laps:

| Source | Comparison x | Affine identity | Value |
| --- | --- | --- | ---: |
| Four-state | y_0-y_1+y_4 | 2^7 x=17y_0+1 | 9/47 |
| Ten-state | -y_0+y_6-y_10-y_12+y_19 | 2^30 x=1926107y_0+36640379 | 31/499 |
| Seventeen-state | y_0-y_1-y_18+y_21-y_30 | 2^46 x=129392904007y_0+9234454225671 | 1/5 |

Each identity has positive slope and forcing and gives 0<x<1.
Multiplying a source by its denominator replaces the literal offset one
by 47, 499 or 5 and multiplies x by the same amount. The displayed
values become 9,31,1, respectively; all integer clearings survive.

## The 306-state mechanical word

Let e_i=floor((i+1)485/306)-floor(i485/306), 0<=i<306,
and reconstruct the closed unit source with that phase order. Then

```text
x = -y_0-y_4+y_6+y_17-y_19,
2^30 x = 108629y_0+4218666409,
v_2(x)=0,   v_3(x)=5,   0<core(x)<1.
```

A subunit comparison is

```text
x = -y_0+y_2-y_4+y_12+y_16-y_26,
2^41 x = 8290327y_0+1818115187,       0<x<1.
```

Both are already in the cone on a single lap. Finding them in a two-copy
search does not establish a necessary role for closed selective placement.
This is the word used in L2161's width-96, modulus-12 fixture; its
separately integral edge matchings do not constitute a shared integer cycle.

## A genuinely selective long-word certificate

Use the word at
`wiki/research/g0_cycles/shared_integer_values/adaptive_arity/evidence/assets/word.json`,
with its retained order and K=15601,E=24727. This is the fixture of
L2185, used here only as a specified construction test. Write
Q=2^24727, P=3^15601, D=Q-P and N=D y_0. The full-lap unit
numerator N is an integer, obtained by the row recurrence.

Take the eight actual occurrences

```text
x = -y_2-y_4+y_5-y_(K+1)+y_(K+10)+y_(K+11)+y_(K+16)-y_(K+22).
5683427841/10^10 < x < 5683427842/10^10 < 1.
```

Folding all occurrences to their first lap yields

```text
2^27 x = 2535 y_0 - 98429609.
```

Its forcing is negative. The five terms placed on the later lap have
original slope numerator U_L=132123111 and original forcing numerator
-134081193, both in denominator 2^27. Applying L2480 gives

```text
2^(24727+27) x = (2535Q-132123111D)y_0
                 +(-98429609Q+132123111N).
```

Both coefficients are strictly positive; their bit lengths are 24735
and 24754. The exact replay checks the signs, both identities, and the
rational enclosure. Thus the same positive value becomes an actual cone
comparison through selective closure, with four positive and four negative
occurrences. No unrestricted coefficient representation is used.

L2187 already rejects this long word in its large-denominator branch.
This certificate tests the construction; it is not a new nonintegrality
result for that source and does not settle the small-denominator supplier.
