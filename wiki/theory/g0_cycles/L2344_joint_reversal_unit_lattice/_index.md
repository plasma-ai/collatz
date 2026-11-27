---
name: theory/g0_cycles/L2344_joint_reversal_unit_lattice
desc: "A joint reduced conductor and integer reversal-unit lattice on one complete ordinary source."
tags: []
sources: []
id: L2344
statement: |
  Let a positive odd integer 3x+f cycle, f positive odd, have constant
  absolute half-height H>=1, original length 2t and total 2a. Orient its
  half-pairs l>sigma>0. Put B=2^H, C=B^2-1 and let r be its odd reversal
  count. For each block between consecutive reversals let m_i,A_i,R_i
  be its length, exponent total and affine numerator, and T_i=A_i-H.
  Put a0=a-rH, M0=2^a0+3^t and
   g=gcd(2^a-3^t,B+1)*gcd(2^a+3^t,B-1).
  Then g=gcd(M0,C), Omega=C/g, and at every post-reversal cut
  omega_i=(l_i-sigma_i)/2^T_i is an odd positive integer divisible by
  Omega. The positive integers v_i=omega_i/Omega satisfy
   2^(A_i+A_(i+1))*v_(i+1)
   =3^(m_(i-1)+m_i)*v_(i-1)+f*g*R_i.
  Every phase inside block i satisfies l>2^m_i*Omega*v_i and
  sigma>2^m_i*v_i/g. For f=1 these are exactly the complete ordinary
  units K_i/Q of L2339. No bound on their minimum is asserted.
status: proved
tier: 0
depends_on: ["L2339"]
created: 2026-10-27T08:30:00Z
updated: 2026-10-27T11:57:28Z
---

# theory/g0_cycles/L2344_joint_reversal_unit_lattice

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2344_joint_reversal_unit_lattice/_proof|_proof]]: Reduced modulus, exact binary valuation, joint cocycle and positive unit recurrence.

***

**Significance.** The sum and difference guards combine into one reduced modulus, while the positive lattice retains the same original source.

**Dependency roles.** [[theory/g0_cycles/L2339_full_ordinary_kernel_conductor/_index|L2339 identifies the same positive units with the complete kernel conductor]].

**Standing.** Author-recorded, tier 0. The [complete proof](_proof.md) states the source domain and the limits of the conclusion. No independent verification or solution of the constant-height residual is asserted.

**How to verify.** Run from the repository root:
`uv run --no-sync python -O wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/evidence/main.py`.
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/evidence/_index|The evidence contract]] distinguishes exact certificates from finite source diagnostics and identifies every held premise.

## Roadmap

The stated result is established at author standing. [[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/_index|The remaining full-source sketch]] retains actual difference-conditioned sum cancellation and the unbounded repeated-sum branch as open links. [[theory/g0_cycles/L2349_antiperiodic_repeated_row_packing/_index|Complete signed closure and lattice packing]] supplies a stronger uniform necessary count, while its two-copy exchange leaves a mixed-core arithmetic gap.
