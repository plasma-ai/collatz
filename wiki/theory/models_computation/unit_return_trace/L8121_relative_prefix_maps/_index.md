---
name: theory/models_computation/unit_return_trace/L8121_relative_prefix_maps
title: "Legal-prefix binary maps and integral relative return pairs"
desc: "Literal cubical halving and unit addition retain phases, denominators and maximum integer height, but do not yield a cycle separator."
id: "L8121"
statement: "Under the positive-conductor hypotheses of L8120 with every Q_i even, for every nonnegative integer source s the legal-prefix cubical complexes X_s admit the phase-aware binary map and the doubling subdivision below; their composite is inclusion into X_(s+(m-1)1/2). The mapping cylinder with the native height complex commutes with literal unit addition. If d is the least return input and p=d L^(-1)1, for each k>=0 the pair (X_(b+k1),{jp:0<=j<=floor(k/d)}) has integral H_1=Z^floor(k/d) and no other homology. The returned endpoint pairs under halving have an interval of length bitlength(max p_i)."
status: "proved"
depends_on: ["L8120"]
tier: 0
created: 2026-10-27T16:48:27Z
updated: 2026-10-27T16:48:27Z
---

# Legal-prefix binary maps and integral relative return pairs

[[theory/models_computation/unit_return_trace/_index|..]]

[[theory/models_computation/unit_return_trace/L8121_relative_prefix_maps/_proof|_proof]]: Literal cubical halving and unit addition retain phases, denominators and maximum integer height, but do not yield a cycle separator.

[[theory/models_computation/unit_return_trace/L8121_relative_prefix_maps/evidence/_index|evidence/]]: Exact construction checks and retained inputs for the stated clauses.

***

The stabilization, least-action and native complexes are supplied by [[theory/models_computation/unit_return_trace/L8120_native_height_complex/_index|L8120]]. This result constructs the literal maps on actual integer executions. The input components remain separate: neither a periodic reset nor a deletion of unfinished output chips is allowed.

The simpler endpoint pair \((X_{b+k\mathbf1},\{0,u(b+k\mathbf1)\})\) fails to be preserved by unit inclusion, already for the terminal intervals \([0,1]\subset[0,2]\). Return checkpoints repair that boundary failure. Their finite whole-height unit map is nilpotent, so its trace still vanishes.

**Standing.** Author-recorded proof, tier 0. No independent review or formal verification is claimed.

**Dependency roles.** [[theory/models_computation/unit_return_trace/L8120_native_height_complex/_index|L8120]] supplies least action, stabilization, stable fibers and the native complex used by the augmentation.

## How to verify

Read _proof.md. The [executable evidence](evidence/_index.md) gives the exact finite scope and runs from an ordinary clone.

## Roadmap

The stated construction or obstruction is complete at author-recorded standing. It does not exclude nonterminal Collatz cycles. The [[research/models_computation/unit_return_trace/_index|research argument]] gives the consumer, controls and remaining gap.
