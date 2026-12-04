---
name: theory/models_computation/L9657_bounded_crude_supplier_counterexample
desc: "A complete 971-letter source defeats bounded crude certificates while retaining a small odd norm."
tags: []
sources: []
id: L9657
statement: |
  There is a primitive positive rational 3x+1 source with K=971, A=1539,
  D=2^1539-3^971>0, gcd(D,rho_0)=1, 409 maximal blocks, every rotation
  greater than 2033 and every maximal-block quotient greater than six.
  On its full 1380-coordinate original list every pair difference is
  nonzero and has {2,3} product norm greater than two. For every odd-sum
  vector of support at most three and coefficient height at most two,
  the crude size sum |v_i|a_i is at least 3^v_3(v.a).
  Nevertheless F=q_970-x_11+x_968 is nonzero, v_2(F)=0, v_3(F)=3,
  and 0<|F|/27<1. An explicit even-sum literal vector has image in (0,1),
  support five, mass below 2^1531 and height below 2^1530.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T17:15:00Z
updated: 2026-10-28T17:31:56Z
---

# theory/models_computation/L9657_bounded_crude_supplier_counterexample

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9657_bounded_crude_supplier_counterexample/_proof|_proof]]: Complete source data, compressed exhaustive coverage, and a surviving literal residual.

***

The [proof](_proof.md) defines the tested families and gives the complete
coverage argument for the compressed finite decision. The retained word,
not a cached verdict, is its mathematical input.

## Standing and verification

Author-recorded, tier 0. The [[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/evidence/_index|exact executable evidence]]
reconstructs the source and reruns the complete decision. No independent
verification or cycle exclusion is claimed.

## Roadmap

This refutes the bounded crude-size supplier, not the weaker norm supplier
or L526. The [[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/_index|source-wide residual sketch]]
retains the ordinary-integral case as an open link.
