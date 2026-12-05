---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/run_prefix_normalization/word_scope_controls
title: Variable depths and bounded-depth bursts in TENDING words
desc: |
  Exact DIV*/TENDING constructions have no depth plateaus, or have
  arbitrarily long bursts of depth six between deep pd anchors.
  They fence off an all-runs depth inference in the variable-depth
  approximation program; no integer realization is asserted.
tags: []
sources: []
created: 2026-10-20T00:00:00Z
updated: 2026-12-05T03:44:34Z
---

# Variable depths and bounded-depth bursts in TENDING words

These are author-recorded word constructions by Plasma AI.
They test the domain of the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/run_prefix_normalization/_index|variable-depth
certificate]]. They are not positive integer orbits or
counterexamples to L527.

Use alpha=log_2(3), with `3/2<alpha<8/5`, and the
literal maximal blocks `1^(d_j)0^(g_j)`. The anchor
score at position r_j is `3d_j-2r_j`; a point inside
its one-run has score decreasing by five each step.
The positional clearance and pd conventions are
those of [[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]],
at tier 0. The use here is the exact score definition
and clearance calculation on words, not its
positive-orbit recurrence theorem. DIV* has the
[[theory/g1_tower/L601_tape_infinitude_form/_index|L601]]
definition, at author tier 0.

## 1. No equal-depth plateaus

For every j>=0 take d_j=j+16 and, independently,

```text
a_j=floor(alpha d_j)-2+b_j,   b_j in {0,1},
g_j=a_j-d_j.
```

The gaps are positive. The inverse block multiplier
q_j=2^(a_j)/3^(d_j) belongs to (1/8,1/2).
The forward affine map of a positive value is

```text
x_next=(x+1-(2/3)^(d_j))/q_j>2x.
```

During the one-run the value increases; during the
following zeros it decreases to the next start,
which still exceeds twice the previous start.
Thus the word-prescribed positive affine orbit
tends to infinity at every position: DIV* holds.

Successive anchor scores differ by `3-2a_j<0`.
Hence every anchor is pd, and the largest future
anchor score after its exit is the next anchor's.
The exit clearance is

```text
Q_j=3(d_j+1)-2g_j
    >=(5-2alpha)d_j+5 -> infinity.
```

At depth a inside the run, pd is equivalent to
5a>=Q_j. Its minimum pd depth is ceil(Q_j/5);
the zero segment has no pd point, since the next
anchor has positive clearance. This proves the
literal TENDING quantifier. No two consecutive
depths are equal. This particular family is already
within L824's linear-depth exclusion; its role
here is only to test a plateau-based extension.

## 2. Long bursts of depth six

For each integer D>=16, in increasing order, put
one large block of depth D with

```text
g_D=floor((alpha-1)D)-2+b_D,  b_D in {0,1},
```

followed by h_D=floor(D/10) copies of the small
block `1^6 0`. The next large block has depth D+1.
All gaps are positive. Both large and small
inverse block multipliers are below 1/2; for the
small block this is `2^7/3^6<1/2`. The same
positive affine-orbit argument proves DIV*.

The next large anchor's score minus the current
large anchor's score is

```text
3-2(D+g_D+7h_D)<0.                                 (1)
```

All intervening small anchors have score below
the current large anchor. Among the small anchors
the first has the largest score. The next large
anchor exceeds even that first small score by

```text
3D-15-14h_D>0.                                     (2)
```

Equations (1) and (2), repeated in every group,
show that the large anchors are exactly the pd
anchors. The next large anchor is the largest
future score after a large block's exit, giving

```text
Q_D=3(D+1)-2(g_D+7h_D)
    >=(18/5-2alpha)D+5
    >(2/5)D+5.                                    (3)
```

No small-run point is pd: its score is at most its
own anchor's, which (2) beats. No zero point is
pd either. In a large run the minimum pd depth
is ceil(Q_D/5), which tends to infinity by (3).
This proves TENDING at **all pd positions**, not
just at the selected anchors.

Yet the depths of the maximal one-runs do not
tend to infinity. They equal six in arbitrarily
long consecutive bursts. TENDING therefore
cannot justify a lower bound tending to infinity
on every run depth, or the neglect of all
bounded-depth runs in a long approximation.
The total small-run depth in a group is
`6 floor(D/10)`, a positive asymptotic fraction
of its large depth D.

## 3. Effect on the extension

An extension using a common large depth and a
negligible remainder at every run has not been
justified by the target's hypotheses. The second
construction disproves the underlying all-runs
depth premise. It does not refute adaptive
window selection, a grouping that prices the
small runs, or rational-realizer exclusion.

The exact successor is to preserve all blocks
in the run-prefix construction, then refine to
individual odd steps. Its contact matrix prices
the ordered zero gaps directly and assigns no
small relative error to the depth-six bursts.
The remaining affordable-window and evaluated-nonvanishing
obligations are stated on the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/run_prefix_normalization/odd_step_refinement|refinement
page]]. No claim that these constructions
defeat every such supplier is made.
