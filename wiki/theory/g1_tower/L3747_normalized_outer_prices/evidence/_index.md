---
name: theory/g1_tower/L3747_normalized_outer_prices/evidence
desc: "Exact coefficient identities charge the terminal term and retain signed and quinary periodic multipliers; the full Haar growth estimate is analytical."
tags: []
sources: []
created: 2026-10-28T15:12:13Z
updated: 2026-10-28T15:21:04Z
---

# theory/g1_tower/L3747_normalized_outer_prices/evidence

[[theory/g1_tower/L3747_normalized_outer_prices/_index|..]]

[[theory/g1_tower/L3747_normalized_outer_prices/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/theory/g1_tower/L3747_normalized_outer_prices/evidence/main.py`.
The full and quick modes agree, use integer arithmetic and finish in under
a second. Both source cuts and every periodic product coefficient are
checked. The program writes nothing and is safe under Python optimization.
The [cycle proof](../periodic_failure.md), not a finite sampling inference,
establishes the logarithmic Haar growth.
