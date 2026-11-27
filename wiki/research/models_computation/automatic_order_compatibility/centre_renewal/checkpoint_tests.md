---
name: research/models_computation/automatic_order_compatibility/centre_renewal/checkpoint_tests
title: "Expanding checkpoints and their exact repairs"
desc: "An expanding arithmetic progression exposes the unpaid incoming edge, and exact exit propagation repairs its first source without supplying a bounded global cover."
tags: []
sources: []
created: "2026-10-28T04:00:00Z"
updated: "2026-10-28T04:00:00Z"
---

# Expanding checkpoints and their exact repairs

***

Use the top maps and rank from
[[theory/models_computation/L7732_guarded_checkpoint_comparison/_index|the guarded checkpoint construction]].
For every integer $j\ge0$, set

\[
t=1967+2176j,\qquad
A=(64^3t-65)/17,\qquad C=(81^3t-65)/34.
\]

The congruence $81^3t\equiv575\pmod{2176}$, together with
$2176=17\cdot128$, makes these positive integers and gives
$C\equiv15\pmod{64}$. The cofactor $t$ is odd, so
$v_2(17A+65)=18$: exactly three $g$ moves are possible.
Their endpoint is $2C$, with exactly one halving before the next
enabled odd top. The full phase is expanding:

\[
C=(531441A+1029665)/524288>A.
\]

At $j=0$, the top path is

```text
30331599, 38388431, 48585359, 61490846, 30745423.
```

It corresponds to the nineteen native steps from 121326396 to
122981692 along $U^3E$, where $U=001111$. The rank values are

```text
(0,0), (30745423,3), (30745423,2), (30745423,1), (0,1).
```

The first $g$ edge is omitted, while the other two and the halving
are included. Assigning the original source the naive rank $(C,4)$
would repair that edge but break the incoming halving $2A\to A$,
whose source rank is $(A,1)$. Compatibility must therefore pay
incoming edges as well as the selected expanding phase.

The exact exit-basin repair really resolves this example. Its next
$g$ phase ends at a raw exit, so the remaining macro clocks of
$2A,A,g(A)$ are respectively six, five and four. The patch $R_2$
assigns first coordinate zero and those clocks, paying both affected
edges. This is a successful guarded repair rather than a failure
being moved to the incoming edge.

The general
[[theory/models_computation/L7733_bounded_exit_propagation_obstruction/_index|repeated-expansion construction]]
nevertheless defeats every fixed propagation depth. Its explicit
$H^j$ families have $j$ successive expanding phases and need
depth $j$ before the exit clock reaches the source. The same
families admit a compressed budget
$v_2(7153A+1029665)=19j+1$, which loses nineteen per complete
$H$. Thus repeating a finite exit search is insufficient, while
unbounded repeated-block compression passes this first test.

The remaining construction problem is to select compatible compressed
labels from each source and pay their changes, including all incoming
edges. A label language that retains the actual carries may evade the
[[theory/models_computation/L7731_height_charge_envelope_obstruction/_index|full-interval scalar envelope exclusion]].
Neither that language nor a globally well-founded renewal rule is
constructed here. The fixed-centre compression and partial checkpoint
rank are exact retained inputs to that problem.
