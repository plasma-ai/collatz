---
name: g2_divergence/bx/L97_backward_tree_floor/evidence/verify
desc: |
  Second-route check for L97, preserved from the fresh-context
  adversarial verification round: the theorem's full root quantifier
  verified by a sweep over ALL 144 unit-label off-cycle roots
  u0 <= 120, with the floor checked at every integer x in [s~, 6000]
  by exact integers on independently computed ancestor sets, plus
  the derived tree rebuilt to depth 14. Exit 0 = attack fails to
  kill.
tags: []
sources: []
created: 2026-07-24T01:05:00Z
updated: 2026-07-24T01:05:00Z
---

# g2_divergence/bx/L97_backward_tree_floor/evidence/verify

[[g2_divergence/bx/L97_backward_tree_floor/evidence/_index|..]]

[[g2_divergence/bx/L97_backward_tree_floor/evidence/verify/main.py|main.py]]: Sweeps
all 144 unit-label off-cycle roots u0 <= 120, both signs (78 for T,
66 for T_minus), checking the floor at every integer x up to 6000
in exact integer arithmetic on ancestor sets computed by an
independent path-set method rather than the derived-tree
construction. A second leg rebuilds the derived binary tree to
depth 14, beyond the primary's 12, with all invariants.

***

**Provenance.** `main.py` was written by the fresh-context verifier
of the BX band during L97's adversarial verification round and is
committed here verbatim. It is fully independent of the primary
[[g2_divergence/bx/L97_backward_tree_floor/evidence/_index|evidence]]
harness (ancestor sets by the path-set method, not the derived-tree
construction).

**What it closes.** The theorem quantifies over EVERY non-periodic
unit-label root; the primary evidence tests four. This leg sweeps
all 144 unit-label off-cycle roots u0 <= 120 (78 for T, 66 for
T_minus) and checks the floor at every integer x in [s~(u0), 6000]
by exact integer arithmetic on independently computed ancestor
sets -- zero kills. The tree leg rebuilds the derived tree to depth
14, beyond the primary evidence's 12, both signs, with all
invariants.

**Running it.** `python3 main.py` (<1 s on this box; the `--quick`
flag is accepted and ignored; exit 0 = green).
