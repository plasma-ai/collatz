---
name: theory/g0_cycles/L2641_two_letter_state_residual
desc: "A two-letter source determines its full interpolation residual from each actual state and constrains its period by a second exact order."
tags: []
sources: []
id: L2641
statement: |
  Let a positive odd integer 3x+b cycle, b odd and nonzero, have primitive
  word e using both 1 and 1+H, H>=2. Put K=len(e), A=sum(e), D=2^A-3^K,
  B=2^H-1, E=abs(D)/gcd(abs(D),abs(b)), and
  W=sum_(e_i=1) 2^(sum_(j<i)e_j)*3^(K-1-i). Then
  Q=E/gcd(E,W)=B/gcd(B,x_i+b) for every phase, Q|B, gcd(Q,3)=1,
  and ord_Q(2*3^(-1))|K, with ord_1=1. For 0<h<H, set r_i=h if e_i=1
  and r_i=0 otherwise. The target word v_i=e_i+r_i-r_(i+1) is integral
  exactly when Q|2^h-1, and then lowers the maximum with positive
  literal rows. Writing J=B/Q, the integers z_i=(x_i+b)/(2J) satisfy
  2*z_(i+1)=3*z_i with z_i even when e_i=1, and
  2^(H+1)*z_(i+1)=3*z_i+b*Q with z_i odd when e_i=1+H.
  A least nontrivial ordinary 3x+1 source is therefore excluded when
  H=2 or H=6, and also whenever gcd(K,A)=1 and 2<=H<=29.
status: proved
tier: 0
depends_on: [L2638]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T14:26:00Z
---

# theory/g0_cycles/L2641_two_letter_state_residual

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2641_two_letter_state_residual/_proof|_proof]]: A two-letter source determines its full interpolation residual from each actual state and constrains its period by a second exact order. Proof and scope.

***

The formula replaces a free modular parameter by the phase-invariant gcd
of an actual source state. It supplies intermediate targets in the stated
cases and isolates the fixed-forcing residual that remains.

**Standing.** Author-recorded proof, tier 0. No independent examination
or Lean warrant is claimed. The universal ordinary-source supplier and
L526 remain open.

**Verification.** Read [_proof.md](_proof.md), then run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/trace_integrality/source_arithmetic/evidence/main.py
```

The [[research/g0_cycles/trace_integrality/source_arithmetic/evidence/_index|shared exact evidence]] states the complete
finite domains and controls. The written argument supplies each reduction
from an unbounded source to the finite arithmetic; the checker does not
infer such reductions from a census.

## Roadmap

The proposition is complete at author standing. The
[[research/g0_cycles/trace_integrality/source_arithmetic/_index|source-arithmetic sketch]] records the remaining
ordinary target-existence problem and the tested repairs.
