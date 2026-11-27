---
name: theory/g0_cycles/L12284_component_forcing_lattice
desc: "A component-relative forcing gives complete native feasibility and nonvanishing."
tags: []
sources: []
id: L12284
statement: >-
  Let mu be 3 or 5, c a nonzero odd integer, and w a nonempty
  positive exponent word. Let f,T,S_c be as in L12281, and let h
  be a monic irreducible integer factor of f of degree d. Put R=Z[X]/(h),
  gamma=T mod h and s=S_c mod h. Choose i with s_i nonzero and set
  lambda(u)=[X^i]((X-mu)u mod h). Let I_2 be a full Z_2 lattice
  contained in R tensor Z_2 and E a nonnegative integer such that
  v_2 N_h(u)>=E for each nonzero u in I_2. An integer P in R with
  lambda(P)=0, gamma-P in I_2 and (gamma-P)/gamma in R tensor Z_mu
  exists if and only if s_i belongs to lambda(I_2). The complete
  solution set is an affine sublattice of the integer kernel of lambda.
  Each such U=gamma-P is nonzero and satisfies v_2 N_h(U)>=E
  and v_mu N_h(U)>=v_mu N_h(gamma). No height assertion is made.
status: proved
tier: 0
depends_on: [L12281]
created: 2026-10-29T14:40:00Z
updated: 2026-10-29T14:51:49Z
---

# theory/g0_cycles/L12284_component_forcing_lattice

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L12284_component_forcing_lattice/_proof|_proof]]: A component-relative forcing gives complete native feasibility and nonvanishing.

***

Author-recorded, tier 0. The [proof](_proof.md) uses
[[theory/g0_cycles/L12281_closed_cofactor_scope/_index|the closing identity]].
It supplies no uniform strict height for an ordinary positive source.

## How to verify

Read the proof and run from the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/cyclic_lag_minors/affine_row_norms/evidence/main.py
```

[[research/g0_cycles/cyclic_lag_minors/affine_row_norms/component_selection|The
component construction]] retains exact examples and clearing charges.

## Roadmap

The stated interface has no open obligation at author standing. The
[[research/g0_cycles/cyclic_lag_minors/affine_row_norms/_index|source-wide
sketch]] leaves selection and strict paid height open.
