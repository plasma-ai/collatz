---
name: theory/g0_cycles/L9047_resonant_group_map_classification
desc: "Exactly fifteen rational affine maps are literal on all resonant double-one groups of total two-count four."
tags: []
sources: []
id: L9047
statement: |
  Let S_n=11 2^n. Among all rational pairs (lambda,mu), exactly the
  fifteen pairs listed in the proof give a positive same-count literal
  word t with N(t)=lambda N(w)+mu D(w) for each of the eight ordered
  groups w=S_n1 ... S_nb with all n_i>=1 and sum n_i=4.
  Five are source rotation maps. The remaining ten have one factor
  five in their reduced common denominator, unit slope numerator modulo
  five, and ordinary admission class one modulo five. Thus no common
  rational affine dictionary on this entire alphabet gives a strict
  ordinary target in a boundary class other than one modulo five.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T06:25:37Z
---

# theory/g0_cycles/L9047_resonant_group_map_classification

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L9047_resonant_group_map_classification/_proof|_proof]]: Exactly fifteen rational affine maps are literal on all resonant double-one groups of total two-count four.

***

**Standing.** Author-recorded, tier 0. No independent review or formal verification is claimed.

**Conventions.** For a positive exponent word w, let K=|w|, A=sum(w),
N(w)=sum_j 3^(K-1-j)2^(sum_(i<j)w_i), and D(w)=2^A-3^K.
Its primitive rank is (A-K,b) on its primitive root, where b counts
letters above one. Ordinary means D>0 and D divides N(w). A binary
word has letters in {1,2}; nonbinary means some letter is at least three.
Powers of a word denote concatenation. Empty words have N=0,K=A=0.

[Proof](_proof.md) gives the argument and its exact scope.

The [[research/g0_cycles/recursive_denominator_targets/tail_dictionaries|dictionary scope account]] distinguishes this complete finite obstruction from a source-conditioned algorithm.

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/recursive_denominator_targets/evidence/main.py
```

The [[research/g0_cycles/recursive_denominator_targets/evidence/_index|evidence account specifies the exact finite
domains and replay obligations]]. Replay is author evidence, not independent
verification of an infinite theorem.

## Roadmap

The stated result has no remaining mathematical gap at author standing. The general ordinary source supplier remains open.
