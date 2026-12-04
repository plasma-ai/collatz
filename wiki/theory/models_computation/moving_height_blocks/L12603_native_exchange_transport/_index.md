---
name: theory/models_computation/moving_height_blocks/L12603_native_exchange_transport
desc: |
  L12603: Exact native source-word exchanges admit simultaneous supplier sharing and signed edge-energy bounds with an explicit residual.
tags: []
sources: []
id: L12603
statement: |
  Use the unchanged core A_h, proper reveal moments M_r and original-carry
  Y_r defined by L12337 and L12338. Join two original sources if their first
  h-bit parity words exchange a one and zero at positions at least one,
  with both sources admitted to A_h. This graph is recovered exactly by
  x(w)=2^h+[-3^(-k)C(w) mod 2^h], where
  C(w)=sum_(i:w_i=1)3^(k-1-nu_i)2^i.
  At any reveal depth, for either d=M_r-M_(r-1) or d=Y_r-Y_(r-1), put
  D_u=d(u)>0, S_v=-d(v)>0, L_v=sum_(u~v)D_u and
  rho_u=sum_(v~u)S_v/L_v. Then there is a simultaneous feasible flow
  leaving R_split=sum_u D_u(1-rho_u)_+ unpaid, and
  (sum_(x in A_h)d(x))_+<=R_split.
  Alternatively put N_u=sum_(v~u)S_v, mu_uv=D_u*S_v/N_u,
  nu_uv=D_u*S_v/L_v, I=isolated positive demand,
  A=sum mu, B=sum nu and J=sum sqrt(mu*nu).
  The feasible flow min(mu,nu) leaves at most
  I+(A-B+sqrt((A+B)^2-4J^2))/2 unpaid.
  These are exact finite-graph identities for each h and reveal depth;
  no uniform bound on their sums over depths is asserted.
status: proved
tier: 0
depends_on: [L12337, L12338]
created: 2026-10-29T11:29:23Z
updated: 2026-10-29T11:29:23Z
---

# theory/models_computation/moving_height_blocks/L12603_native_exchange_transport

[[theory/models_computation/moving_height_blocks/_index|..]]

[[theory/models_computation/moving_height_blocks/L12603_native_exchange_transport/_proof|_proof]]: L12603: Exact author argument with original-source scope and remaining limitations.

***

**Standing.** Author-recorded, tier 0. No independent review or formal
verification is asserted.

**Proof.** [The scoped argument](_proof.md) retains the original sources,
heights, carries and native membership.

**Evidence.** Run from the repository root:

```sh
uv run --no-sync python wiki/research/moving_height_block_potential/source_carry_phase/native_transport/evidence/main.py
```

The [[research/moving_height_block_potential/source_carry_phase/native_transport/evidence/_index|shared evidence contract]]
states the finite scope, arithmetic, dependencies and runtime. It
regenerates all checked populations and keeps checks active under
Python optimization. The unbounded statements rely on the written
arguments, not on finite extrapolation.

## Roadmap

The supplier denominators include all native competing demands, so
capacity overlap is accounted for. The remaining sufficient input is a
uniform bound on the weighted residual for every h>=71, separately for
the moment or full-carry allowance. The
[[research/moving_height_block_potential/source_carry_phase/native_transport/finite_payments|finite payments]]
do not provide this estimate. Original heights, both first-block
families, later AW and pointwise TAIL remain unchanged.
