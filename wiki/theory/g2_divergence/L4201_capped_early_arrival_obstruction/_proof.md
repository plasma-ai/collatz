---
name: theory/g2_divergence/L4201_capped_early_arrival_obstruction/_proof
desc: Complete forward forests certify the early-arrival and true-pd assertions for 23547.
tags: []
sources: []
created: 2026-10-26T05:40:00Z
updated: 2026-10-26T05:40:20Z
---

# theory/g2_divergence/L4201_capped_early_arrival_obstruction/_proof

***

For the map and depth in
[[theory/g2_divergence/L4201_capped_early_arrival_obstruction/_index|L4201]],
direct integer replay gives the prefix through the first descent:

```text
23547,35321,52982,26491,39737,59606,29803,44705,67058,
33529,50294,25147,37721,56582,28291,42437,63656,31828,15914.
```

Every displayed value before the last is at least 23547. Follow the orbit
further until its first repeated value. It reaches the cycle 1,2 and every
value on the completed path has depth at most two. Determinism makes that
finite check a depth bound for the entire infinite future.

For each m=1,...,23546, separately follow its orbit until the first
repetition and take the union U of all visited values. Every one of these
paths completes; the largest number of distinct values on one path is 179.
The union has 37256 values and maximum 25071632. The evidence recomputes it
and checks that it is disjoint from the first eighteen displayed values.
Every future value after a repetition has already appeared on its path,
so this is exclusion at every horizon a, without an assumed stopping-time
bound or an appeal to the Collatz conjecture. The displayed last value
15914 is below n and hence is in U at horizon zero.

It remains to check the infinite-future pd conditions. Write
`s_k=3d(y_k)-2k`, and let t be the first index at which y_t=1.
For r>=0, the scores on its later cycle satisfy

```text
s_(t+2r)   = 3-2t-4r,
s_(t+2r+1) = -2t-4r-2.
```

Thus s_t dominates every later score. For k<t, the pd condition is
equivalent to s_k being the maximum of the finite suffix s_k,...,s_t.
Computing these suffix maxima gives exactly
`{0,1,3,4,6,7,9,11,12,14,15,16,17}` among k<18. This uses the entire
certified future through its terminal cycle; pd is not inferred from
the pre-descent prefix alone.

The executable checker performs these integer computations from their
stated inputs. It uses explicit checks that remain active under Python's
optimization flag, and rejects an unfinished orbit. This is an
author-recorded computer-assisted proof of the finite statement.
