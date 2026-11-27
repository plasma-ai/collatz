---
name: theory/g0_cycles/L9035_formal_target_obstruction
desc: "A formal numerator-ideal obstruction for the complete cell of 11222."
tags: []
sources: []
id: L9035
statement: |
  For w=11222, K=5,A=8, let F=X^8-(1+X)^5 and
  Psi_X(w)=sum_e X^(e+j_e)(1+X)^(4-j_e), with excess-unit columns.
  For every positive nonbinary target t of length 5 and sum 8,
  Psi_X(t) is outside the ideal (Psi_X(w),F) in
  Z[1/6,X,1/X,1/(1+X)]. This does not obstruct specialization X=2.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T03:27:49Z
---

# theory/g0_cycles/L9035_formal_target_obstruction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L9035_formal_target_obstruction/_proof|_proof]]: A formal numerator-ideal obstruction for the complete cell of 11222.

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
