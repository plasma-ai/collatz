---
name: theory/g0_cycles/L9034_four_two_run_exclusion
desc: "Exclusion of binary ordinary cycles with at most four maximal runs of twos."
tags: []
sources: []
id: L9034
statement: |
  No nontrivial positive ordinary 3x+1 cycle has a cyclic binary exponent
  word with at most four maximal runs of the letter two. Repeated
  presentations are included. The logarithm estimate of L2921 is a premise.
status: proved
tier: 0
depends_on: [L2921]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T03:27:49Z
---

# theory/g0_cycles/L9034_four_two_run_exclusion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L9034_four_two_run_exclusion/_proof|_proof]]: Exclusion of binary ordinary cycles with at most four maximal runs of twos.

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
