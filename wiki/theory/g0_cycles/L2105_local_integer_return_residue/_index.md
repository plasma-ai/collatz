---
name: theory/g0_cycles/L2105_local_integer_return_residue
desc: "The complete ordinary-integer lift class of a fixed height return gives an exact least-representative descent criterion."
tags: []
sources: []
id: L2105
statement: |
  Let n>=1, H_0,...,H_n be nonnegative integers, H_0,H_n>0, alpha_i>=1,
  beta_i=alpha_i+H_(i+1)-H_i>=1, alpha_(n-1)>H_(n-1), and
  2^alpha_i U_(i+1)=3U_i-(2^H_i-1), where U_i are integers odd at
  positive H_i and even at H_i=0, U_0=r>0 and U_n=-s<0.
  Put e_i=alpha_i for i<n-1, e_(n-1)=alpha_(n-1)+H_n,
  f_i=beta_i for i<n-1, f_(n-1)=alpha_(n-1)-H_(n-1), F=sum f_i,
  m=F+H_n+1. The positive ordinary integer paired lifts with
  x_0=2^H_0 Y_0+r, y_0=Y_0, exact source words e,f, and
  y_n=2^H_n x_n+s have exactly the initial light values
  Y_0=b+q2^m (q>=0), where b is the unique odd representative in [1,2^m)
  of (2^F(s+2^H_n)-rho(f))(3^n)^(-1) modulo 2^m.
  Put A=sum alpha_i, nu=3^n/2^(A+H_n-H_0),
  eta=(3^n r+rho(alpha))/2^(A+H_n), and b_3=b if b>=3, b+2^m otherwise.
  If nu<1, every such lift with Y_0>=3 has x_n<Y_0 if and only if
  b_3>eta/(1-nu). This is a criterion for a fixed segment, not for source closure.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T06:48:30Z
updated: 2026-10-26T08:59:22Z
---

# theory/g0_cycles/L2105_local_integer_return_residue

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2105_local_integer_return_residue/_proof|_proof]]: The complete ordinary-integer lift class of a fixed height return gives an exact least-representative descent criterion. Argument and limits.

[[theory/g0_cycles/L2105_local_integer_return_residue/evidence/_index|evidence/]]: Exact finite checks and scope for L2105.

***

The [proof](_proof.md) gives the exact hypotheses and scope.
The [[research/g0_cycles/coupled_height_excursions/_index|coupled excursion argument]] uses this result at its indicated link.

**Standing.** Author-recorded, tier 0. No independent verification is claimed.

**Evidence.** From the repository root run
`uv run --no-sync python wiki/theory/g0_cycles/L2105_local_integer_return_residue/evidence/main.py`.
The [evidence specification](evidence/_index.md) separates finite checks from the mathematical argument.

## Roadmap

The scoped statement has a complete author argument.
[[theory/g0_cycles/L2106_integer_zero_height_return/_index|The integer zero-height return theorem proves its descent threshold]]
when both endpoint differences are in the small-seed range, even through zero.
Selection and global closure of a shorter positive integer target remain open in the linked research argument.
