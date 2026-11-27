---
name: theory/g0_cycles/L9041_fixed_one_run_modular_core
desc: "A modular return supplies a full-identity target for every fixed one-run length."
tags: []
sources: []
id: L9041
statement: |
  For every r>=1 there exist d>=1, a positive nonbinary word Z of
  length d and sum 2d, and lambda>0 with lambda,1-lambda in Z[1/3],
  such that replacing each block 1^r 2^n, n>=d, by Z 1^r 2^(n-d)
  in any cyclic concatenation gives a same-total nonbinary target t with
  N(t)=lambda N(w)+(1-lambda)D. Every primitive positive ordinary
  source in this language therefore has an ordinary target of smaller
  primitive rank.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T06:25:37Z
---

# theory/g0_cycles/L9041_fixed_one_run_modular_core

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L9041_fixed_one_run_modular_core/_proof|_proof]]: A modular return supplies a full-identity target for every fixed one-run length.

***

**Standing.** Author-recorded, tier 0. No independent review or formal verification is claimed.

**Conventions.** For a positive exponent word w, let K=|w|, A=sum(w),
N(w)=sum_j 3^(K-1-j)2^(sum_(i<j)w_i), and D(w)=2^A-3^K.
Its primitive rank is (A-K,b) on its primitive root, where b counts
letters above one. Ordinary means D>0 and D divides N(w). A binary
word has letters in {1,2}; nonbinary means some letter is at least three.
Powers of a word denote concatenation. Empty words have N=0,K=A=0.

[Proof](_proof.md) gives the argument and its exact scope.

[[theory/g0_cycles/L9042_mixed_long_one_recursion/_index|The mixed-length identity]] aligns r=1,2,3 under one common map; arbitrary mixed r remains outside this theorem.

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/recursive_denominator_targets/evidence/main.py
```

The [[research/g0_cycles/recursive_denominator_targets/evidence/_index|evidence account specifies the exact finite
domains and replay obligations]]. Replay is author evidence, not independent
verification of an infinite theorem.

## Roadmap

The stated result has no remaining mathematical gap at author standing. The general ordinary source supplier remains open.
