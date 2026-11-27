---
name: theory/g0_cycles/L10323_literal_window_cost/evidence
desc: Exact integer-interval replay of the compressed simple rational cycle refuting the literal-window supplier.
tags: []
sources: []
created: 2026-10-29T13:50:00Z
updated: 2026-10-29T13:56:06Z
---

# theory/g0_cycles/L10323_literal_window_cost/evidence

[[theory/g0_cycles/L10323_literal_window_cost/_index|..]]

[[theory/g0_cycles/L10323_literal_window_cost/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python -O wiki/theory/g0_cycles/L10323_literal_window_cost/evidence/main.py`
from the repository root. Runtime is about two seconds.
The input `assets/blocks.json` contains the two protected word parts,
two drop choices and the mechanical block parameters. They specify
the entire word exactly; no search log or cached numerical output is read.

The certificate checks literal prefix and suffix integrality, all 604
window source thresholds, outward interval bounds through 202675 block
steps, nonintegrality, exact depth, and the strict bound for every record.
It also checks the repeated singleton class that defeats an injective
repair, and seven native controls at four depths. The
[[theory/g0_cycles/L10323_literal_window_cost/_refutation|mathematical refutation explains the compression, positivity and simplicity bridges]].
This is author evidence, without independent or formal verification.
