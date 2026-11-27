---
name: theory/g2_divergence/L4326_formal_h2_tail_interval/_proof
title: An interval of real tails at bounded-depth formal pd times — proof
desc: |
  An interval of real tails at bounded-depth formal pd times.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# An interval of real tails at bounded-depth formal pd times — proof

***

For a formal tail b_t,b_(t+1),... with b=1 at a multiplier branch, define

    S_t=sum_(u>=t,b_u=1) 2^(u-t)/3^(O_(u+1)-O_t).

For the actual shortcut x coordinate the branch recurrences, when the
real sum converges, give

    S_(t+1)=(3S_t-1)/2 for b_t=1,
    S_(t+1)=S_t/2 for b_t=0,
    x_t+S_t=(3^O_t/2^t)(x_0+S_0).                 (1)

These identities are valid. They do not restrict fractional parts by
themselves.

Consider every infinite concatenation of A=110 and B=1110. All block
starts are globally pd at depths two or three: depth never exceeds three,
the first steps decrease the initial depth, and at distance at least two
from a depth-two start the maximum possible score is already smaller.
Every block expands the homogeneous multiplier, at least by 9/8, so
the real series converges uniformly. Its backward block maps are

    f_A(s)=(5+8s)/9,
    f_B(s)=(19+16s)/27.

Let I=[19/11,5]. Exactly,

    f_A(I)=[23/11,5],
    f_B(I)=[19/11,11/3],
    f_A(I) union f_B(I)=I.                         (2)

Both maps contract, at most by 8/9. By iteratively choosing an inverse
branch that stays in I, every value of I has an infinite block address.
Thus the allowed real values at shallow pd starts fill I and their
fractional parts fill the whole circle.

The "all sufficiently late" version does not rescue a fixed proper
closed fractional window on this formal class. Take a binary selector
containing every finite binary word cofinally, for example concatenating
all words of each length in succession. Its block tail sums visit a
dense subset of I cofinally: a common address of length m fixes the sum
to an interval of diameter at most (8/9)^m diam(I). It still has cofinal
bounded-depth pd starts and positive homogeneous drift.

A completely arbitrary measurable range would need a separate precise
formulation: a single countable orbit is itself null, so a measure-only
claim without a fixed allowed set is not a useful constraint. The above
argument refutes the natural fixed closed-window consequence of pd alone.

The shared exact evidence computes 80-block addresses for 33 exact targets 2+j/32 and
checks the finite sum plus its exact tail term. It is not a numerical
claim that those formal tapes are positive integer orbits. Nor is a
real value identified with its two-adic completion.
