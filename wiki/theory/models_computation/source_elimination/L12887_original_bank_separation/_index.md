---
name: theory/models_computation/source_elimination/L12887_original_bank_separation
title: "Original-bank payment separates identical finite histories"
desc: "A smaller OOE predecessor pays one huge ordinary input; a distinct input preserves the tested binary history but escapes clock-zero payment and the complete stated finite inverse bank."
tags: []
sources: []
id: L12887
statement: "For positive odd t, let Delta=243*2^3940*t, N=527+Delta and n(t)=(512*2^N-1129)/729. Then n(t)=8-t modulo 9. If t=4 modulo 9, q=(8n(t)-5)/9 is a smaller positive odd original whose native word OOE reaches n(t). In particular this pays the t=7429 induction case. The distinct t*=7429+2^2048 gives n(t*)=0 modulo 9 and shares the first 2048 native letters at each specified (1+v,1+6561v) entrance with t=7429. Every predecessor of n(t*) at source clock zero is 2^j*n(t*) for some j>=0, so none is smaller. The complete inverse trees of depth at most 16 at original source clocks 0 through 16 also contain no smaller donor for t*. At a post-entrance source cut 0<=i<=2048, any original q<n(t) reaching that cut requires more than Delta-5000 total odd letters from q."
status: proved
tier: 0
depends_on: ["L12883"]
created: 2026-10-29T19:45:00Z
updated: 2026-10-29T19:50:32Z
---

# Original-bank payment separates identical finite histories

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L12887_original_bank_separation/_proof|_proof]]: A smaller OOE predecessor pays one huge ordinary input; a distinct input preserves the tested binary history but escapes clock-zero payment and the complete stated finite inverse bank.

***

The [proof](_proof.md) is author-recorded, tier 0. No independent
verification, keystone classification or conjecture solution is claimed.

The all-preimage obstruction is restricted to clock zero. The 17-cut inverse exclusion has depth 16 only. The late lower bound counts total odd work from a new original, not extra work after a previously paid prefix.

**Dependency role.**
[[theory/models_computation/source_elimination/L12883_fixed_paired_bank_noncoverage/_index|L12883's proof supplies the exact binary isometry]]
used to compare the two finite native histories. Its noncoverage conclusion
is not used to infer noncoverage of the full original bank.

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
