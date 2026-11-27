---
name: theory/models_computation/source_elimination/L13123_all_continuation_pruning_failure
title: "Failure of all-continuation frontier pruning"
desc: "Keeping three smallest values per ternary residue loses every originally cheaper continuation in an explicit complete frontier."
tags: []
sources: []
id: "L13123"
statement: "For shortcut Collatz inverse maps E(x)=2x and native O(x)=(2x-1)/3, let n=z=59273317 and let F be the complete set of inverse endpoints after exactly8 letters from z. It has15 states, and no inverse endpoint at clocks0 through8 is below n. Let K contain the three smallest values of F in each residue modulo3. Then K has9 states, every positive integer inverse descendant of K at any finite clock is at least n, but F has inverse descendant15400959<n, reaching z in25 forward clocks. Hence retaining at most three smallest values per ternary residue need not preserve a payer, even when arbitrary alternative native continuations and unlimited later clocks are allowed."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-30T11:19:32Z"
updated: 2026-10-30T11:28:32Z
---

# Failure of all-continuation frontier pruning

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L13123_all_continuation_pruning_failure/_proof|_proof]]: A native paying branch and complete induction over smaller originals defeat the retained frontier at every future clock.

***

The [proof](_proof.md), explicit native payer and complete finite ordinary
avoidance cover are author-recorded, tier0. No independent review or
Collatz conclusion is asserted.

[[theory/models_computation/source_elimination/L5267_fixed_precision_pruning_failure/_index|The earlier same-continuation obstruction motivates the construction but does not supply the all-alternative conclusion]].
No other claim is a premise: the explicit ordinary fixture and complete
avoidance proof are derived and checked here.

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/native_frontiers/frontier_cover|The research account proves the bounded-odd-depth repair and tests its limits on the prescribed source]].

## How to verify

From the repository root:

```sh
uv run --no-sync python -O wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/native_frontiers/evidence/main.py --group covers
```

The optional --scalar flag also runs the retained C++ cross-check.
The required Python interval cover alone checks every smaller original.
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/native_frontiers/evidence/_index|The evidence owner records exact inputs, controls and the finite-to-unlimited-time induction]].

## Roadmap

The stated counterexample is complete at author standing. It rejects this
selector, not all adaptive selectors or source-specific invariants.
A useful bound on remaining odd depth or a different original-price
continuation relation is still missing in the linked repair.
