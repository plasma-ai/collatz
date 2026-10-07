---
name: research/spine_potential/schema_v1_impossibility_l27/doors/unbounded_statistic_gauges
desc: |
  The open front past L27: potentials the theorem does not kill --
  gauges pricing unbounded trailing-ones statistics (theta^{t(n)}),
  parametric obligation families, history-dependent windows. Open.
tags: []
sources: []
status: open
created: 2026-07-23T12:35:00Z
updated: 2026-10-07T21:04:28Z
---

# research/spine_potential/schema_v1_impossibility_l27/doors/unbounded_statistic_gauges

[[research/spine_potential/schema_v1_impossibility_l27/doors/_index|..]]

***

**The approach.** L27's scope line is exact: the theorem kills
bounded-depth gauges and nothing else. What survives, by the theorem's
own audit self-check, is everything that prices unbounded statistics --
and the search-redirect remark on [_proof.md](../../../../../theory/spine_potential/L27_schema_v1_impossibility/_proof.md) shows the
minimal survivor concretely. Take Phi(n) = n * theta^{t(n)} with
theta > 3/(2q): every v = 1 block (the blocks that defeat schema v1)
then CONTRACTS Phi by a factor < q above an explicit rational threshold,
because the trailing-ones count drops by exactly one per block (D2) and
the theta-discount outpaces the (3/2) size growth. The all-ones wall
becomes an all-ones ramp.

The open front is the v >= 2 blocks: their size factor
3/2^v is already < 1, but they can land on a target with LARGE t,
recharging theta^t by an unbounded factor. The obligation family a
successor schema must discharge is exactly: which classes feed large-t
targets, at what density-of-occurrence along a single orbit -- a
parametric (t-indexed) family of finite checks, not a flat finite list;
by part (ii), no flat finite schema can work. Also genuinely surviving:
history-dependent window selection (the straddle remark of
[[theory/spine_potential/L28_excursion_obstruction_105/_index|L28]] exhibits
a window rule that schema v1 cannot express), lexicographic potentials
beyond discretized size, and non-size-anchored potentials. Nothing here
contradicts L27; this door is where the positive program resumes.

**Machine leg.** L27's `evidence/main.py` (leg 9, search redirect)
verifies the concrete survivor claim: for theta = 2 and q = 9/10, so
theta > 3/(2q), the v = 1 block contraction factor is < q for all sampled
n above the exact threshold where 1 + 1/(3n) < 2 q theta / 3, in exact
rational arithmetic. The v >= 2 recharge phenomenon is real (a v >= 2
block landing on a target with t >= 4 is exhibited), which is why the
door is open, not closed.
