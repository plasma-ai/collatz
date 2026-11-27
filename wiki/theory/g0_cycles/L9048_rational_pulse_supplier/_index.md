---
name: theory/g0_cycles/L9048_rational_pulse_supplier
desc: "The rational full-gcd zero/one-pulse supplier fails on a complete 21-letter binary source."
tags: []
sources: []
id: L9048
statement: |
  Every primitive nonconstant binary source w with D>0 has, at some
  rotation, a zero-pulse or one-pulse profile as specified in the
  signed_tails research account, with H_0=1, whose literal target f
  is positive and nonbinary, N(f)<N(w), and gcd(N(w),D) divides N(f).
status: refuted
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T06:25:37Z
---

# theory/g0_cycles/L9048_rational_pulse_supplier

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L9048_rational_pulse_supplier/_refutation|_refutation]]: The rational full-gcd zero/one-pulse supplier fails on a complete 21-letter binary source.

***

**Standing.** Author-recorded, tier 0. No independent review or formal verification is claimed.

**Conventions.** For a positive exponent word w, let K=|w|, A=sum(w),
N(w)=sum_j 3^(K-1-j)2^(sum_(i<j)w_i), and D(w)=2^A-3^K.
Its primitive rank is (A-K,b) on its primitive root, where b counts
letters above one. Ordinary means D>0 and D divides N(w). A binary
word has letters in {1,2}; nonbinary means some letter is at least three.
Powers of a word denote concatenation. Empty words have N=0,K=A=0.

[Refutation](_refutation.md) gives the argument and its exact scope.

The counterexample refutes this rational extension only. [[theory/g0_cycles/L9049_size_conditioned_pulse_supplier/_index|The size-conditioned repair]] and the ordinary selector L9040 remain open.

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/recursive_denominator_targets/evidence/main.py
```

The [[research/g0_cycles/recursive_denominator_targets/evidence/_index|evidence account specifies the exact finite
domains and replay obligations]]. Replay is author evidence, not independent
verification of an infinite theorem.

## Roadmap

The stated universal rational supplier is refuted. Prove an ordinary-source replacement or find a counterexample to the size-conditioned repair.
