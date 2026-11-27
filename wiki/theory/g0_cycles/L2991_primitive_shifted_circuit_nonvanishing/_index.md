---
name: theory/g0_cycles/L2991_primitive_shifted_circuit_nonvanishing
desc: "A residue circulation with two odd edges and its next shift are jointly nonzero on a primitive ordinary cycle, with exact divisor losses."
tags: []
sources: []
id: L2991
statement: >-
  Let mu be an odd prime, c an odd integer, and x_i a primitive ordinary cycle of the shortcut map with 2x_(i+1)=(1+(mu-1)b_i)x_i+c*b_i and b_i=x_i mod 2. Fix actual phases, distinct modulo the primitive period, and their residue graph modulo 2^h and mu^t, where h>=1 and t>=0. Let d_i be an integer circulation whose odd support is exactly two phases p,q with coefficients +1,-1. Put F=sum d_i*x_i, Fplus=sum d_i*x_(i+1), O=x_p-x_q and M=2^h*mu^t. Then 2Fplus=F+(mu-1)O, O is nonzero, and F,Fplus cannot both vanish. If v_p,v_q are the right residues, M divides F, M_O=2^h*gcd(mu^t,v_p-v_q) divides O, and gcd(M/2,((mu-1)/2)*M_O) divides Fplus. For prescribed odd edges with a common left endpoint, such circulations exist exactly when their right endpoints are connected in the even-edge subgraph; every solution is one connecting path plus an integral even circulation. A paid strict height bound for both forms therefore excludes the source. No uniform context, height or circulation supplier is asserted.
status: proved
tier: 0
depends_on: [L2988]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T23:34:23Z
---

# theory/g0_cycles/L2991_primitive_shifted_circuit_nonvanishing

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2991_primitive_shifted_circuit_nonvanishing/_proof|_proof]]: Two odd edges provide joint nonvanishing; even paths parameterize all preserving circulations and expose the transported divisors.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) establishes
the stated conditional exclusion and the circulation construction. It
does not settle the positive unit-cycle target.

The argument uses a single ordinary primitive source to exclude a
repeated phase label. Its residue congruences, shifted affine rows and
both cyclic seams must describe that same source. Literal clearing changes
the forcing as well as both degree-one forms.

## How to verify

Read the proof and run:

```sh
uv run --no-sync python wiki/research/g0_cycles/cyclic_lag_minors/residue_circuit_selection/source_nonvanishing/evidence/main.py
```

[[research/g0_cycles/cyclic_lag_minors/residue_circuit_selection/source_nonvanishing/evidence/_index|The evidence owner specifies the finite domains and native controls]].
The written proof supplies the universal implication; finite tests do not
supply a uniform selector or independent verification.

## Roadmap

The stated implication has no open mathematical obligation at author
standing. [[research/g0_cycles/cyclic_lag_minors/residue_circuit_selection/source_nonvanishing/_index|The connected selection sketch]] retains the unknown uniform paid-height supplier.
