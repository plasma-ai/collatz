---
name: theory/spine_potential/L8939_complete_small_endpoint_rows
desc: "Exact complete rows through endpoint 40, with an analytic infinite-source remainder."
tags: []
sources: []
id: L8939
statement: |
  For D and v of L8933, every complete infinite-source row satisfies (D^16 v_E)(y)/v(y)<1/2 for all integers 3<=y<=40. For arbitrary integers N>=1 and M>=1 the omitted-source row is at most y^(1/4)[6M+1-A(M)]/M^(3/2), where A(M)=M+sum_(j>=1)2^(j-1)floor((M+1)/3^j).
status: proved
tier: 0
depends_on: [L8933]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T02:55:28Z
---

# theory/spine_potential/L8939_complete_small_endpoint_rows

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L8939_complete_small_endpoint_rows/_proof|_proof]]: Proof of L8939: Exact complete rows through endpoint 40, with an analytic infinite-source remainder.

[[theory/spine_potential/L8939_complete_small_endpoint_rows/evidence/_index|evidence/]]: Complete exact rows check for this claim.

***

For D and v of L8933, every complete infinite-source row satisfies (D^16 v_E)(y)/v(y)<1/2 for all integers 3<=y<=40. For arbitrary integers N>=1 and M>=1 the omitted-source row is at most y^(1/4)[6M+1-A(M)]/M^(3/2), where A(M)=M+sum_(j>=1)2^(j-1)floor((M+1)/3^j).

The [complete argument](_proof.md) is author-recorded, tier 0. No independent
verification or Lean warrant is asserted.

## Verification

Read the complete argument and the
[[research/spine_potential/late_source_green/evidence/_index|evidence contract, which distinguishes exact certificates from finite probes]].
From the repository root, run:

```sh
uv run --no-sync python wiki/theory/spine_potential/L8939_complete_small_endpoint_rows/evidence/main.py
```

The finite tests support the specified calculations; the analytic argument
carries every universal quantifier.

## Roadmap

No mathematical obligation remains for the stated scoped result. Its role and
limits in the unresolved no-divergence argument are recorded in the
[[research/spine_potential/late_source_green/_index|source-paid Green sketch]].
