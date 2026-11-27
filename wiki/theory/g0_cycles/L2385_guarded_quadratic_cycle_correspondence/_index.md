---
name: theory/g0_cycles/L2385_guarded_quadratic_cycle_correspondence
desc: "Guarded odd-total cycles over Z[sqrt(2)] are exactly the constant-half-height ordinary subclass."
tags: []
sources: []
id: L2385
statement: |
  Let pi=sqrt(2). Primitive positive cycles of z -> (3z+1)/pi^n on pi-units
  of Z[pi], with exact n=v_pi(3z+1)>=2 at every phase and odd total N,
  correspond, up to cyclic anchoring, to primitive nontrivial positive
  ordinary 3x+1 cycles with K=2r, A=N odd and
  abs(sum of any r successive exponents - A/2)=1/2. Here r is the
  quadratic cycle's primitive period. The correspondence preserves the
  original ordinary period 2r; it is not a shorter ordinary target.
status: proved
tier: 0
depends_on: [L2380]
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T22:06:20Z
---

# theory/g0_cycles/L2385_guarded_quadratic_cycle_correspondence

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2385_guarded_quadratic_cycle_correspondence/_proof|_proof]]: Guarded odd-total cycles over Z[sqrt(2)] are exactly the constant-half-height ordinary subclass. Argument and exact scope.

***

The guarded cycle-exclusion question remains open. A positive quadratic
five-cycle with valuation word (3,1,1,8,3) refutes removal of the guard,
but has even total and does not refute the stated correspondence.

**Dependency role.** [[theory/g0_cycles/L2380_quadratic_half_clock/_index|L2380 supplies the K-clock half-coordinate recurrence]].

**Standing.** Author-recorded proof, tier 0. No independent verification or Lean warrant is claimed.

**Verification.** Read [_proof.md](_proof.md). Run `uv run --no-sync python -O wiki/research/g0_cycles/primitive_parity_bridge/evidence/main.py` from the repository root. The [[research/g0_cycles/primitive_parity_bridge/evidence/_index|exact evidence]] states its finite domain and limitations.

## Roadmap

The stated result is complete at author standing. The [[research/g0_cycles/primitive_parity_bridge/_index|parity-bridge sketch]] retains the missing uniform ordinary-source implication.
