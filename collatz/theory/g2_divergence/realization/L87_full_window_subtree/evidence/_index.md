---
name: theory/g2_divergence/realization/L87_full_window_subtree/evidence
desc: |
  Evidence for L87: pruned enumerations of OddW_1/OddW_2 with 32
  checks -- structure and type counts, ancestry to 1, expansion,
  full windows, the mod-9 bijection and marginal closure, the
  pairing witness, recursion and ray identities, the sign mirror
  (root 5, x = 4 overcount witness), and the exact-rational bracket
  certificates for theta(W_1) in [3/20, 2/5]. ~0.1 s.
tags: []
sources: []
created: 2026-07-23T21:43:19Z
updated: 2026-09-05T00:54:50Z
---

# theory/g2_divergence/realization/L87_full_window_subtree/evidence

[[theory/g2_divergence/realization/L87_full_window_subtree/_index|..]]

[[theory/g2_divergence/realization/L87_full_window_subtree/evidence/main.py|main.py]]: ...

[[theory/g2_divergence/realization/L87_full_window_subtree/evidence/verify/_index|verify/]]: Second-route check for L87 from the fresh-context adversarial
round: an independent bottom-up membership predicate agreeing
with the primary's top-down BFS, the final bracket inequality
checked in pure integers at every count-jump point to 2e6 (the
primary never empirically tests it), and quantifier-closure legs
(h = 3 full window mod 27, 3x marginal closure, level-2 pairing
distinctness). Exit 0 = all attacks survived.

***

One script: `main.py` re-derives every machine-checkable clause of
the statement from a fresh enumeration and certifies the bracket by
pure-integer power inequalities. Exit 0 = all checks pass.
