---
name: theory/g0_cycles/L2994_closed_block_palette_spacing
desc: "Incoming and outgoing native classes give paid spacing bounds for closed block palettes and defective words."
tags: []
sources: []
id: L2994
statement: >-
  Let mu be an odd prime and c an odd forcing. A palette of literal blocks V_i(X)=(uX+S_i)/v has common u=mu^K, v=2^A, v!=u, and at least two translations differ. Put g=gcd_i(S_i-S_0), M2=gcd(g,v), Mmu=gcd(g,u), M=M2*Mmu. Every ordinary palette-palette boundary lies in the class x=-S_0/u mod M2 and x=S_0/v mod Mmu. A primitive closed ordinary word of N palette blocks using more than one translation satisfies N-1<(max S_i-min S_i)/(|v-u|M). If N good palette blocks and E exceptional blocks are all contractions with fixed points in a paid interval of width W<M, then N<=E+1. More generally, an incoming block (u_i,v_i,S_i) and outgoing block (u_j,v_j,S_j) force x=S_i/v_i mod u_i and x=-S_j/u_j mod v_j; if a paid boundary interval has width less than every such u_i*v_j for an alphabet of ell good block types, then N-E<=ell^2. These statements require one primitive ordinary closed source and do not assert a uniform useful block partition.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T04:23:05Z
updated: 2026-10-29T04:23:05Z
---

# theory/g0_cycles/L2994_closed_block_palette_spacing

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2994_closed_block_palette_spacing/_proof|_proof]]: Incoming and outgoing native classes give paid spacing bounds for closed block palettes and defective words.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) establishes
the statement at its explicit scope. The positive unit-cycle target remains open.

## How to verify

Read the proof and run from the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/cyclic_lag_minors/residue_circuit_selection/closed_source_images/evidence/main.py
```

[[research/g0_cycles/cyclic_lag_minors/residue_circuit_selection/closed_source_images/evidence/_index|The evidence owner declares the exact inputs, domains, dependencies and limitations]].
All necessary witnesses are retained; cached output is not evidence.

## Roadmap

The stated implication has no open mathematical obligation at author standing.
[[research/g0_cycles/cyclic_lag_minors/residue_circuit_selection/closed_source_images/_index|The selection sketch identifies the remaining uniform source supplier]];
finite successful images and conditional class exclusions do not provide it.
