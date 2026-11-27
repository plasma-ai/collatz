---
name: theory/g0_cycles/L1120_base_six_boundary_law_obstruction
desc: "Every single digit conservation law in the declared base-six carry table has constant digit densities and constant carry fluxes, even with row parity labels and arbitrary positive geometric column weights."
tags: []
sources: []
id: L1120
statement: |
  Put C_0={-1,0}, C_1={-1,0,1,2}. For p,q in {0,1},
  a,b in {0,...,5}, and k,l in C_p, let a tile mean
  (1+2p)a+k=2b+6l. Each of these 72 parity-labelled tiles
  occurs above the units column in an actual positive integer
  shortcut 3x+1 transition with input parity p and output parity q.
  Fix any real lambda>0. The real functions F_p on {0,...,5}
  and G_pq on C_p satisfying
  F_q(b)-F_p(a)=G_pq(k)-lambda G_pq(l) on every tile are
  exactly F_p(a)=A_p, G_pq(k)=B_pq, with
  A_q-A_p=(1-lambda)B_pq. The solution space has dimension
  five when lambda=1 and two otherwise. Summing these laws
  over a finite digit rectangle with cyclic time gives only
  an identity, independent of all digit and carry values;
  hence this declared class supplies no cycle separator.
status: proved
tier: 0
depends_on: []
created: 2026-10-24T20:57:23Z
updated: 2026-10-24T20:57:23Z
---

# theory/g0_cycles/L1120_base_six_boundary_law_obstruction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1120_base_six_boundary_law_obstruction/_proof|_proof]]: Exact tile realization, elimination of every nonconstant digit and carry potential, and cancellation of the remaining boundary terms.

[[theory/g0_cycles/L1120_base_six_boundary_law_obstruction/evidence/_index|evidence/]]: Exact carry-table realization, rational linear algebra, and signed, forcing and multiplier controls for the declared boundary laws.

***

**Standing.** Author-recorded proof, tier 0. No independent review or Lean
warrant is claimed. The [proof](_proof.md) solves the finite system for every
positive real weight, rather than extrapolating from numerical ranks.

The functions are arbitrary functions on their finite alphabets; they are not
assumed affine in a digit or carry. The class requires the displayed identity
on each tile. It covers geometric column weights, including one and six, and
vertical densities labelled by the parity of their row. It does not classify
inequalities, potentials of longer digit blocks, densities depending on adjacent
carries, or independently prescribed units-boundary functions.

[[research/g0_cycles/base_six_boundary/_index|The boundary route explains the
literal forcing, finite integer support, signed controls, and what a replacement
mechanism would have to add]]. The result obstructs this route's proposed local
conservation supplier, not L526 or all digit arguments.

## Evidence

From the repository root, run:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L1120_base_six_boundary_law_obstruction/evidence/main.py
```

The checker constructs all 72 tiles, realizes each on a positive integer row,
computes exact ranks and nullspaces at weights one and six, and replays the
specified integer and rational controls. The all-weight statement rests on the
written elimination. See the [evidence scope](evidence/_index.md).

## Roadmap

The stated classification is complete at author standing. A longer-block or
inequality-based replacement is outside its scope; the linked route states a
first test without claiming such a replacement exists.
