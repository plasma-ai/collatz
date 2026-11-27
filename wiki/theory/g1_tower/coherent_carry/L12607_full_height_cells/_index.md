---
name: theory/g1_tower/coherent_carry/L12607_full_height_cells
desc: A fixed source ceiling gives nested full-height suffix cells, an exact original-residue test, and the complete boundary payment.
tags: []
sources: []
id: L12607
statement: |
  For an infinite binary word w and an integer H>=1, set S_N=sum_{i<N}w_i,
  T_0=0, T_{N+1}=3^{w_N}T_N+w_N 2^N, C_N=3^{S_N}H+T_N+2^N,
  L_N=ceil(log_2 C_N), and ell_N=L_N-N. Let rho_N be the least
  source residue modulo 2^{ell_N} of w[N:L_N], let R_N be that of
  w[0:L_N], and set f_N=(2^N rho_N-T_N)/3^{S_N}.
  Then ell_N>=1, L_N is nondecreasing and unbounded, and
  f_N is an integer in [1,H] if and only if R_N is in [1,H].
  With a=w_N and delta=L_{N+1}-L_N, the suffix extension digit v and
  discarded quotient k defined in the proof obey 0<=v<2^delta,
  k=0 for a=0, and k in {0,1,2} for a=1, and
  f_{N+1}-f_N=(2^{L_N}/3^{S_N})v-(2^{L_{N+1}}/3^{S_{N+1}})k.
  If both adjacent f values belong to the real interval [1,H], either
  they coincide and v=k=0, or a=1 and f_{N+1} has reduced denominator
  exactly 3^{S_{N+1}}, strictly larger than that of f_N.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T16:53:56Z
updated: 2026-10-29T16:53:56Z
---

# theory/g1_tower/coherent_carry/L12607_full_height_cells

[[theory/g1_tower/coherent_carry/_index|..]]

[[theory/g1_tower/coherent_carry/L12607_full_height_cells/_proof|_proof]]: Derivation of nested source-height precision, exact integer survival, and the denominator price of a changing suffix cell.

***

**Standing.** Author-recorded proof, tier 0. The [proof](_proof.md)
includes the extension and discarded-quotient prices. No independent
review is recorded.

The [[research/spine_potential/g1_tower_kill_l527/coherent_carry/_index|complete-word carry sketch]]
uses this identity to locate the remaining arithmetic supplier. Integer
survival is exactly the original source-residue test at a later nested
precision; the claim does not prove that H1 forces its failure.
[[theory/g1_tower/coherent_carry/L12608_real_cell_integrality/_index|L12608 refutes replacing integer survival by real interval survival]].

## How to verify

Read the proof and the [[research/spine_potential/g1_tower_kill_l527/coherent_carry/evidence/_index|finite coverage and exact controls]].
From the repository root, run:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/coherent_carry/evidence/main.py
```

## Roadmap

The stated identity is complete. An H1-forced nonzero boundary event
requires the open lower supplier in the linked sketch.
