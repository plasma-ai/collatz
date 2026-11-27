---
name: theory/g0_cycles/L9044_uniform_tail_balanced_rigidity
desc: "An unbounded fixed-tail dictionary forces a positive balanced cycle in its coefficient forcing."
tags: []
sources: []
id: L9044
statement: |
  Let P be a fixed positive exponent word not consisting entirely of twos,
  and let lambda!=0, mu be rationals in (1/Q)Z[1/6], Q>=1 coprime to six,
  with lambda+mu>0. Suppose for an unbounded set of n a positive literal
  target t_n has the same counts as P 2^n and satisfies
  N(t_n)=lambda N(P 2^n)+mu D_n. Then the positive-integer 3x+Q map
  has a cycle with A=2K. If its only balanced cycle is the constant odd
  state Q, then lambda+mu is dyadic; this uniqueness holds for Q=1 and Q=5.
  Moreover the sufficiently large admitted target words have an eventual
  form R Z^m Q_j, with fixed preperiod R, one balanced cycle word Z,
  and finitely many suffixes Q_j, as specified in the proof.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T06:25:37Z
---

# theory/g0_cycles/L9044_uniform_tail_balanced_rigidity

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L9044_uniform_tail_balanced_rigidity/_proof|_proof]]: An unbounded fixed-tail dictionary forces a positive balanced cycle in its coefficient forcing.

***

**Standing.** Author-recorded, tier 0. No independent review or formal verification is claimed.

**Conventions.** For a positive exponent word w, let K=|w|, A=sum(w),
N(w)=sum_j 3^(K-1-j)2^(sum_(i<j)w_i), and D(w)=2^A-3^K.
Its primitive rank is (A-K,b) on its primitive root, where b counts
letters above one. Ordinary means D>0 and D divides N(w). A binary
word has letters in {1,2}; nonbinary means some letter is at least three.
Powers of a word denote concatenation. Empty words have N=0,K=A=0.

[Proof](_proof.md) gives the argument and its exact scope.

This bounds one fixed-tail method. The [[research/g0_cycles/recursive_denominator_targets/source_quotients|complete-source size repair]] lies outside its unbounded-tail hypothesis.

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/recursive_denominator_targets/evidence/main.py
```

The [[research/g0_cycles/recursive_denominator_targets/evidence/_index|evidence account specifies the exact finite
domains and replay obligations]]. Replay is author evidence, not independent
verification of an infinite theorem.

## Roadmap

The stated result has no remaining mathematical gap at author standing. The general ordinary source supplier remains open.
