---
name: theory/g0_cycles/L2102_changing_height_floor_return
desc: "A weighted ordinary-value potential strictly decreases on a height reversal whose difference outputs lie below the minimum height forcing."
tags: []
sources: []
id: L2102
statement: |
  Let n>=1 and let x_i,y_i (0<=i<=n) be positive odd integer paired
  trajectories satisfying 2^e_i x_(i+1)=3x_i+1 and
  2^f_i y_(i+1)=3y_i+1, with positive exponents e_i,f_i and signed
  heights h_(i+1)=h_i+f_i-e_i.
  Suppose h_i=H_i>0 for i<n and h_n=-H_n<0. Put
  U_i=x_i-2^H_i y_i for i<n and U_n=2^H_n x_n-y_n,
  alpha_i=e_i for i<n-1 and alpha_(n-1)=e_(n-1)-H_n,
  beta_i=alpha_i+H_(i+1)-H_i. Assume U_0=r>0, U_n=-s<0,
  and r+2s<L_*=min_(i<n)(2^H_i-1).
  Then alpha,beta are positive, alpha_(n-1)>H_(n-1), and, for
  A=sum alpha_i, mu=3^n/2^A, R=rho(alpha),
  mu<1/2 and 2^H_n x_n=mu(2^H_0 y_0+r)+R/2^A<2^H_0 y_0.
  The heights need not be constant. If every segment of an even-even source
  cycle with its actual half-discrepancy heights
  between successive height-sign reversals meets these hypotheses and has no
  zero phase, its half-periodic potential P=(S-sign(h)U)/2 strictly decreases
  around a return, which is impossible.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T06:48:30Z
updated: 2026-10-26T06:48:30Z
---

# theory/g0_cycles/L2102_changing_height_floor_return

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2102_changing_height_floor_return/_proof|_proof]]: A weighted ordinary-value potential strictly decreases on a height reversal whose difference outputs lie below the minimum height forcing. Argument and limits.

[[theory/g0_cycles/L2102_changing_height_floor_return/evidence/_index|evidence/]]: Exact finite checks and scope for L2102.

***

The [proof](_proof.md) gives the exact hypotheses and scope.
The [[research/g0_cycles/coupled_height_excursions/_index|coupled excursion argument]] uses this result at its indicated link.

**Standing.** Author-recorded, tier 0. No independent verification is claimed.

**Evidence.** From the repository root run
`uv run --no-sync python wiki/theory/g0_cycles/L2102_changing_height_floor_return/evidence/main.py`.
The [evidence specification](evidence/_index.md) separates finite checks from the mathematical argument.

## Roadmap

The scoped statement has a complete author argument.
Selection and global closure of a shorter positive integer target remain open in the linked research argument.
