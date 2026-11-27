---
name: theory/g0_cycles/L9036_long_double_one_recursions
desc: "Literal double-one recursions with ordinary descent and exact rational gcd factors."
tags: []
sources: []
id: L9036
statement: |
  Let S_n=11 2^n. Every cyclic concatenation with n>=2 has a positive
  same-total target with 16N(t)=21N(w)+29D and strictly fewer blocks.
  Every positive-conductor cyclic concatenation with n in {1} union
  {4,5,...} has such a target with 48N(t)=97N(w)+41D. For a primitive
  ordinary source both give smaller primitive rank. Their exact rational
  gcd factors are gcd(7,D/g) and gcd(97,D/g), where g=gcd(N(w),D)
  and D>0 in the gcd assertion.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T03:27:49Z
---

# theory/g0_cycles/L9036_long_double_one_recursions

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L9036_long_double_one_recursions/_proof|_proof]]: Literal double-one recursions with ordinary descent and exact rational gcd factors.

***

**Standing.** Author-recorded, tier 0. No independent review or formal verification is claimed.

**Conventions.** For a positive exponent word w, K is its length, A its sum,
N(w)=sum_j 3^(K-1-j)2^(sum_(i<j) w_i), D=2^A-3^K, and b counts
letters greater than one. Powers of a letter denote repetition. An ordinary
source means D>0 and D divides N(w). Its primitive rank is (A-K,b)
evaluated on its primitive root, ordered lexicographically.

[Proof](_proof.md) gives the argument and its qualifications.
The [[research/g0_cycles/recursive_denominator_targets/_index|whole-cycle sketch]] explains the consequence for a
globally least countercycle and the remaining source classes.

**Verification.** Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/recursive_denominator_targets/evidence/main.py
```

The [[research/g0_cycles/recursive_denominator_targets/evidence/_index|evidence account]] states the finite domains,
inputs and limitations. Computational replay supplies no independent tier.

## Roadmap

The stated result has no remaining mathematical gap at author standing. The general ordinary supplier remains open.
