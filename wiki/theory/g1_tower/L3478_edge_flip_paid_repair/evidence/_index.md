---
name: theory/g1_tower/L3478_edge_flip_paid_repair/evidence
desc: Exact complete polynomial pairs test the edge-flip obstruction and its shorter-window repair, including primitive content, paid norms and error signs.
tags: []
sources: []
created: 2026-10-28T03:25:11Z
updated: 2026-10-28T03:25:11Z
---

# theory/g1_tower/L3478_edge_flip_paid_repair/evidence

[[theory/g1_tower/L3478_edge_flip_paid_repair/_index|..]]

[[theory/g1_tower/L3478_edge_flip_paid_repair/evidence/main.py|main.py]]: ...

***

Run `main.py` from the repository root with `uv run --no-sync python`.
The default run uses n=1,2,4,8,12, three deterministic prefix patterns,
and mixed futures. It constructs the factored double-contact pair and the
shorter repaired pair directly from their formulas. Every Q and P coefficient
is reconstructed with rational arithmetic. Checks include both sets of
component contacts, actual contacts, paid coordinate divisibility, full
coefficient content, ordinary norms, the first and four further error
valuations, and the ordinary signs of both component errors and their
difference at the first error coefficient.

The full check takes about half a minute. `--quick` uses n=1,2,4.
No scratch input or cached output is read; checks remain active under
Python -O. The all-order obstruction, all-tail nonvanishing and cofinal
irrationality are proved mathematically, not inferred from the finite checks.
