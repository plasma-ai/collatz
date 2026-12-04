---
name: theory/spine_potential/L11984_free_terminal_coarsening_cone
desc: "No finite cut makes the unrestricted shared terminal cone prove the coarsening bound at N=615."
tags: []
sources: []
id: L11984
statement: |
  For N=615 there exists a finite h>=0 such that, for every nonnegative
  shared terminal vector u_z on the actual states T^h(x), replacing
  H_m(x) by H_h(x)+f_h(x)u_(T^h(x)) in all the actual ratios gives
  sum_M q_M xi_M<=27/20 whenever the denominators are positive.
status: refuted
tier: 0
depends_on: ["L11979"]
created: 2026-10-29T13:45:00Z
updated: 2026-10-29T13:52:31Z
---

# theory/spine_potential/L11984_free_terminal_coarsening_cone

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L11984_free_terminal_coarsening_cone/_refutation|_refutation]]: Author argument for L11984 at its stated scope.

***

**Standing.** Refuted, author tier 0. No independent review or formal verification is claimed.

The complete author argument is [[theory/spine_potential/L11984_free_terminal_coarsening_cone/_refutation|the retained argument]].

**Dependencies.** These premises keep their recorded author scope.

- [[theory/spine_potential/L11979_guarded_residual_interval_transfer/_index|L11979]] supplies the interval conventions and the complete finite-clock transfers.

**Significance.** [[research/spine_potential/late_source_green/class_coarsening/_index|The source-class Green sketch]] locates the result, its controls and the remaining uniform input.

**How to verify.** Read the argument and [[research/spine_potential/late_source_green/class_coarsening/evidence/_index|the evidence scope]]; run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/class_coarsening/evidence/main.py
```

## Roadmap

The stated scope is resolved at author standing. The uniform supplier remains open; these finite statements and conditional implications do not prove L529. No quantitative converse, original valuation-weight bound or weaker-keystone classification is asserted.
