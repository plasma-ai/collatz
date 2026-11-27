---
name: theory/models_computation/source_elimination/L12884_moving_center_rank_failure/_proof
title: "Moving rational centers do not give a well-founded rank: proof"
desc: "A genuine terminating-head control defeats an unrestricted moving-center rational rank."
tags: []
sources: []
created: 2026-10-29T19:45:00Z
updated: 2026-10-29T19:45:00Z
---

# Moving rational centers do not give a well-founded rank: proof

***

For affine endpoints az+b and cz+d, a!=c, the center

```text
gamma=(c*b-a*d)/(c-a)
```

makes their affine preimages of gamma equal. Thus allowing any rational
center at every cut removes the preimage-equality condition algebraically.

For shortcut 5x+1, the native cycles are

```text
13 -> 33 -> 83 -> 208 -> 104 -> 52 -> 26 -> 13,
2 -> 1 -> 3 -> 8 -> 4 -> 2.
```

The smaller original 3 takes OEE to 2 and one further E to 1. On the
stated affine family, after k complete cycles the derivatives with respect
to u are

```text
a=(125/128)^k, c=(1/12)*(25/32)^k,
c/a=(1/12)*(4/5)^k.
```

At u=12 the endpoints remain 13 and 2. Equality of their preimages of
gamma gives (13-gamma)/a=(2-gamma)/c, hence

```text
13-gamma=11/(1-(1/12)*(4/5)^k),
2-gamma=(13-gamma)-11>0.
```

The first expression strictly decreases from 12 to the unattained limit
11. Every displayed finite word is native on these ordinary originals;
the source's cycle is disjoint from the paid path and has minimum 13.
The false rank therefore survives a genuine finite certificate for the
paid head. It is not a defect caused only by a formal rational orbit.

A sound replacement must retain an actual integer source rank or prove
well-foundedness of another arithmetic rank across changes of center.
The claim leaves such constrained recentering open. It refutes only the
inference from arbitrary positive rational displacement decrease to
termination. No conclusion about a 3x+1 counterexample follows.
