---
name: theory/models_computation/sparse_transport/L5182_logarithmic_guarded_mergers
title: "L5182: Logarithmic cost for repeated and changing merger blocks"
desc: "A periodic reserve and guarded contraction turn two infinite classes of terminal companion mergers into logarithmic-cost source certificates."
tags: []
sources: []
id: L5182
statement: "Use the original-entry and terminal-merger hypotheses of L5181. If the t blocks are copies of one B_(k,s) with k>=19,s>=0, the correction norm is less than 2 ln R+22. Alternatively, if at most four blocks have k+s>=19, with all other legal blocks satisfying 7<=k and k+s<=18, the correction norm is less than 22528 ln R+33839. Every such merger decreases canonical rank by at least one half, so both classes satisfy the logarithmic-cost transport interface of L5167. The number of large blocks and the terminal merger are hypotheses, not conclusions about every source."
status: proved
tier: 0
depends_on: ["L5181", "L5167"]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T02:44:44Z
---

# L5182: Logarithmic cost for repeated and changing merger blocks

[[theory/models_computation/sparse_transport/_index|..]]

[[theory/models_computation/sparse_transport/L5182_logarithmic_guarded_mergers/_proof|_proof]]: A periodic reserve and guarded contraction turn two infinite classes of terminal companion mergers into logarithmic-cost source certificates.

***

Use the original-entry and terminal-merger hypotheses of L5181. If the t blocks are copies of one B_(k,s) with k>=19,s>=0, the correction norm is less than 2 ln R+22. Alternatively, if at most four blocks have k+s>=19, with all other legal blocks satisfying 7<=k and k+s<=18, the correction norm is less than 22528 ln R+33839. Every such merger decreases canonical rank by at least one half, so both classes satisfy the logarithmic-cost transport interface of L5167. The number of large blocks and the terminal merger are hypotheses, not conclusions about every source.

**Dependency roles.** [[theory/models_computation/sparse_transport/L5181_guarded_companion_mergers/_index|L5181 supplies the original height, exact block map, rank reduction and quotient cost]], and [[theory/models_computation/sparse_transport/L5167_logarithmic_cost_transport/_index|L5167 sums corrections with a constant-factor rank decrease and logarithmic cost]].

## Standing and verification

The [proof](_proof.md) is author-recorded, tier 0. No independent review
or formal verification is asserted. The finite calculations and exact
witnesses are checked by [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/continuations/_index|the continuation evidence]].
Its computations do not replace the universal mathematical arguments.
From the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/continuations/main.py
```

## Roadmap

The stated proposition is proved at author standing. Its remaining
application gap is described in [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/guarded_exits|the source transport continuation]].
No all-source occupation bound or convergence theorem is claimed.
