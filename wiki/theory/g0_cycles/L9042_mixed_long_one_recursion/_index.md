---
name: theory/g0_cycles/L9042_mixed_long_one_recursion
desc: "One full identity handles arbitrary mixtures of one-runs of lengths one, two and three."
tags: []
sources: []
id: L9042
statement: |
  Let w be any cyclic concatenation of blocks 1^r 2^n with
  (r,n) in {(1,n):n>=3} union {(2,n):n>=3} union {(3,n):n>=4}.
  There is a positive same-total nonbinary target t with
  18N(t)=37N(w)-D. For D>0 its gcd is g gcd(37,D/g),
  where g=gcd(N(w),D). A primitive ordinary source therefore has an
  ordinary target of smaller primitive rank.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T06:25:37Z
---

# theory/g0_cycles/L9042_mixed_long_one_recursion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L9042_mixed_long_one_recursion/_proof|_proof]]: One full identity handles arbitrary mixtures of one-runs of lengths one, two and three.

***

**Standing.** Author-recorded, tier 0. No independent review or formal verification is claimed.

**Conventions.** For a positive exponent word w, let K=|w|, A=sum(w),
N(w)=sum_j 3^(K-1-j)2^(sum_(i<j)w_i), and D(w)=2^A-3^K.
Its primitive rank is (A-K,b) on its primitive root, where b counts
letters above one. Ordinary means D>0 and D divides N(w). A binary
word has letters in {1,2}; nonbinary means some letter is at least three.
Powers of a word denote concatenation. Empty words have N=0,K=A=0.

[Proof](_proof.md) gives the argument and its exact scope.

This closes a mixed long-run part of the [[research/g0_cycles/recursive_denominator_targets/_index|binary supplier sketch]], without covering short-run mixtures.

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/recursive_denominator_targets/evidence/main.py
```

The [[research/g0_cycles/recursive_denominator_targets/evidence/_index|evidence account specifies the exact finite
domains and replay obligations]]. Replay is author evidence, not independent
verification of an infinite theorem.

## Roadmap

The stated result has no remaining mathematical gap at author standing. The general ordinary source supplier remains open.
