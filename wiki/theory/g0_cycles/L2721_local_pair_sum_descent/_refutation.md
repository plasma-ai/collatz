---
name: theory/g0_cycles/L2721_local_pair_sum_descent/_refutation
desc: "Two literal unit paths can cross above an ordinary source sum after starting strictly below it."
tags: []
sources: []
created: 2026-10-28T06:56:07Z
updated: 2026-10-28T06:56:07Z
---

# theory/g0_cycles/L2721_local_pair_sum_descent/_refutation

***

Take alpha=2, H=3, Hprime=2, and the exact edges

```text
P:121 -> 91,  Q:24 -> 20,
R: 56 -> 44,  W:88 -> 68.
```

All four satisfy 4*Y=3*X+2^v2(X). The physical source edges are
121->91 with exponent two and 3->5 with exponent one. The competing
physical edges are 7->11 and 11->17, each with exponent one. Their
normalized heights are three then two. Every physical value exceeds one.
Neither competing value coincides with either source value at either end;
all lie strictly inside S=145 and Sprime=111. But

```text
R+W=144<145,   Rprime+Wprime=112>111.
```

Writing Z=S-R-W gives Z=1 and Zprime=-1. The exact forcing defect is
1+2^3-2^3-2^3=-7, consistently with 4*Zprime-3*Z=-7.
Thus a local nonnegative pair deficit is not an invariant, even at unit
forcing and with ordinary local S and U. A signed periodic repair remains
possible. These are local paths, not a closed primitive even-even source.
