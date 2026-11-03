---
name: research/g2_divergence/div/index_fixed_record_identity_l169/doors/lean_port
desc: |
  Closed door: the record identity is formalized in Lean as
  Collatz.L169.claim -- induction over the orbit list plus ZMod
  (p^j) arithmetic -- and L170 can reuse the same scaffolding. A
  port alone raises no tier; this door records the route.
tags: []
sources: []
status: complete
created: 2026-07-24T01:45:00Z
updated: 2026-10-07T21:06:34Z
---

# research/g2_divergence/div/index_fixed_record_identity_l169/doors/lean_port

[[research/g2_divergence/div/index_fixed_record_identity_l169/doors/_index|..]]

***

**Status: complete.** The declaration `Collatz.L169.claim` states and
proves the whole claim and passes the axiom audit.

**The route.** The whole claim is elementary modular arithmetic with
one induction: formalize the telescoped orbit identity (*) by
induction over the orbit list, then parts (a)-(c) are ZMod (p^j)
manipulations (units of 2, vanishing of p-powers). The source author
assessed it as straightforwardly Lean-able and named it a
formalization-target candidate;
[[theory/g2_divergence/div/L170_size_forced_concentration/_index|L170]]
(the confinement lemma stated in the same frame) can reuse the same
ZMod scaffolding; its own content -- an integer equality, a support
count and a TV lower bound -- still needs its own formal proof on
top of it.

**Fence.** A port raises no tier by itself: tier 2 needs the Lean
declaration in this repository's Lean tree passing the axiom audit,
plus a retained independent whole-statement fidelity audit
(docs/anatomy.md "Tiers"). The door exists so the assessed low
cost of the port is not forgotten.
