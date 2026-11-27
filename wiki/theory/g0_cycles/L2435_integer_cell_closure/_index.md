---
name: theory/g0_cycles/L2435_integer_cell_closure
desc: "Exact residue cells and all backward-cut rank constraints give a finite feasibility test; singleton anchors give a precise ordinary-closure criterion."
tags: []
sources: []
id: L2435
statement: |
  Fix a positive rational odd-unit Collatz word a_j>=1 of period K
  and exponent sum A, with normalized source c_j=2^L_j x_j,
  nonnegative integer L_j, and rows
  2^s_j c_(j+1)=3c_j+2^L_j, where
  s_j=a_j+L_j-L_(j+1) are nonnegative integers.
  Suppose C<=c_j<2C and the c_j are distinct, with rank order pi.
  Define (T u)_j=(2^s_j u_(j+1)-2^L_j)/3.
  Let B_0 be the integer vectors in that band and strict rank order
  with v2(u_j)=L_j, and B_ell={u:T^t u in B_0 for 0<=t<=ell}.
  Every B_ell admits a complete finite test by monotone propagation
  of its exact integer residue cells, individual intervals and
  predecessor-rank inequalities. If a nonempty set S of coordinate
  projections of B_ell each has size at most one, and G is the
  largest cyclic forward gap between S, then B_(ell+G-1) has size
  at most one, and B_(ell+G) is nonempty if and only if the given
  source is an ordinary integer cycle. The condition
  2^(L_j+1)3^ell>=C is sufficient for j to be such an anchor.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T09:30:06Z
---

# theory/g0_cycles/L2435_integer_cell_closure

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2435_integer_cell_closure/_proof|_proof]]: Full past residues, exact inverse inequalities and anchor propagation prove the finite closure criterion.

[[theory/g0_cycles/L2435_integer_cell_closure/cells|cells]]: Canonical full-clock coordinates, exact rank-cell separations, and long rational anchor gaps delimit the finite closure criterion.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) retains
the same complete cyclic word in every inverse row. It gives a finite
test and an exact closure criterion, not a uniform exclusion or a
bound on the gap G. A [normalization and separation account](cells.md)
explains the canonical domain and the strict improvements over scalar
capacity and single-cut rank tests.

**How to verify.** Read both pages and run, from the repository root,
`uv run --no-sync python wiki/research/g0_cycles/integer_return_cells/evidence/main.py`.
It checks the frozen separating words, every successful inverse vector,
long anchor gaps and the ordinary signed and multiplier controls.

## Roadmap

The finite criterion is proved. The
[[research/g0_cycles/integer_return_cells/_index|remaining return-cell problem]]
is to exclude feasible ordinary sources uniformly, or to shorten the
required extension using extra consequences of one closed source.
Neither finite feasibility nor a singleton coordinate alone proves closure.
