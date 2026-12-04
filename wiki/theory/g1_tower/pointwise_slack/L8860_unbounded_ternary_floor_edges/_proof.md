---
name: theory/g1_tower/pointwise_slack/L8860_unbounded_ternary_floor_edges/_proof
desc: |
  Every dyadic clock admits a source-one toll-seven floor edge when the ternary exponent is unrestricted.
tags: []
sources: []
created: 2026-10-28T12:48:46Z
updated: 2026-10-28T12:48:46Z
---

# theory/g1_tower/pointwise_slack/L8860_unbounded_ternary_floor_edges/_proof

***

For j>=0, repeated squaring gives

```text
v2(9^(2^j)-1)=j+3.
```

The base case is 9-1=8. If x=1+2^u v with u>=3 and v odd, then
x^2-1=2^(u+1)v(1+2^(u-1)v), whose last factor is odd. Therefore
9 has order 2^(K-2) modulo 2^(K+1). Its powers are all 1 modulo eight,
and there are exactly 2^(K-2) such residues, so they exhaust that subgroup.

The target 2^K-7 is 1 modulo eight. Choose e with
9^e=2^K-7 modulo 2^(K+1), and set D=2e. Adding arbitrary multiples
of 2^(K-1) preserves this congruence and makes D>=h. It follows that
3^D+7=2^K modulo 2^(K+1), so n is a positive odd integer. Reducing
2^K n=3^D+7 modulo three proves that n is prime to three. The source
one and toll seven are positive units as well.

The floor holds for K=3 by the exact integer comparison
7^1000<2^2853, retained in the checker, and therefore for every K>=3.

The source and K are fixed while D ranges in a progression; these are
one-edge paths, not a single bounded-envelope infinite path. Their enormous
terminal heights are retained. For X=3^D+7, log2 X>D log2 3, so the
terminal slack in FSS absorbs the surplus for sufficiently large D.
This result does not refute FSS or L3797.
