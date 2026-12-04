---
name: theory/models_computation/L9652_s_adic_residual_compilation
desc: "An S-adic norm certificate compiles to a literal even residual with explicit costs."
tags: []
sources: []
id: L9652
statement: |
  Let w be a complete positive 3x+1 exponent word, D=2^A-3^K>0,
  and let a be all rotations rho_i/D together with every maximal-block
  quotient (x_s+1)/2^k. Their original numerators n_j are odd.
  The integer image of this list is (g/D) Z, where g=gcd(D,rho_0).
  For nonzero y=N/D define sigma(y)=|y|_infinity |y|_2 |y|_3.
  Every integral source has sigma(y)>=1 for every nonzero integer
  coefficient image. If w has an exponent-one edge and c.n=M s>0,
  where M=2^a 3^b and 0<s<D is prime to six, a centered inverse m of
  M modulo D and k=(mM-1)/D give v=(1+ks)u-mc, with u=(-3,2)
  on that edge. Then v has even coefficient sum and v.a=1-s/D in (0,1).
  Its mass is at most 5|1+ks|+|m| ||c||_1, its height at most
  3|1+ks|+|m| ||c||_infinity, and its support at most support(c)+2.
  Moreover |m|<D/2 and |k|<=M/2+1/D.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T13:33:53Z
updated: 2026-10-28T13:33:53Z
---

# theory/models_computation/L9652_s_adic_residual_compilation

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9652_s_adic_residual_compilation/_proof|_proof]]: Exact argument, source conventions, coefficient costs and limits.

***

The [proof](_proof.md) gives the hypotheses, complete argument and limitations.

## Standing and verification

Author-recorded, tier 0. No independent examination or Lean construction is
claimed. The [[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/evidence/_index|exact author evidence]] checks the stated finite
reductions, retained sources and costs; it does not verify L526. Run from the
repository root:

```sh
uv run --no-sync python wiki/research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/evidence/main.py
```

For the noncomputational parts, read the complete proof; finite replay does
not replace its unbounded argument.

## Roadmap

The stated result is proved at author standing. The
[[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/_index|combined sparse-supplier sketch]] retains the unresolved
ordinary-cycle case and the precise role of this result.
