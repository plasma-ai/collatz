---
name: theory/g0_cycles/L2499_literal_height_norm_monotonicity/_refutation
desc: >-
  Argument and scope for L2499.
tags: []
sources: []
created: 2026-10-27T15:00:00Z
updated: 2026-10-27T15:00:00Z
---

# theory/g0_cycles/L2499_literal_height_norm_monotonicity/_refutation

***

Use the [[research/g0_cycles/shared_integer_values/balanced_returns/examples|seventeen-state return]] with

```text
e=(2,2,4,1,2,1,2,2,1,1,1,1,3,1,1,1,1),
u=(81,57,41,60,46,70,54,41,63,49,75,57,43,64,48,72,54),
e'=(1,1,1,1,1,2,1,1,2,1,2,3,2,1,1,1,5).
```

Both words have K=17, E=27 and D=5077565. Their ranges are
[347/5,3397/5] and [187/5,2773/5], respectively. The retained
balanced forcing identity and complete legal schedule realize u.
The neutral norm cores are

```text
14259563432743669  ->  24027790839654853459.
```

They are recomputed by two resultant implementations. Both true
divisors equal 1015513=71*14303, including all prime powers. This
refutes norm monotonicity under maximum descent. It does not refute
all estimates depending on the full ordered list of source heights.
