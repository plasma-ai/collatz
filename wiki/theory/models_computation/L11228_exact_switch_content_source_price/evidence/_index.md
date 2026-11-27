---
name: theory/models_computation/L11228_exact_switch_content_source_price/evidence
desc: "Exact finite replay of full primitive content, both endpoint prices, native words, controls and the rationally certified source-price margin."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:52:51Z
---

# theory/models_computation/L11228_exact_switch_content_source_price/evidence

[[theory/models_computation/L11228_exact_switch_content_source_price/_index|..]]

[[theory/models_computation/L11228_exact_switch_content_source_price/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/theory/models_computation/L11228_exact_switch_content_source_price/evidence/main.py`
from the repository root. Expected runtime is a few seconds. The default
run reconstructs all 8190 digit words of lengths 1 through 12, using each
word's least positive source, its full inverse history and its actual
forward extension to the first inadmissible letter. It tests every prefix
of those histories: 73934 switched and 16378 constant prefixes, with
duplicates deliberately retained across the stated word domain.

The checks use exact integers, including all gcds, endpoint comparisons,
native shortcut letters and the source-price margin. They also replay
the complete 3x-1 cycles through 5 and 17 and 5x+1 cycles through 13 and
17. A bounded traversal that does not finish fails explicitly. No
floating calculation or private input is needed.

The universal gcd formula and the conditional implication are established
by the written proof. Neither this replay nor its observed finite prices
proves the uniform S-unit inequality hypothesized by the claim.
