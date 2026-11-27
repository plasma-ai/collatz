---
name: theory/spine_potential/L8940_finite_green_polynomial_failures
desc: "Exact source-row counterexamples to specific finite Green-polynomial potentials."
tags: []
sources: []
id: L8940
statement: |
  For the size-renewal transfer P and v of L8933, P^N v is not bounded pointwise by v for each N in {2,4,8,12,14,16,20,24,32}. The exterior comparison D^N v_E<=v_E also fails for N in {2,4,8,12,14}. Thus at each listed full depth no positive scalar multiple of sum_(i=0)^(N-1)P^i v is a finite supersolution u>=v+Pu.
status: proved
tier: 0
depends_on: [L8933]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T02:55:28Z
---

# theory/spine_potential/L8940_finite_green_polynomial_failures

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L8940_finite_green_polynomial_failures/_proof|_proof]]: Proof of L8940: Exact source-row counterexamples to specific finite Green-polynomial potentials.

[[theory/spine_potential/L8940_finite_green_polynomial_failures/evidence/_index|evidence/]]: Complete exact witnesses check for this claim.

***

For the size-renewal transfer P and v of L8933, P^N v is not bounded pointwise by v for each N in {2,4,8,12,14,16,20,24,32}. The exterior comparison D^N v_E<=v_E also fails for N in {2,4,8,12,14}. Thus at each listed full depth no positive scalar multiple of sum_(i=0)^(N-1)P^i v is a finite supersolution u>=v+Pu.

The [complete argument](_proof.md) is author-recorded, tier 0. No independent
verification or Lean warrant is asserted.

## Verification

Read the complete argument and the
[[research/spine_potential/late_source_green/evidence/_index|evidence contract, which distinguishes exact certificates from finite probes]].
From the repository root, run:

```sh
uv run --no-sync python wiki/theory/spine_potential/L8940_finite_green_polynomial_failures/evidence/main.py
```

The finite tests support the specified calculations; the analytic argument
carries every universal quantifier.

## Roadmap

No mathematical obligation remains for the stated scoped result. Its role and
limits in the unresolved no-divergence argument are recorded in the
[[research/spine_potential/late_source_green/_index|source-paid Green sketch]].
