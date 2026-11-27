---
name: theory/models_computation/L7747_guarded_cycle_lower_bound/_proof
title: "A finite lower bound for a selected subsystem cycle: proof"
desc: "A finite source exclusion and a necessary exact integer inequality bound a hypothetical cycle."
tags: []
sources: []
created: "2026-10-28T09:30:00Z"
updated: "2026-10-28T09:30:00Z"
---

# A finite lower bound for a selected subsystem cycle: proof

***

Every cycle minimum is an enabled odd g source; an even minimum would
immediately halve to a smaller value. Replaying all 32768 such sources
below L=2^21 finds an exit, with at most four g moves. Thus every top
of a hypothetical cycle is at least L.

If it has G g moves and H halvings, M=6G+H, then positive carry gives
2^M>81^G. Multiplying the exact step ratios gives

    2^M <= (81+65/L)^G.

For fixed G the smallest possible M is bit_length(81^G). Testing the
integer inequality

    2^M L^G <= (81L+65)^G

fails for every G=1,...,1738. The first permitted pair is G=1739,
H=591, M=11025. These are necessary bounds, not a candidate cycle.
The proof uses integer powers only, with no floating-point continued
fraction or imported cycle theorem. It leaves the unbounded cycle case open.


The exact replay is `hull_compatibility/evidence/util/probe.py`, function
`cycle_bound`, relative to the research home. The least admissible native
clock for larger G cannot decrease, so the first allowed G also yields the
stated global necessary lower bound on the clock. No value of H is thereby
forced for all larger G.
