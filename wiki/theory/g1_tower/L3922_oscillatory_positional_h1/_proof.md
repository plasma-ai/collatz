---
name: theory/g1_tower/L3922_oscillatory_positional_h1/_proof
desc: Proof and scope of L3922.
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g1_tower/L3922_oscillatory_positional_h1/_proof

***

## Suffix maxima and positional H1

Since d_j>=j+3, c_j>=j(j+7)/2. For j>=8 this implies
j+3<=c_j/5, and the other possible choice floor(c_j/10) also
satisfies that bound. Hence d_j<=c_j/5 and the anchor score is
at most -7c_j/5. Inside a run the score decreases by five per
letter; at the following zero it is still smaller. Thus every
suffix maximum exists.

Fix V. At a position of remaining odd depth E<=V before the exit
e=c_j+d_j, the score is 5E-2e<=5V-2e. The next anchor, at e+1,
has score 3d_(j+1)-2e-2. Since d_(j+1) tends to infinity, this
is larger for all sufficiently late such positions. It is also
larger than the score -2e of the zero itself. Thus no sufficiently
late pd time has depth at most V, proving positional H1.

The number of zeros up to a time in the jth run is at most j+1,
whereas that time is at least c_j>=j(j+7)/2. The zero density
therefore tends to zero. The odd density tends to one, so
log_2(3^s_t/2^t)/t tends to log_2(3)-1>0.

## The two pd-anchor subsequences

Take j through powers of two. For sufficiently large j the floor
choice is active, and there is no other power of two between j and2j.
Summing the ordinary depths in between gives

```text
c_(2j) = (11/10)c_j + (3/2)j^2 + O(j).
```

Writing a_j=c_j/j^2 along these indices gives
a_(2j)=(11/40)a_j+3/8+O(1/j). Since 11/40<1, the standard
geometric iteration yields a_j->(3/8)/(1-11/40)=15/29.
In particular c_(2j)/c_j->4. Therefore

```text
d_j/c_j -> 1/10,
c_(j+1)/c_j -> 11/10,
d_(j+1)/c_(j+1) -> 0.
```

The spike and first following small-anchor scores are respectively
-(17/10)c_j+o(c_j) and -(11/5)c_j+o(c_j). The intervening
non-spike anchor scores strictly decrease: when consecutive depths
are k+3 and k+4, the score difference is -2k-5.
Every anchor from2j onward has score at most -7c_(2j)/5,
which is -(28/5)c_j+o(c_j), below both selected scores.
The within-run decreases and the zero comparison from the first
section then show that both selected anchors are pd for large j.

All non-spike depth/clock ratios tend to zero; every spike ratio
is at most1/10 once its floor is active. The selected pd-anchor
stream therefore has liminf zero and limsup exactly1/10.

## Scope and evidence

The conclusion refutes a purely positional claim that tending pd
depths force either a positive lower depth/clock ratio or depth=o(clock)
at every pd anchor. Additional arithmetic could exclude an ordinary
realizer; none is supplied by this construction. Native signed or
quinary integer cycles are not being modeled as realizers, and no
positive-integer descent is inferred.

The shared
[[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/occupied_source/evidence/_index|exact evidence]]
checks pd spike anchors32,64,128 and following anchors33,65,129.
Its future bound -7c/5 certifies the uncomputed suffix, rather than
equating a truncated suffix maximum with an infinite one.
The arbitrary-index assertions follow from the argument above.
