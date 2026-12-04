---
name: theory/models_computation/L9930_power_family_continuation
title: "Exact finite continuations of a power-linked creation family"
desc: "An ordinary Mersenne source has a forced second core but can realize every finite odd-start suffix after it."
tags: []
sources: []
id: "L9930"
statement: "For every odd k>=3, the complete core of m=2^k-1 is z=(3^k-1)/2, of weight k+1. With r=v2(k+1), the next core is v=(3^(k+1)-1)/2^(r+2), of odd length 1 and even length r, and v<z. For odd s>=3 and k=2s-1, v=(9^s-1)/8. The map f(s)=(9^s-1)/8 satisfies v2(f(a)-f(b))=v2(a-b) for distinct nonnegative integers a,b and permutes residues modulo every 2-power. Every finite parity word beginning with 1 occurs after these two cores for some ordinary positive source m, with no premature halt. Consequently every exact next odd/even pair (K,A), K,A>=1, is realizable in this same family; this is a finite-word assertion, not an infinite ordinary survivor."
status: proved
tier: 0
depends_on: ["L9916"]
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T05:00:56Z
---

# Exact finite continuations of a power-linked creation family

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9930_power_family_continuation/_proof|_proof]]: An ordinary Mersenne source has a forced second core but can realize every finite odd-start suffix after it.

***

**Statement.** For every odd k>=3, the complete core of m=2^k-1 is z=(3^k-1)/2, of weight k+1. With r=v2(k+1), the next core is v=(3^(k+1)-1)/2^(r+2), of odd length 1 and even length r, and v<z. For odd s>=3 and k=2s-1, v=(9^s-1)/8. The map f(s)=(9^s-1)/8 satisfies v2(f(a)-f(b))=v2(a-b) for distinct nonnegative integers a,b and permutes residues modulo every 2-power. Every finite parity word beginning with 1 occurs after these two cores for some ordinary positive source m, with no premature halt. Consequently every exact next odd/even pair (K,A), K,A>=1, is realizable in this same family; this is a finite-word assertion, not an infinite ordinary survivor.

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) and
finite checks have no independent examination or Lean verification.
This statement does not prove the Collatz conjecture.

**How to verify.** Read the proof, including its dependency scope,
and run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/nonlinear_divisibility_reserves/compatible_continuations/evidence/main.py
```

The checks use exact integers and rational arithmetic and remain active
under `python -O`. Infinite conclusions use the written proofs, not
finite testing. The published theorem used by L9931 is an explicit
external premise, not verified by this evidence.

## Roadmap

The stated result is closed at author standing. The
[[research/models_computation/nonlinear_divisibility_reserves/compatible_continuations/_index|research sketch retains the all-input payment gap and separate block obligations]].
