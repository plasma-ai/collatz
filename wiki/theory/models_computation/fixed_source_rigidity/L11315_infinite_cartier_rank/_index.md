---
name: theory/models_computation/fixed_source_rigidity/L11315_infinite_cartier_rank
title: "L11315: Infinite Cartier rank of an ordinary survivor"
desc: "Irrational logarithmic support growth prevents a finite Cartier kernel or finite rational linear span."
tags: []
sources: []
id: "L11315"
statement: "For every infinite positive ordinary path q y_(j+1)=p y_j+(p-q)e_j with coprime p>q>1 and binary e_j, the Q-linear span of all iterated q-Cartier sections of F(z)=sum_j z^y_j is infinite-dimensional. In particular its q-kernel is infinite."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-30T00:45:26Z"
updated: 2026-10-30T00:52:49Z
---

# L11315: Infinite Cartier rank of an ordinary survivor

[[theory/models_computation/fixed_source_rigidity/_index|..]]

[[theory/models_computation/fixed_source_rigidity/L11315_infinite_cartier_rank/_proof|_proof]]: Complete author argument for infinite cartier rank of an ordinary survivor.

***

**Standing.** Author-recorded proof, tier 0. No independent review or
Lean verification is claimed.

For every infinite positive ordinary path q y_(j+1)=p y_j+(p-q)e_j with coprime p>q>1 and binary e_j, the Q-linear span of all iterated q-Cartier sections of F(z)=sum_j z^y_j is infinite-dimensional. In particular its q-kernel is infinite.

Read [_proof.md](_proof.md) for the complete argument and its hypotheses.


## Roadmap

The stated result is complete at author-recorded scope. The
[[research/models_computation/source_arithmetic_tools/rigidity/functional_survivors/_index|fixed-source functional sketch]]
distinguishes it from the unresolved useful-height and native-intersection
problems. No source-uniform shift, time or term-count height bound follows.

The [[research/models_computation/source_arithmetic_tools/rigidity/functional_survivors/evidence/_index|finite evidence]]
checks the listed identities and controls; it does not replace the all-orders
proof. From the repository root:

    uv run --no-sync python -O wiki/research/models_computation/source_arithmetic_tools/rigidity/functional_survivors/evidence/main.py
