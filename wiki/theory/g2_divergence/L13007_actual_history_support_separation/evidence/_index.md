---
name: theory/g2_divergence/L13007_actual_history_support_separation/evidence
title: "Evidence for L13007"
desc: "Regenerating exact checks for the declared scope of L13007."
tags: []
sources: []
created: 2026-10-30T12:18:36Z
updated: 2026-10-30T12:26:40Z
---

# Evidence for L13007

[[theory/g2_divergence/L13007_actual_history_support_separation/_index|..]]

[[theory/g2_divergence/L13007_actual_history_support_separation/evidence/main.py|main.py]]: ...

***

`main.py` selects the two-history checks from L13005's shared exact arithmetic
helper. It reconstructs both complete orbits, checks identical tails, all
body and price inequalities, and the presence/absence of the new support
prime. Default and `--quick` are identical, with no retained output inputs.
