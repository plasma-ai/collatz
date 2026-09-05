---
name: research/g2_divergence/div/index_fixed_record_identity_l169/doors/lean_port
desc: |
  Open door: formalize the record identity in Lean. The source
  author flags it straightforwardly mechanical -- induction over
  the orbit list plus ZMod (p^j) arithmetic -- and L170 rides the
  same scaffolding. Kernel formalization is owned by the lean
  lane; this door records the route and its assessed difficulty.
tags: []
sources: []
status: open
created: 2026-07-24T01:45:00Z
updated: 2026-09-05T00:54:50Z
---

# research/g2_divergence/div/index_fixed_record_identity_l169/doors/lean_port

[[research/g2_divergence/div/index_fixed_record_identity_l169/doors/_index|..]]

***

**Status: open.**

**The route.** The whole claim is elementary modular arithmetic with
one induction: formalize the telescoped orbit identity (*) by
induction over the orbit list, then parts (a)-(c) are ZMod (p^j)
manipulations (units of 2, vanishing of p-powers). The source author
assessed it as straightforwardly Lean-able and named it a
formalization-target candidate;
[[theory/g2_divergence/div/L170_size_forced_concentration/_index|L170]]
(the confinement lemma stated in the same frame) rides the same
ZMod scaffolding -- its content is a support count and a TV lower
bound, so one port covers both claims' kernels.

**Fence.** Kernel formalization is the lean lane's ceremony, not
this area's; a port earns nothing here until it lands in the repo
Lean tree and is verified by this tree's verifiers. The door exists
so the assessed low cost of the port is not forgotten.
