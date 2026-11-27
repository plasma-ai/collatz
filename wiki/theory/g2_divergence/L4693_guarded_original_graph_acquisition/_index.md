---
name: theory/g2_divergence/L4693_guarded_original_graph_acquisition
title: Guarded acquisition of an excursion graph at the original height
desc: A fixed source with depth six pays the depth-four original and reaches the 631/1024 excursion graph on an exact ternary guard.
tags: []
sources: []
id: L4693
statement: |
  Use the positive shortcut map T, d(n)=v2(n+1), J9(n)=(n+1)^9/2^(8d(n)), D(n)=sup_{s>=0}(3d(T^s n)-2s), I=110, P=11110110111011011110 and U(r,e)=I^r 1^e 0. If a positive integer n begins P I^6 and n=64 modulo81, then m=(631n+35)/324 is a positive integer larger than n, d(n)=4, d(m)=6, J9(m)<J9(n)/128, and T^28(m)=631(T^20(n)+5)/1024-5 with literal output word 1111110101010011011111100110. If the entire input future after P is a concatenation of U(r,e), r>=6 and e in {0,4}, then D(T^(28+t)(m))<=15 for every t>=0; if n diverges, m diverges. Thus a J9-minimum in DIV intersect H2 cannot satisfy this guard and whole-language hypothesis. No arbitrary-H2 coverage is claimed.
status: proved
tier: 0
depends_on: [L4689]
created: 2026-10-28T05:45:00Z
updated: 2026-10-28T08:51:40Z
---

# Guarded acquisition of an excursion graph at the original height

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4693_guarded_original_graph_acquisition/_proof|_proof]]: A whole-cylinder inverse identity pays the unchanged original before invoking the full excursion continuation.

[[theory/g2_divergence/L4693_guarded_original_graph_acquisition/evidence/_index|evidence/]]: Reconstruct the full arithmetic cylinder, affine word identity, original payment and native controls without private inputs.

***

The [proof](_proof.md) is author-recorded, tier 0. This is original
payment on a specified arithmetic guard, not payment at the later graph cut.
The original and the final source remain fixed through the complete word.
No independent verification or whole-L528 conclusion is asserted.

**Dependency.** [[theory/g2_divergence/L4689_paid_excursion_atlases/_index|L4689 supplies the complete depth-four excursion continuation after the actual joining endpoint]].
The finite inverse word and its original price are proved directly here.

**Area frame.** [[theory/g2_divergence/_index|The divergence chapter distinguishes positive originals, complete output bounds, and prescribed word families]].

## How to verify

Read the proof and run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g2_divergence/L4693_guarded_original_graph_acquisition/evidence/main.py
```

The evidence reconstructs the entire cylinder, the exact affine identity,
literal source words, original depths and price, and native controls. The
infinite-language implication consumes L4689 at its recorded standing.

## Roadmap

The stated guarded acquisition is complete at author standing.
[[theory/g2_divergence/L4694_word_determined_original_acquisition/_index|A different original inverse word supplies every ternary class on the same binary entrance]].
[[research/g2_original_source_carry/paid_excursion_filters|Late-cut acquisition and arbitrary-H2 continuation remain separate open inputs]].
