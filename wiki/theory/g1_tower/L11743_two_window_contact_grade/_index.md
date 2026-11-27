---
name: theory/g1_tower/L11743_two_window_contact_grade
desc: The two untouched windows around a central trace-sign flip give minimum contact grade at least c-k.
tags: []
sources: []
id: L11743
statement: |
  Let k>=3, T=4^k-1, c=(T-1)/2, alpha generate F_(2^(2k))^*,
   s_i=(-1)^Tr(alpha^i), and epsilon differ from s only at c.
   For G=sum_(i=0)^(T-1)epsilon_i X^i, every nonzero rational pair
   (Q,R) satisfying X^T | QG-R has max(deg Q,deg R+1)>=c-k.
status: proved
tier: 0
lean: Collatz.L11743.claim
depends_on: []
created: 2026-10-29T06:20:51Z
updated: 2026-11-23T20:33:20Z
---

# theory/g1_tower/L11743_two_window_contact_grade

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L11743_two_window_contact_grade/_proof|_proof]]: The two untouched windows around a central trace-sign flip give minimum contact grade at least c-k.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) gives the stated scope. The declaration named in the `lean:` field, `Collatz.L11743.claim`, exists in the Lean corpus and passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry, no native_decide). No `Fidelity.lean` pins and no independent whole-statement fidelity audit of that declaration are retained, and the tier stays as recorded. No independent examination is claimed.

**How to verify.** Read the [proof](_proof.md) and the [[research/spine_potential/g1_tower_kill_l527/trace_contact_balance/evidence/_index|finite evidence and its declared limitations]]. Run `uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/trace_contact_balance/evidence/main.py` from the repository root. Finite evidence does not establish a cofinal assertion.

## Roadmap

This closes the minimum-grade input to [[theory/g1_tower/L11744_cheap_trace_contact_space/_index|the complete short-space theorem]]. It does not control the integer height of a reduced polynomial basis or exclude a prescribed rational root.
