---
name: theory/models_computation/L9687_global_peak_pq_descent
title: "L9687: global peak descent for P/Q covers"
desc: "An expanding cut map gives strict whole-height descent for every cyclic P/Q cover, although individual Q blocks increase their charge."
tags: []
sources: []
id: L9687
statement: "Let P=(1,1,1,1,4), Q=(1,1,2,2,1,2,2), W=(1,2,1,3,1), and G=(1,2,3,1,2,1,1). Every positive ordinary cycle whose exponent word has a cyclic P/Q cover has a positive ordinary nonterminal target cycle obtained by replacing each cut u by 2u-3 and P,Q by W,G. The total odd-step count n and exponent sum E are preserved. If U is the greatest source cut, the source and target whole maxima are (243U+211)/16 and (81U-79)/8, respectively, so descent is strict. Every positive mixed rational P/Q cycle has the same affine identities and height formulas, with all cuts greater than 211/13. Pure P has nonintegral fixed cut 211/13 and pure Q has no positive fixed point. No universal source coverage is asserted."
status: proved
tier: 0
depends_on: []
created: 2026-10-28T06:46:00Z
updated: 2026-10-28T07:19:04Z
---

# L9687: global peak descent for P/Q covers

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9687_global_peak_pq_descent/_proof|_proof]]: Affine block identities, the largest-cut argument, complete charges and ordinary native realization.

***

The expanding cut $u\mapsto2u-3$ can lower the whole maximum because the
source P peak dominates every target production. Local Q-to-G charges
increase. The [[theory/models_computation/L9687_global_peak_pq_descent/_proof|proof accounts for all intermediate productions]].

**Standing.** Author-recorded tier 0, with no independent or formal
verification. This excludes a P/Q cover from a globally least-height
hypothetical ordinary countercycle; it does not exclude every cycle in
the language without that leastness hypothesis.

## Verification

Run the exact identities, half-line envelopes and finite calibrations:

    uv run --no-sync python wiki/research/models_computation/native_offset_descent/global_peak/evidence/main.py

The [[research/models_computation/native_offset_descent/global_peak/evidence/_index|evidence scope]]
separates symbolic certificates from finite native replays.

## Roadmap

The conditional constructor has no remaining author-proof obligation.
[[research/models_computation/native_offset_descent/global_peak/_index|Selection of a compatible cover for arbitrary ordinary sources]] remains open.
