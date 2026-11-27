---
name: theory/g0_cycles/L2632_primitive_singular_mass_matrix
desc: "A primitive positive exponent word can have a singular mass matrix, with an explicit kernel of dimension forty-eight."
tags: []
sources: []
id: L2632
statement: |
  In Z/30 set S={0,10,20,1,7,13,19,25}, B_j=1_S(j+2), and let e
  concatenate the thirty blocks (1,1,3+B_(j+1)-B_j). Then e is a
  primitive positive exponent word of counts (90,150), and its mass
  matrix M_ij=2^E_(e^(j))(i) has rational nullity 48. Its trace
  multiplication matrices for p=2,3,5 have nullities 24,0,0 respectively.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T08:44:40Z
---

# theory/g0_cycles/L2632_primitive_singular_mass_matrix

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2632_primitive_singular_mass_matrix/_proof|_proof]]: A primitive positive exponent word can have a singular mass matrix, with an explicit kernel of dimension forty-eight. Argument and scope.

***

The example prevents using primitivity alone to invert a mass matrix. The trace criterion explicitly retains singular compatibility.

**Standing.** Author-recorded proof, tier 0.
No independent examination or Lean warrant is claimed.

**Verification.** Read [_proof.md](_proof.md). The
[[research/g0_cycles/trace_integrality/evidence/_index|shared evidence specifies the exact finite checks and inputs]].
Run `uv run --no-sync python -O wiki/research/g0_cycles/trace_integrality/evidence/main.py` from the repository root.
The written argument, not its finite checks, carries any universal quantifier.

## Roadmap

The stated result is complete at author standing.
The [[research/g0_cycles/trace_integrality/_index|ordinary-source descent sketch]] still needs a
nontrivial literal integer target of smaller original rank.
