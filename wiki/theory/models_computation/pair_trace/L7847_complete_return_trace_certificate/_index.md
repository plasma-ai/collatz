---
name: theory/models_computation/pair_trace/L7847_complete_return_trace_certificate
desc: "Complete guarded returns give a rational original-source trace envelope and a buffered paid cut; its zero infimum remains target-equivalent."
tags: []
sources: []
id: L7847
statement: |
  For the positive shortcut map and integers N,H>=1, fix the first-exit forest on [1,N].
  Inspect each open root for H steps, certifying its first return, a bounded
  exterior cycle, or an unresolved row. A return is followed internally to
  its next open root q or a closed component. Retain its full affine path
  q=(A*p+B)/Q and multiplier kappa_p=(A*p/(Q*q))^2. Put h=1 on unresolved
  rows, h=0 on certified bounded components and return-graph cycles, and
  h_p=kappa_p*h_q on the other known edges. These prices are rational in [0,1].
  For the first visit tau_y of source y<=N to its open root p, put
  R_(N,H)=1/N+sum_p h_p sum_(y assigned to p)(c_tau_y(y)/p)^2.
  Then H_infinity<=R_(N,H). If P>=N bounds all certified paths and cycles,
  and M=ceil((3P+1)/2), the full paid optimum of L7828 satisfies D_M<=R_(N,H).
  Using L7552 at its retained scope, inf_(N,H) R_(N,H)=0 is equivalent to
  boundedness of every positive orbit. This zero infimum is not asserted.
status: proved
tier: 0
depends_on: [L7552, L7828]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T23:04:13Z
---

# theory/models_computation/pair_trace/L7847_complete_return_trace_certificate

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7847_complete_return_trace_certificate/_proof|_proof]]: Complete argument and precise scope for L7847.

***

The [complete argument](_proof.md) is author-recorded at tier 0.
No independent review or formal verification is claimed.

**Dependency roles.** [[theory/models_computation/pair_trace/L7552_normalized_source_trace/_index|L7552 identifies surviving trace at its finite-completion scope]]; [[theory/models_computation/pair_trace/L7828_paid_escape_characterization/_index|L7828 supplies the full paid optimum and its feasible unaged allocation]].

## Verification

Read the proof with its explicit scope. The
[[research/spine_potential/reachable_pair_potential/boundary_counts/returns/evidence/_index|return evidence provides the exact finite witnesses and reproduction command]].
Finite runs do not prove a universal decay estimate.

## Roadmap

The stated intermediate result is closed at author standing. The
[[research/spine_potential/reachable_pair_potential/boundary_counts/returns/_index|return-flow sketch retains the fixed-source arithmetic gap]].
L529 remains open.
