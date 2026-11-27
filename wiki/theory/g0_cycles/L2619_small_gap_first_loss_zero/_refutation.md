---
name: theory/g0_cycles/L2619_small_gap_first_loss_zero/_refutation
desc: A small maximum rank gap and static unit restrictions do not force the first dyadic loss to be terminal zero.
tags: []
sources: []
created: 2026-10-28T02:23:43Z
updated: 2026-10-28T02:23:43Z
---

# theory/g0_cycles/L2619_small_gap_first_loss_zero/_refutation

***

## The counterexample and its missing row

Use [[theory/g0_cycles/L2607_cyclic_interval_loss_scale/_index|L2607's cyclic-interval predicate, CUT and HEIGHT]].
Take

    a=(50,25,24,25,24,25,24,25,24,25,48),   S=319,
    x=(103,155,205,257,307,359,409,461,511,563,661).

The evidence checks every displayed hypothesis. In particular 103 has
literal odd successor 155 and 6*max(a)=300<=319. The least terminal
zero scale is d_z=128. Direct exact quotient dependence gives

| d | 1 | 2 | 4 | 8 | 16 | 32 | 64 | 128 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| State | strict | strict | central | strict | strict | strict | strict | zero |

The central residue sum at d=4 is seven, below eight. The source is not
a literal closed matching: 155 maps to 233, which is absent. This
refutes the static supplier, not a statement about an actual unit cycle.

## The valid last-transition statement

For arbitrary nonnegative integral a with S>0, let d_z be as above,
and suppose d_z>=2. Put delta=d_z/2. Then 3delta<=S<6delta.
The total interval fixes the only possible quotient ratio at delta.
Writing the criteria in terms of d_z, dependence is equivalent to:

- if S<2d_z, no cyclic interval sum lies in [d_z,3d_z/2) or [2d_z,3d_z);
- if S>=2d_z, no cyclic interval sum lies in [d_z,2d_z).

Indeed the total pair of floor quotients has ratio one in the first
case and two in the second. Checking the pairs floor(x/d_z) and
floor(x/(3d_z/2)) for 0<=x<=S gives exactly these forbidden intervals.
If max(a)<=S/6, a prefix first reaching d_z overshoots by at most
S/6<d_z/2 in the first case and <d_z in the second. It falls into
a forbidden interval. Thus the immediate predecessor is strict.

This last-transition characterization is checked on 2766 small vectors.
It says nothing about an earlier central loss, as the counterexample
demonstrates. Restoring a first-loss conclusion requires additional use
of the full unit matching; gap size and these static inequalities do
not supply it.
