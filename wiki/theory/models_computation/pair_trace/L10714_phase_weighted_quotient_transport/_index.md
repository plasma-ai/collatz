---
name: theory/models_computation/pair_trace/L10714_phase_weighted_quotient_transport
desc: "Actual parity phases give exact divisibility and charged integer-kernel quotient updates."
tags: []
sources: []
id: L10714
statement: |
  Let x_n be one ordinary positive integer shortcut Collatz orbit,
  e_n=x_n mod 2, and o_n=sum_(t<n)e_t. For integers k>=0,M>=1,h>=0,
  define s_j=max_(0<=i<=M)(o_(k+i+j)-o_(k+j)-o_(k+i)+o_k),
  w_(i,j)=3^(s_j+o_(k+i)-o_k-o_(k+i+j)+o_(k+j)),
  and E_(i,j)=e_(k+i+j)w_(i+1,j) for 0<=i<M,0<=j<=h.
  For every f in the integer kernel of E, the integer
  W_0=sum_j f_j 3^s_j x_(k+j) is divisible by 2^M.
  With W_i=sum_j f_j w_(i,j)x_(k+i+j), one has
  2 W_(i+1)=3^e_(k+i) W_i for all 0<=i<M.
  The value-image subgroups under adding a carry row or an endpoint
  column obey the exact quotient formulas in the proof, with all
  phase changes, zero-value lifts and terminal evaluations retained.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T04:08:12Z
updated: 2026-10-29T04:17:02Z
---

# theory/models_computation/pair_trace/L10714_phase_weighted_quotient_transport

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L10714_phase_weighted_quotient_transport/_proof|_proof]]: Phase covariance, subgroup transport and explicit source-six prices separate identities from the supplier.

[[theory/models_computation/pair_trace/L10714_phase_weighted_quotient_transport/evidence/_index|evidence/]]: Saturated phase lattices retain terminal prices and zero-value lifts in exact update tests.

***

The [proof](_proof.md) constructs the phase weights and proves both row and
column update identities. It also gives a fixed-source counterexample to
free contraction of the least weighted generator price: for source six the
image generator doubles from six to twelve while its minimum price rises
from six to thirty. The counterexample does not exclude source-dependent
asymptotic estimates on hypothetical divergent histories.

## Standing and verification

Author-recorded, tier 0. No independent review or Lean warrant is asserted.
[Exact evidence](evidence/_index.md) uses saturated integer kernels and keeps
the original source pair, its whole content, the last column and all phase
prices. Finite lattice reduction produces tested representatives, not
certified least prices except in the explicitly solved source-six case.

These are transport identities, not the missing nonzero-row price estimate.
The full signed-current supplier for L529 remains open.

## Roadmap

The stated identities are closed at author standing. The nonzero-row price
estimate that the signed-current supplier needs remains open.
