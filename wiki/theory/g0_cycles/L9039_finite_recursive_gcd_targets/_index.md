---
name: theory/g0_cycles/L9039_finite_recursive_gcd_targets
desc: "Exact-gcd targets and signed-height certificates for all 206 retained binary classes."
tags: []
sources: []
id: L9039
statement: |
  For each of the 206 binary source presentations in the 77 cells of
  integral_return_folding/evidence/assets/binary_targets.json, there is a
  positive nonbinary target with the same K,A, the same full numerator gcd
  with D, and smaller original primitive rank. A primitive-root tail target
  and a negative-charge signed-height target are retained for every source.
  The signed-tail algorithm uses 188 one-pulse targets and 18 zero-pulse
  repairs. This is a finite statement, not a uniform supplier.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T03:27:49Z
---

# theory/g0_cycles/L9039_finite_recursive_gcd_targets

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L9039_finite_recursive_gcd_targets/_proof|_proof]]: Exact-gcd targets and signed-height certificates for all 206 retained binary classes.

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
