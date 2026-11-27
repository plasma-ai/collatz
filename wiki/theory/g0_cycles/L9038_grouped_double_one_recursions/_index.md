---
name: theory/g0_cycles/L9038_grouped_double_one_recursions
desc: "Full-group descents for short-run clusters and the complete short alphabet."
tags: []
sources: []
id: L9038
statement: |
  Let S_n=11 2^n. Every positive-conductor cyclic concatenation over
  {S_1} union {S_n:n>=3} has a positive same-total target with fewer
  blocks and 24N(t)=37N(w)+5D. Every positive-conductor cyclic
  concatenation over {S_1,S_2,S_3} has such a target with
  12N(t)=31N(w)-61D. Both give strict primitive-rank descent for
  primitive ordinary sources. Their exact rational gcd factors are
  respectively gcd(37,D/g) and gcd(31,D/g), where g=gcd(N(w),D).
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T03:27:49Z
---

# theory/g0_cycles/L9038_grouped_double_one_recursions

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L9038_grouped_double_one_recursions/_proof|_proof]]: Full-group descents for short-run clusters and the complete short alphabet.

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
