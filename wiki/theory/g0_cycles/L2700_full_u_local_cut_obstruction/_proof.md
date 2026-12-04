---
name: theory/g0_cycles/L2700_full_u_local_cut_obstruction/_proof
desc: "All physical phases, signed coordinates, antipodal cores and a shorter changed-forcing target for the denominator-233 witness."
tags: []
sources: []
created: 2026-10-27T21:55:03Z
updated: 2026-10-27T21:55:03Z
---

# theory/g0_cycles/L2700_full_u_local_cut_obstruction/_proof

***

At forcing 233 the complete phase sequence is

```text
727,1207,1927,3007,4627,7057,5351,8143,
12331,18613,7009,5315,8089,6125,1163,1861.
```

For every consecutive pair, including the return, 3X_i+233 equals
2^e_i X_(i+1), and X_(i+1) is odd. These are therefore exact valuations.
The phases are positive and distinct, so the word is primitive. Divide
by 233 to obtain the unit source. Its half totals are (8,13), with
D=1631=7*233 and M=14753. Its minimum is 727/233>1.

Writing h_i as the next eight exponent sum minus thirteen, and
U_i=2^max(-h_i,0)x_i-2^max(h_i,0)x_(i+8), direct calculation gives

```text
h=(-4,-4,-2,-1,-1,0,2,2),
U=(-3,3,3,3,5,4,3,3)
```

in the first half. The second half is their negative. Thus all of U is
integral and its absolute minimum is three. The absolute height changes.

For i=0,...,7, the absolute differences x_(i+8)-x_i divided by their
exact powers of two, and then additionally by their powers of three, are

| i | Dyadic quotient | Quotient after also removing powers of three |
| --- | --- | --- |
| 0 | 2901/233 | 967/233 |
| 1 | 8703/233 | 967/233 |
| 2 | 2541/233 | 847/233 |
| 3 | 577/233 | 577/233 |
| 4 | 1731/233 | 577/233 |
| 5 | 1 | 1 |
| 6 | 1047/233 | 349/233 |
| 7 | 3141/233 | 349/233 |

Every entry is at least one. On the unrelated pair 0,1, the initial
common context is four ones, followed by unequal exponents with minimum
one. The difference is 480/233, with exact dyadic valuation five, giving
15/233. Multiplication by the actual forcing makes this quotient the
ordinary integer fifteen.

Finally the normalized literal target at forcing 233 has

```text
q=(0,0,1,0,0,0,0,0),
v=(1,4,1,1,2,2,1,1),
R=(4987,7597,2878,2275,3529,2705,2087,3247,4987).
```

The recurrence is 2^alpha_i R_(i+1)=3R_i+233*2^q_i, every q_i is the
exact valuation of R_i, 0<R_i<233*S_i, and q lies in the source height
strip. Dividing by 2^q_i gives positive ordinary odd phases, the indicated
physical exponents, and exact closure. The cycle is nonfixed and its
primitive period is at most eight, below the source period sixteen.
This certifies the claimed lack of global leastness at changed forcing.
