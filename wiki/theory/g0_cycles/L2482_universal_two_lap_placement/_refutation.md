---
name: theory/g0_cycles/L2482_universal_two_lap_placement/_refutation
desc: >-
  Exhausting 24 placements at each of four rotations refutes universal
  two-lap placement, while a literal three-lap comparison repairs it.
tags: []
sources: []
created: 2026-10-27T09:00:21Z
updated: 2026-10-27T09:00:21Z
---

# theory/g0_cycles/L2482_universal_two_lap_placement/_refutation

The four distinct values (65,121,205,331)/47 satisfy the literal
closed word (1,1,1,4). All exceed one. For c=(0,-1,-1,1),
x=(-121-205+331)/47=5/47>0.

Put Q=128,P=81. At any rotation, write its rotated coefficients as
c_j, rotated exponents as e_j, and S_j=sum_(h<j)e_h. Set
u_j=3^j 2^(7-S_j). If the coefficient at phase j on the first
lap is d_j, the second lap must carry c_j-d_j. Exactly the choices

```text
d_j in {-1,0,1},       c_j-d_j in {-1,0,1}
```

are permitted. There are three choices at the zero coordinate and two
at each of the other three coordinates, hence 24 per rotation. This
allows a cancelling pair at the zero coordinate; no placement is omitted.

By the [[theory/g0_cycles/L2480_selective_lap_cone/_index|transport identity]],
the slope numerator in common denominator Q^2 is

```text
A_num = sum_j u_j [Q d_j + P(c_j-d_j)].
```

For a positive slope, nonnegative forcing would require
A_num n_i<=Q^2*5=81920, where n_i is the anchor numerator.
Complete evaluation of the displayed finite choices gives:

| Rotation | Anchor numerator | Minimum positive A_num | Product |
| ---: | ---: | ---: | ---: |
| 0 | 65 | 1376 | 89440 |
| 1 | 121 | 1920 | 232320 |
| 2 | 205 | 810 | 166050 |
| 3 | 331 | 258 | 85398 |

Every product is greater than 81920. Thus all 96 placements fail the
cone condition. The evidence enumerates these exact domains and checks
the minima, rather than trusting the table.

## A repair, and the surviving quantifier

On three laps from phase zero, take the eleven occurrence coefficients

```text
(-1,-1,0,1, 0,-1,0,0, 1,1,-1).
```

They fold to c and satisfy

```text
2^16 x = 1697 y_0 + 4625,        x=5/47.
```

This repairs the supplied comparison with positive coefficients in its
affine equation. The source also has the different two-lap comparison
y_0-y_1+y_4=9/47, with 2^7 x=17y_0+1. Hence no counterexample
to existence of some two-lap comparison follows.

Even rotation alone fails on the smaller word (1,1,3): its values are
(19,31,49)/5 and c=(1,1,-1) gives x=1/5. The three slopes
in denominator 32 are (8,2,-2). None satisfies 0<A_i y_i<=x.
Selective placement repairs it as y_0-y_2+y_4, with 64x=y_0+9.
Both failures concern a supplied comparison, not the target cycle claim.
