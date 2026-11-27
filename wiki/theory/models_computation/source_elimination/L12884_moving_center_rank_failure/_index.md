---
name: theory/models_computation/source_elimination/L12884_moving_center_rank_failure
title: "Moving rational centers do not give a well-founded rank"
desc: "A genuine terminating-head control defeats an unrestricted moving-center rational rank."
tags: []
sources: []
id: L12884
statement: "For shortcut 5x+1, take source original 13 and smaller original 3. After the latter's native prefix OEE, the endpoints are 13 and 2. Parametrize them as 1+u and 1+u/12 at u=12. After k>=0 full source cycles OOOEEEE and head cycles EOOEE, the common-preimage center gamma_k has source displacement 13-gamma_k=11/(1-(1/12)*(4/5)^k). These positive rational displacements strictly decrease while both actual endpoints remain 13 and 2. The smaller original reaches 1, but the source never joins it or decreases below 13."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T19:45:00Z
updated: 2026-10-29T19:50:32Z
---

# Moving rational centers do not give a well-founded rank

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L12884_moving_center_rank_failure/_proof|_proof]]: A genuine terminating-head control defeats an unrestricted moving-center rational rank.

***

The [proof](_proof.md) is author-recorded, tier 0. No independent
verification, keystone classification or conjecture solution is claimed.

The counterexample uses ordinary positive inputs and a genuinely terminating smaller original. It leaves controlled changes of center with a proved well-founded rank open.

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/paired_carry/_index|The paired-carry sketch states the conditional consumer and the remaining original-price acquisition gap]].

## How to verify

Run the exact finite checks from the repository root:

```sh
uv run --no-sync python -O wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/paired_carry/evidence/main.py
```

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/paired_carry/evidence/_index|The evidence owner specifies the checked domains and required retained input]].
The symbolic proof supplies the unbounded conclusions; finite fixtures do not.

## Roadmap

The stated result is complete at author standing. The linked sketch's
universal original-price constructor remains open.
