---
name: theory/g0_cycles/L2712_crossing_amplitude_descent/_refutation
desc: "Consecutive difference crossings can increase absolute U on positive ordinary local paired paths."
tags: []
sources: []
created: 2026-10-28T02:53:09Z
updated: 2026-10-28T02:53:09Z
---

# theory/g0_cycles/L2712_crossing_amplitude_descent/_refutation

***

Set H=7 and start the two ordinary paths at

```text
x_0=6766636969345927,    y_0=52864351323015.
```

Their exact exponent words, including the second crossing edge, are

```text
e=(1,1,2,5,1,1,1,2,1,3,1,1,1,2,3,2,1,1,3,8,1,8,2),
f=(1,1,2,5,1,1,1,2,1,3,1,1,1,2,3,2,1,1,3,1,1,1,2).
```

The height is 7 through phase 19, zero at phases 20 and 21,
and -7 at phases 22 and 23. The U values are

```text
(7,-53,-143,-139,-17,-89,-197,-359,-301,-515,-209,
 -377,-629,-1007,-787,-311,-265,-461,-755,-299,-4,-6,-9,25).
```

Thus the only two sign-crossing inputs are 0 and 22, and their
amplitudes are 7 and 9. The physical pairs at phases 22 and 23 are

```text
(188599569817,24140744936585),
(141449677363,18105558702439).
```

All intermediate values are positive odd integers; the evidence
recomputes every value and verifies each exact exponent. Including
the last edge matters: reaching U=-9 alone would not certify that
the next prescribed crossing is actually taken.

The sum reset at phase 22 is -13484992448818686. The paths do
not close into an ordinary source. Their zero block has word (1,1),
U:-4 -> -6 -> -9, and

```text
4*S_22=9*S_20+10,
S_20=21458439943626,    S_22=48281489873161.
```

The local U rank fails because the odd part can acquire a factor
3^r through a zero block. Retaining S repairs the corresponding
restricted physical-value estimate, as already proved by
[[theory/g0_cycles/L2106_integer_zero_height_return/_index|L2106]].
The counterexample does not refute that theorem or a compensation
argument using one globally closed ordinary source.
