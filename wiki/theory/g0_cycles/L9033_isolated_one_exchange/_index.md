---
name: theory/g0_cycles/L9033_isolated_one_exchange
desc: "An isolated-one target with exact gcd factor and a strict ordinary rank charge."
tags: []
sources: []
id: L9033
statement: |
  For every binary cyclic word w with D>0, A<2K and no adjacent ones,
  some rotation y has a positive nonbinary same-total target t with
  8N(t)=11N(y)-D and b(t)<b(w). Its gcd is exactly
  gcd(N(t),D)=gcd(N(w),D) gcd(11,D/gcd(N(w),D)). For a primitive
  ordinary source, t therefore has smaller primitive rank.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T03:27:49Z
---

# theory/g0_cycles/L9033_isolated_one_exchange

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L9033_isolated_one_exchange/_proof|_proof]]: An isolated-one target with exact gcd factor and a strict ordinary rank charge.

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
