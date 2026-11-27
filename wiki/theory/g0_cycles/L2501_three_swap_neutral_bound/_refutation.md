---
name: theory/g0_cycles/L2501_three_swap_neutral_bound/_refutation
desc: >-
  Argument and scope for L2501.
tags: []
sources: []
created: 2026-10-27T15:00:00Z
updated: 2026-10-27T15:00:00Z
---

# theory/g0_cycles/L2501_three_swap_neutral_bound/_refutation

***

Take K=17, E=27 and swap the pairs beginning at zero-based
positions 2, 9 and 15 in the balanced word. The result is

```text
(2,2,2,1,1,2,2,1,2,2,1,2,1,2,1,1,2).
```

It is primitive. Its minimum is 475044587/5077565>3, but the
neutral resultant core is 8885731>D=5077565. The checker constructs
the three swaps and recomputes the exact resultant. Thus sparse
deviation from the balanced word alone does not supply this bound.
