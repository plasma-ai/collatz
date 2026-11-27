---
name: theory/g2_divergence/L11555_mixed_reset_depth_floor
title: "Arbitrary paid source depth with finite ancestor floors"
desc: "Ordinary positive originals can retain finite ancestor floors and strict whole credit for thirty-nine sources while one fixed paid source has arbitrary depth at an input cut of complete depth zero."
tags: []
sources: []
id: L11555
statement: "For every integer L>=2 there are positive ordinary n=5h-1, m=2h-1 with h even and h=2 mod3, and t>=0, such that d(n)=20, D(n)=60, n reaches the cycle 1,2, J9(m)/J9(n)=2/5^9, D(T^t n)=0 and d(T^(t+1)m)=L. For every 0<=s<=t+L the entire odd ancestor A(T^s n) has J9 at least J9(n), where A(y)=2^v*(y+1)/3^v-1 and v=v3(y+1). Every original b in {2^k h-1:1<=k<=20} union {(n+1)/2^j-1:1<=j<=19} has strict whole finite credit J9(b)*(C_b(s)/(b+1))^9<J9(n) for all native clocks s<=t+L+20, where C_b is the shifted completion including every native even-step deposit. The originals vary with L; no complete-minimum counterexample is claimed."
status: proved
tier: 0
depends_on: ["L11554"]
created: 2026-10-29T13:31:21Z
updated: 2026-10-29T13:31:21Z
---

# Arbitrary paid source depth with finite ancestor floors

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L11555_mixed_reset_depth_floor/_proof|_proof]]: A mixed reset gives ordinary positive originals with input depth zero at the comparison cut, arbitrary source depth, and strict finite credit for thirty-nine unchanged originals.

***

The [complete author argument](_proof.md) is recorded at tier 0. No independent review or whole-target proof is asserted. Its finite obligations are replayed by the [[research/g2_original_source_carry/reset_retention/evidence/_index|reset-retention evidence]].

**Dependency roles.** [[theory/g2_divergence/L11554_paid_two_reset_atlas/_index|L11554 supplies the guarded buffer circuit and the original source price]].

The [[research/g2_original_source_carry/reset_retention/_index|whole-source sketch]] states the missing acquisition and same-source continuation inputs.

## How to verify

Read the complete proof and run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g2_original_source_carry/reset_retention/evidence/main.py
```

## Roadmap

Replace finite floors by a condition that uses complete minimality and controls the same selected original through its whole future.
