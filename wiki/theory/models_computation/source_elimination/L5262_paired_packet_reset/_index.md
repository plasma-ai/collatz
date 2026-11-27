---
name: theory/models_computation/source_elimination/L5262_paired_packet_reset
desc: "A guarded paired-packet identity merges two actual words of logarithmic cost and pays the unchanged original rank."
tags: []
sources: []
id: L5262
statement: >-
  Let T,pi,Q,rho and the killed pushforward L have the positive-core meanings defined in the proof. Fix integers l>=2,r>=1 and positive odd C such that n=2^(3l+1)*C-5 is divisible by three, U=9^l*C, U+1=2^(3r+2)*w with w positive odd, and A=3^(2r+1)*w is 249 mod256. Put p=2^(2l+2)*C-1 and R=n+1. The actual word (OOE)^l OE (OOE)^r OEEOEOOEO from n and the actual word O^(2l+2) E (OOE)^r OEOEEOOEE from p meet at (243A-91)/256, at clocks 3l+3r+11 and 2l+3r+12, with equal odd counts 2l+2r+6. The head is canonical and rho(pi(p))=p+1<8R/9. The quotient merger has a signed cochain of norm at most 5l+6r+23=O(log(n+5)). For every fixed l>=2,r>=1 infinitely many positive odd C satisfy the hypotheses. This is a guarded family, not a selector for every preassigned C.
status: proved
tier: 0
depends_on: [L5150, L5250]
created: 2026-10-26T22:00:00Z
updated: 2026-10-26T22:13:59Z
---

# theory/models_computation/source_elimination/L5262_paired_packet_reset

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L5262_paired_packet_reset/_proof|_proof]]: A guarded paired-packet identity merges two actual words of logarithmic cost and pays the unchanged original rank.

***

The [proof](_proof.md) is author-recorded, tier 0. A later actual meeting
supplies a paying head even on a retained source whose earlier meeting
fails the specified short incoming grammars.

**Dependency roles.** [[theory/models_computation/sparse_transport/L5150_positive_core_reduction/_index|L5150 identifies canonical fibers and the quotient paths]].
[[theory/models_computation/source_elimination/L5250_finite_source_stages/_index|L5250 turns their unequal clocks into the signed cochain]].

## Roadmap

The family, its guards, and its cost are proved. Selection on an arbitrary
unchanged cofactor remains open in the [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/primitive_selection|primitive selector argument]].

## Evidence

From the repository root run:

    uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/primitive/main.py

Exact replay checks 96 parameter cases and the retained long source,
including both words, odd counts, original ranks and native guard failures.
The arbitrary-parameter conclusion rests on the written identities.
