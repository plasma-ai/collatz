---
name: theory/g0_cycles/L2101_excursion_affine_boundary_equation
desc: "Exact returning-height forcing defect and affine boundary transport, with a conditional closed-target integrality criterion."
tags: []
sources: []
id: L2101
statement: |
  Let H_0,...,H_n be nonnegative integers, alpha_i and
  beta_i=alpha_i+H_(i+1)-H_i positive integers, A=sum alpha_i, and
  2^alpha_i S_(i+1)=3S_i+1+2^H_i. Put
  F=sum_(j<n) 3^(n-1-j)2^(sum_(i<j)alpha_i)(1+2^H_j).
  If H_n=H_0=b, then F=rho(alpha)+2^b rho(beta), and the literal alpha
  trajectory starting at S_0/(1+2^b) ends with defect
  2^b(rho(alpha)-rho(beta))/((1+2^b)2^A) from S_n/(1+2^b).
  For a positive target word v of length n and total B, coefficientwise
  transport of Z=(2^d S-c)/N has
  d'=d+A-B and 2^B c'=3^n c+2^d F-N rho(v).
  In particular, a returning correction with B=A,d'=d,c'=c satisfies
  2^d F=N rho(v)+(2^A-3^n)c.
  For n=t,A=B=a,D=2^a-3^t>0 and S_t=S_0 integral, a closed correction
  with integral d, dyadic c and positive odd N coprime to D gives a positive
  odd integer literal target cycle, of primitive period at most t.
  If the source is a nontrivial positive integer cycle of primitive length 2t
  and total 2a, this decreases primitive period and the target cannot contain 1.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T06:48:30Z
updated: 2026-10-26T06:48:30Z
---

# theory/g0_cycles/L2101_excursion_affine_boundary_equation

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2101_excursion_affine_boundary_equation/_proof|_proof]]: Exact returning-height forcing defect and affine boundary transport, with a conditional closed-target integrality criterion. Argument and limits.

[[theory/g0_cycles/L2101_excursion_affine_boundary_equation/evidence/_index|evidence/]]: Exact finite checks and scope for L2101.

***

The [proof](_proof.md) gives the exact hypotheses and scope.
The [[research/g0_cycles/coupled_height_excursions/_index|coupled excursion argument]] uses this result at its indicated link.

**Standing.** Author-recorded, tier 0. No independent verification is claimed.

**Evidence.** From the repository root run
`uv run --no-sync python wiki/theory/g0_cycles/L2101_excursion_affine_boundary_equation/evidence/main.py`.
The [evidence specification](evidence/_index.md) separates finite checks from the mathematical argument.

## Roadmap

The scoped statement has a complete author argument.
Selection and global closure of a shorter positive integer target remain open in the linked research argument.
