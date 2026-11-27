---
name: theory/g0_cycles/L2382_offset_norm_detection
desc: "Unrestricted integral offsets detect nonintegrality but do not supply a cycle contradiction."
tags: []
sources: []
id: L2382
statement: |
  For d in {2,3,6}, let S=a+b*sqrt(d), a,b rational with denominators prime
  to six. Then S is not in Z[sqrt(d)] if and only if there is eta in
  Z[sqrt(d)] such that Gamma=S-eta is nonzero and J_6(N(Gamma))<1,
  where J_6(t)=|t|*2^(-v_2(t))*3^(-v_3(t)) for nonzero rational t.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T22:06:20Z
---

# theory/g0_cycles/L2382_offset_norm_detection

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2382_offset_norm_detection/_proof|_proof]]: Unrestricted integral offsets detect nonintegrality but do not supply a cycle contradiction. Argument and exact scope.

***

For an ordinary source, any nonzero expression in Z[sqrt(d)][1/6] has
J_6 of its norm at least one. A successful strict norm certificate must
therefore derive nonvanishing and strictness from the source equations.
Allowing an arbitrary rounding offset only repackages existing
nonintegrality; it is not that missing supplier.

**Standing.** Author-recorded proof, tier 0. No independent verification or Lean warrant is claimed.

**Verification.** Read [_proof.md](_proof.md).

## Roadmap

The stated result is complete at author standing. The [[research/g0_cycles/primitive_parity_bridge/_index|parity-bridge sketch]] retains the missing uniform ordinary-source implication.
