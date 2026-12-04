---
name: theory/models_computation/source_elimination/L10008_one_child_capture/_refutation
desc: "Both children of an unmerged native positive-original prefix can merge; their union is a guarded affordable payment at clock 19."
tags: []
sources: []
created: "2026-10-28T15:30:00Z"
updated: 2026-10-28T15:45:36Z
---

# theory/models_computation/source_elimination/L10008_one_child_capture/_refutation

***

Use A=121033243190+125524238436*j and
N=181549864782+188286357654*j, with the unchanged L5511 original rank
R>2^(N-1). Put D_0={0} and D_(t+1)=(D_t+2^t) union 3D_t.
The formal merger criterion is c_t+2^t in D_t.

The prefix W=OOOOEEEEEOEOEOOOOE has length 18 and K_18=541823,
which is absent from the complete D_18. It therefore has no earlier
merger either, since a native merger persists. Both children merge:

| Source word | Native donor word | Offset d | Common constant | Original guard |
| --- | --- | --- | --- | --- |
| W E | EEEOEEOOEOOEEEEEEEO | 4 | 279679 | j=17096 mod 32768 |
| W O | EEEEEOOOOEOEEOOOOEE | 2 | 1101181 | j=712 mod 32768 |

The common union guard is j=712 modulo 16384. The exact parity-cylinder
and constant computations are independently recomputed by the
[[research/models_computation/recursive_source_guards/changing_centers/continuation/evidence/_index|shared evidence]].
In both leaves 1<=A+d<N-1 holds throughout the guard, since it holds at
its least nonnegative j and DN>DA. The donor head 2^(A+d)-1 has rank
2^(A+d)<R. This is a positive-original, originally priced refutation,
not a choice of the actual source's future bit.

## Valid repair

Define W_t^0=D_t and

    W_t^(h+1)=D_t union {K: K+2^t and 3K both belong to W_(t+1)^h}.

Induction on h shows that membership guarantees a formal merger within
h steps on every native continuation. Each leaf still needs its own
positive integral donor and original price. This prefix is a depth-one
trap outside D_18. The operation is a case split on the already prescribed
integer, not a steering rule. It supplies the displayed guard, not a
universal trap-depth bound.
