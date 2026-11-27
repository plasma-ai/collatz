---
name: theory/spine_potential/L8935_finite_potential_source_consumer
desc: "A non-strict finite-depth comparison pays every fixed source future, including all cycle tails."
tags: []
sources: []
id: L8935
statement: |
  Let P,D,v,R,L_n be as in L8933, with core C={1,2} and exterior E={3,4,...}. If D^16 v_E<=v_E pointwise, then there exists a strictly positive summable u>=v with P^16 u<=u, and every fixed positive integer m has sum_(j>=0)L_(16j)(m)<infinity. Consequently every positive integer has a coefficient prefix below one, and the author-recorded bridge L6001 implies L529 at its recorded qualifications.
status: proved
tier: 0
depends_on: [L8933, L6001]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T05:32:25Z
---

# theory/spine_potential/L8935_finite_potential_source_consumer

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L8935_finite_potential_source_consumer/_proof|_proof]]: Proof of L8935: A non-strict finite-depth comparison pays every fixed source future, including all cycle tails.

***

Let P,D,v,R,L_n be as in L8933, with core C={1,2} and exterior E={3,4,...}. If D^16 v_E<=v_E pointwise, then there exists a strictly positive summable u>=v with P^16 u<=u, and every fixed positive integer m has sum_(j>=0)L_(16j)(m)<infinity. Consequently every positive integer has a coefficient prefix below one, and the author-recorded bridge L6001 implies L529 at its recorded qualifications.

The [complete argument](_proof.md) is author-recorded, tier 0. No independent
verification or Lean warrant is asserted.
Its hypothesis is [[theory/spine_potential/L8936_nonstrict_exterior_comparison/_index|refuted by an exterior single source]].
The conditional theorem supplies no unconditional no-divergence conclusion.

## Verification

Read the complete argument and the
[[research/spine_potential/late_source_green/evidence/_index|evidence contract, which distinguishes exact certificates from finite probes]].
From the repository root, run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/evidence/main.py
```

The finite tests support the specified calculations; the analytic argument
carries every universal quantifier.

## Roadmap

No mathematical obligation remains for the stated scoped result. Its role and
limits in the unresolved no-divergence argument are recorded in the
[[research/spine_potential/late_source_green/_index|source-paid Green sketch]].
