---
name: theory/models_computation/recursive_capture/L5855_eight_cycle_inverse_cost/_proof
desc: "Exact argument and scope for L5855."
tags: []
sources: []
created: 2026-10-28T04:44:00Z
updated: 2026-10-28T04:44:00Z
---

# theory/models_computation/recursive_capture/L5855_eight_cycle_inverse_cost/_proof

***

The deterministic forward cycle is
8,12,18,27,20,30,45,11,8. Reversing it gives UPVVUVVV.
It has e=11 and f=7. Write d=7e-11f; the increments along P,U,V are
14,3,-4 respectively.

Every integer reached by a literal inverse word from 8 is in its native
forward basin. All integers below 8, and 9,13,14, are excluded by their
explicit completed forward trajectories. No unknown native orbit is assigned
to any basin. Define F(y)=y^4 except at the following entries:

| y | 8 | 11 | 45 | 30 | 20 | 27 | 18 | 12 | 15 | 10 | 41 | 55 | 61 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| j with F(y)=8^4(3/2)^j | 0 | 3 | 17 | 13 | 9 | 12 | 8 | 4 | 6 | 2 | 16 | 19 | 20 |

Each entry satisfies 8^4<=F(y)<=y^4, with F(y)=8^4 only at y=8.
For an unmodified source y>=16, the U comparison obeys

\[
 \left(\frac{4y+1}{3y}\right)^4(2/3)^3
 \leq(65/48)^4(2/3)^3
 =17850625/17915904<1.
\]

For P at every y>=8,

\[
 \left(\frac{4y+1}{y}\right)^4(2/3)^{14}
 \leq(33/8)^4(2/3)^{14}=58564/59049<1.
\]

The V comparison is equality for fourth powers. Replacing a destination's
fourth power by its smaller table value only improves these bounds.
Every remaining possible source below 16 is in the table; the unlisted
small U source 14 is excluded by its completed forward orbit. The table
has 23 outgoing edges, each satisfying by exact rational substitution

\[
 F(y_{\rm next})(2/3)^{\Delta d}\leq F(y).
\]

The evidence checks all 23 entries and the excluded trajectories. These
finite substitutions and the two uniform inequalities cover every edge;
the additional scan through y=10000 is only diagnostic.

After a finite inverse word,
F(y_end)(2/3)^d<=8^4. Since F(y_end)>=8^4, necessarily d>=0.
If d=0 then F(y_end)=8^4 and y_end=8. Reversing the word follows the
deterministic forward cycle, so it is a power of UPVVUVVV. Conversely
every such power has d=0. This proves the equality classification too.

The y coordinate is the native negative companion, not a replacement for
the positive original. The potential cannot omit offsets when transferred
to an actual positive endpoint comparison. It asserts nothing about other
native basins or unknown cycles.
