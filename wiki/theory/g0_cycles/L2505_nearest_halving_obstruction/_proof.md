---
name: theory/g0_cycles/L2505_nearest_halving_obstruction/_proof
desc: >-
  Argument and scope for L2505.
tags: []
sources: []
created: 2026-10-27T15:00:00Z
updated: 2026-10-27T15:00:00Z
---

# theory/g0_cycles/L2505_nearest_halving_obstruction/_proof

***

A literal value has odd numerator and denominator. Thus if
q_i>0, keeping x'_i=(x_i-s_i)/2 with odd denominator requires s_i
even, hence zero in this window. If q_i=0 it requires s_i=+/-1.

If both zero and positive q occur, take an edge from positive q_i
to q_(i+1)=0. The original positive label
epsilon_i+q_(i+1)-q_i forces epsilon_i=2 and q_i=1. Then

```text
f'_i=(2-4*s_(i+1))/2=1-2*s_(i+1),
```

which is -1 or three, neither a positive power of two.

If all q_i=0, each s_i is +/-1. Direct substitution in
f'_i=(1-2^epsilon_i*s_(i+1)+3*s_i)/2 gives the only allowed pairs:
for epsilon_i=1, (s_i,s_(i+1))=(1,1); for epsilon_i=2,
(1,-1) or (-1,-1). A cyclic transition from label two to label one
would require the shared correction to be both -1 and +1. Both
labels occur, so such a transition exists. This proves the exclusion
without a height assumption on the returned source.
