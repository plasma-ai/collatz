---
name: theory/g2_divergence/L4697_guarded_reset_word_programming
title: Guarded resets program arbitrary finite source words
desc: A reset parameter is a binary isometry and produces arbitrarily deep source spikes after genuine defect records while retaining the same originally paid source.
tags: []
sources: []
id: L4697
statement: |
  Put I=110, W_r=I^r0, P=11110110111011011110, HEAD=P W8 W8 W16 W32, and retain m=(129n-239)/256 from an original n whose word begins HEAD. At the F cut y=(43/6912)(x+5)-1/27. For k>=0 put r=6+256k and h=7+128k. After W_r followed by a complete next I^6 guard, the exact propagated state is y'=a(k)(x'+5)+q(k), where a(k)=43/(256*3^h) and q(k)=(101*3^h-215)/(512*3^h). The numerator of q(k) is divisible by 512 and v2(q(k)-q(l))=v2(k-l) for k!=l; hence k modulo2^K maps bijectively to q(k) modulo2^K. For every finite source parity word v of length K, select k with q(k) in its binary cylinder and s>=6 with 3s-8>=K. Every positive original beginning HEAD W_r W_s I^6 has the fixed source word v at the W_r boundary. For every L>=1 the choice q(k)=2^L-1 modulo2^(L+1) gives exact source depth L there. With slope records initialized at F, the last record cut in W_r is two clocks before that boundary and has full D at least 3L-4; the following odd run gives defect drawup at least floor(L/3). Positive three-divisible finite originals realizing these guards exist for every L, have full input D=12, and keep the original J9-floor through the specified finite word, with m positive and J9(m)<J9(n). Thus no uniform bound on all record depths or all defect drawups holds on this guarded family. No infinite ordinary realization, global J9-minimum, failure of cofinal H2, or counterexample to L528 is asserted.
status: proved
tier: 0
depends_on: [L4686, L4687]
created: 2026-10-28T08:40:00Z
updated: 2026-10-28T08:51:40Z
---

# Guarded resets program arbitrary finite source words

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4697_guarded_reset_word_programming/_proof|_proof]]: Exact reset arithmetic programs finite source words, and zero-padded positive originals certify the stated full input depth and finite price floor.

***

The [proof](_proof.md) is author-recorded, tier 0. The parameter programs
finite words of one fixed paid source per original. The originals vary
with the requested word; no limiting positive integer is inferred.

**Dependency roles.** [[theory/g2_divergence/L4686_guarded_sparse_gap_descent/_index|L4686 supplies original payment and the exact guarded changing-count reset]].
[[theory/g2_divergence/L4687_sparse_gap_positive_excess/_index|L4687 supplies the reached F state after the complete HEAD word]].
The reset isometry, finite word selection and positive completions are
derived here.

**Area frame.** [[theory/g2_divergence/_index|The divergence chapter distinguishes positive finite realizations from one infinite positive orbit]].

## How to verify

```sh
uv run --no-sync python -O wiki/research/g2_original_source_carry/adaptive_original_charge/evidence/main.py
```

The evidence exhausts the residue bijections through precision nine,
selects larger exact-depth residues, and reconstructs positive originals
for L=2,4,6 by compressed exact affine words. The general proof covers
every finite requested word and every L. No finite maximum is used as
an infinite bound.

## Roadmap

[[theory/g2_divergence/L4696_first_passage_source_charge/_index|The first-passage consumer still permits cofinal full-depth bounds and an original-dependent completion rate]].
[[research/g2_original_source_carry/adaptive_original_charge/_index|The remaining supplier must use more than the finite guards and a uniform record-depth estimate]].
