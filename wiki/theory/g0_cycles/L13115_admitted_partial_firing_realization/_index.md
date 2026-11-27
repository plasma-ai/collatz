---
name: theory/g0_cycles/L13115_admitted_partial_firing_realization
desc: "Every admitted same-count positive target has a legal partial firing realization after a common height lift."
tags: []
sources: []
id: L13115
statement: |
  Fix an odd integer g>=3 and positive exponent words e,f of the same
  length K and total A, with D=2^A-g^K>0. Let positive rational cycles
  x,y satisfy 2^e_i x_(i+1)=g x_i+1 and
  2^f_i y_(i+1)=g y_i+1. Let c be the least positive integer for which
  all c*x_i are integral, and suppose all c*y_i are integral.
  Choose any integer heights H>=0 with f_i=e_i+H_(i+1)-H_i.
  Put p_i=2^e_i and (Lv)_i=p_i v_i-g v_(i-1).
  There exist integers t,q>=0 and a legal firing prefix from charge
  q*1 to charge 2^(H+t)-1. Its literal target remains y. A firing at
  i is legal when its charge is at least p_i, removes p_i there,
  and sends g to i+1. The construction takes y as input and does not
  select an admitted target from the source alone.
status: proved
tier: 0
depends_on: []
created: 2026-10-30T07:50:00Z
updated: 2026-10-30T08:02:20Z
---

# theory/g0_cycles/L13115_admitted_partial_firing_realization

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L13115_admitted_partial_firing_realization/_proof|_proof]]: A positive potential margin makes a prescribed firing script executable; conductor congruences admit a sufficiently large constant load.

***

**Standing.** Complete author argument, tier 0; no independent examination.
The [proof](_proof.md) supplies the congruence class of the constant load
and a terminating legal execution. Source and target keep the same forcing
after multiplication by $c$.

The [[research/g0_cycles/source_context_carries/carry_firing/_index|carry-firing
sketch]] distinguishes this execution result from ordinary target selection.
The [shared evidence](../../../research/g0_cycles/source_context_carries/carry_firing/evidence/_index.md)
reconstructs five prescribed examples, including the multiplier-five control.

## Roadmap

Execution of the supplied target is complete. A strict useful target on
every hypothetical ordinary source remains unproved.
