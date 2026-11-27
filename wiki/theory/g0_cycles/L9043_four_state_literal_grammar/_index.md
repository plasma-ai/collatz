---
name: theory/g0_cycles/L9043_four_state_literal_grammar
desc: "A four-state literal grammar transports the full divisor and decreases binary primitive rank."
tags: []
sources: []
id: L9043
statement: |
  Use source prefixes U=1,S=11,G=121,H=1211, followed by 2^n.
  For a cyclic list of types, require n at each edge to meet the matrix
  with rows and columns U,S,G,H: (2,2,2,2), (3,2,2,2),
  (1,1,1,1), (3,2,2,2). Every such source with D>0 has a positive
  same-total nonbinary target. At its starting type, N(t)=lambda N(w)+mu D,
  where (lambda,mu) is (21/32,25/32), (21/16,29/16),
  (63/32,91/32), or (63/64,91/64), respectively.
  Its gcd is g gcd(7,D/g), where g=gcd(N(w),D). For a primitive ordinary source the target
  is ordinary and has smaller primitive rank.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T06:25:37Z
---

# theory/g0_cycles/L9043_four_state_literal_grammar

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L9043_four_state_literal_grammar/_proof|_proof]]: A four-state literal grammar transports the full divisor and decreases binary primitive rank.

***

**Standing.** Author-recorded, tier 0. No independent review or formal verification is claimed.

**Conventions.** For a positive exponent word w, let K=|w|, A=sum(w),
N(w)=sum_j 3^(K-1-j)2^(sum_(i<j)w_i), and D(w)=2^A-3^K.
Its primitive rank is (A-K,b) on its primitive root, where b counts
letters above one. Ordinary means D>0 and D divides N(w). A binary
word has letters in {1,2}; nonbinary means some letter is at least three.
Powers of a word denote concatenation. Empty words have N=0,K=A=0.

[Proof](_proof.md) gives the argument and its exact scope.

The grammar supplies an additional restricted language for the [[research/g0_cycles/recursive_denominator_targets/_index|whole-cycle descent argument]].

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/recursive_denominator_targets/evidence/main.py
```

The [[research/g0_cycles/recursive_denominator_targets/evidence/_index|evidence account specifies the exact finite
domains and replay obligations]]. Replay is author evidence, not independent
verification of an infinite theorem.

## Roadmap

The stated result has no remaining mathematical gap at author standing. The general ordinary source supplier remains open.
