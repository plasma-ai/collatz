---
name: theory/g0_cycles/unit_support/L7889_deflation_charge_characters
desc: |
  Two rational characters and an integer congruence give the exact whole-state deflation rank and balanced mean charges.
tags: []
sources: []
id: L7889
statement: |
  For k distinct pairwise-coprime integers n_i>1 prime to 6 and
  positive exponents a_i, consider cyclic ratio columns
  2^a_i*3^(-1)*n_(i+1)/n_i. Put A=sum a_i, alpha=A/k,
  b_i=i*alpha-sum_(h<i) a_h. In coordinates (E,w,g) for
  2^E*3^(-w)*prod n_i^g_i, their rational span is exactly the common
  kernel of L_0=sum g_i and L_1=E-alpha*w+sum b_i*g_i.
  Adjoining changes (0,0,2c) raises rank from k by the rational rank
  of their two-dimensional charges (sum c_i,sum b_i*c_i).
  For an integer aggregate c and prescribed integer length N, the
  whole-state balance equations H_(i-1)-H_i=-2c_i, sum H_i=N have
  an integer solution exactly when sum c_i=0 and
  N+2*sum i*c_i is divisible by k. In that case a.H-alpha*N=2*b.c.
  If g=gcd_i(A-k*a_i), this defect lies in (2g/k)*Z, interpreted
  as {0} when g=0. The statement supplies neither accepted rows nor
  endpoint matching; leaving the rational span is distinct from leaving
  the integer generator lattice.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T23:06:53Z
---

# theory/g0_cycles/unit_support/L7889_deflation_charge_characters

[[theory/g0_cycles/unit_support/_index|..]]

[[theory/g0_cycles/unit_support/L7889_deflation_charge_characters/_proof|_proof]]: Cyclic incidence, its two annihilating characters and exact integer reconstruction determine the charges.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is exact
linear and integer algebra. No independent verification or support-counting
premise is used.

**How to verify.** Read the proof and run the shared evidence from the
repository root:

    uv run --no-sync python wiki/theory/g0_cycles/unit_support/L7888_pell_index_junctions/evidence/main.py

It checks the characters and 129 exact integer systems, including examples
that separate degree balance from dyadic balance and rational solvability
from integer solvability.

## Roadmap

The proposition is complete at author standing. Its application to actual
accepted products and the partial-state costs are explained in
[[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/augmentation_constraints|the deflation supplier analysis]].
