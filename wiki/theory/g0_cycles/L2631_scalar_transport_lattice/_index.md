---
name: theory/g0_cycles/L2631_scalar_transport_lattice
desc: "Scalar-integral signed amplitudes pull back to one source-independent congruence lattice in a nonsingular fixed cell."
tags: []
sources: []
id: L2631
statement: |
  Let an integer mx+b cycle have a positive exponent word e of counts
  (K,A), where m>1 and b are odd integers, b!=0, and D=2^A-m^K!=0.
  Set M_ij=2^E_(e^(j))(i) and h_i=m^(K-1-i). For every rational c,d
  with M c=d, x^T c=(b/D)h^T d. If M is nonsingular, the integer
  vectors d with x^T M^(-1)d integral are exactly
  {d in Z^K : h^T d=0 mod N}, of index N=|D|/gcd(|D|,|b|).
  For K=pt,A=pa and d=d(V^p), scalar integrality is exactly
  (2^a-m^t) dividing b*rho_V(m).
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T08:44:40Z
---

# theory/g0_cycles/L2631_scalar_transport_lattice

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2631_scalar_transport_lattice/_proof|_proof]]: Scalar-integral signed amplitudes pull back to one source-independent congruence lattice in a nonsingular fixed cell. Argument and scope.

***

This is a certificate of evaluated integrality, not an existence theorem for a shorter ordinary target.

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
