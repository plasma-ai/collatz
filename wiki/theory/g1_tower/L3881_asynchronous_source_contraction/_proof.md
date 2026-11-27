---
name: theory/g1_tower/L3881_asynchronous_source_contraction/_proof
desc: An explicit congruence family has a smaller positive source joining its future at a different clock, outside the original-source predecessor class.
tags: []
sources: []
created: 2026-10-27T14:40:00Z
updated: 2026-10-27T14:40:00Z
---

# theory/g1_tower/L3881_asynchronous_source_contraction/_proof

***

For y=x+1, a parity word w of length t and odd count s has the row

```text
2^t y_t=3^s Y+C(w),       Y=x_0+1.
```

Start C at zero. An odd letter multiplies C by three; an even letter at
position j, starting at zero, adds `2^j`. Direct application gives

| Source | Word | Length | Odd count | C(w) | Endpoint |
| --- | --- | --- | --- | --- | --- |
| 159 | 111110111110 | 12 | 10 | 9824 | 2308 |
| 27 | 1101111101011011101111010011101101111110011110 | 46 | 33 | 6827734442671532 | 2308 |

These complete words and integer inputs are retained for exact replay.
They can also be checked directly from the displayed recurrence. If two
integer sources differ by a multiple of 2^t, their first t parities
agree: while the words agree, after j steps their difference is
`3^(odd count)*(source difference)/2^j`, even for j<t.
Both source increments in the statement are divisible by their full
word moduli. Hence the same words remain actual words of n_R and u_R.
Their endpoint increments are respectively

```text
(3^10/2^12)*(2^12*3^23 R)=3^33 R,
(3^33/2^46)*(2^46 R)=3^33 R.
```

This proves the two endpoint formulas for every R>=0. Positivity is
immediate. Their difference is

```text
n_R-u_R=132+2^12*(3^23-2^34)R>0,
3^23=94143178827>17179869184=2^34.
```

Finally n_R is divisible by three. An integer multiple of three has
no odd predecessor under T, since `(2n_R-1)/3` is nonintegral. Its
only positive predecessor is 2n_R, also divisible by three. Induction
shows that all its positive predecessors are exactly `2^k n_R`.
None is u_R<n_R, proving the last assertion.

The complete affine source relation in y-coordinates is

```text
Y'=(2^34/3^23)Y-112770062284/94143178827.
```

Its denominator and constant are retained; the congruence family pays
their integrality. The family has fixed initial depths five and five.
No infinite H1 word or cofinal original-source selection follows from it.
