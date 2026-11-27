---
name: theory/models_computation/pair_trace/L7784_realizer_bit_bound
desc: "An open realizer bit bound would give a uniform original-source Laplace bound at one fixed scale."
tags: []
sources: []
id: L7784
statement: |
  For every n>=0 and x>=1 in the positive shortcut Collatz map,
  let h_n(x)=max{o_n(m):m>=1,T^n(m)=x}, U_n(x)=3^{h_n(x)}/2^n,
  eta_n(x)=x/U_n(x), and j_n(h)=max(0,ceil(log_2(3^h/2^n))).
  Then eta_n(x)>=j_n(h_n(x)).
status: open
depends_on: []
created: 2026-10-28T01:26:30Z
updated: 2026-10-28T01:34:39Z
---

# theory/models_computation/pair_trace/L7784_realizer_bit_bound

[[theory/models_computation/pair_trace/_index|..]]

***

The [[research/spine_potential/fixed_source_phase_discrepancy/bit_pressure|complete conditional argument]]
shows that this bound would imply a uniform quarter-moment Laplace bound
at $z=1$. Its implication to no divergence uses the author-recorded
distinct-prefix premise L6000. No converse or strict weakening is asserted.

[[theory/models_computation/pair_trace/L7783_few_even_bit_pressure/_index|The class with at most two even steps is proved]].
Exact evidence also covers every positive endpoint for $n\le34190$, and
every horizon where $\eta_n(x)\le20000$. The all-source finite-horizon
extension follows from the bit-cost ceiling and the proved completeness
of the finite realizer band, not from sampling large sources.

## Verification

The [[research/spine_potential/fixed_source_phase_discrepancy/evidence/_index|shared evidence]]
replays the finite-domain reduction and the minus/five finite failures.
The universal assertion remains open and has no verification tier.

## Roadmap

The remaining domain is $n>34190$ and $\eta_n(x)>20000$.
[[theory/models_computation/pair_trace/L7785_ordered_endpoint_window/_index|The ordered-window inequality]]
is one sufficient construction. Its exact two-child relation retains a
signed phase term and a collision minimum whose joint payment is missing.
