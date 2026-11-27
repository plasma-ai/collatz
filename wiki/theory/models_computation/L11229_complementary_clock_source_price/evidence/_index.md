---
name: theory/models_computation/L11229_complementary_clock_source_price/evidence
desc: "Exact native replay of the complementary tuple, full gcd, coefficient product, endpoint dominance and source-price margins."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T02:06:55Z
---

# theory/models_computation/L11229_complementary_clock_source_price/evidence

[[theory/models_computation/L11229_complementary_clock_source_price/_index|..]]

[[theory/models_computation/L11229_complementary_clock_source_price/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/theory/models_computation/L11229_complementary_clock_source_price/evidence/main.py`
from the repository root. Runtime is a few seconds. The exact finite
domain is all 8190 label words through length 12, each reconstructed at
its positive native inverse root and extended to its first inadmissible
forward letter. All 82122 nonempty labeled arc prefixes are tested:
73969 with a correction and 8153 with none, including duplicates across
the declared word domain.

The program checks literal parity guards, every new recurrence, the full
primitive gcd and outside-part product, both nonunit endpoints, and
the exact rational margin in the conditional proof. It replays the four
native control cycles. It uses exact integers and fractions throughout.

The written proof establishes the universal identity and the conditional
implication. No finite test supplies the open uniform inequality.
