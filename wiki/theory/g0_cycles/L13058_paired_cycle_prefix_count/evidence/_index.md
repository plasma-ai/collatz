---
name: theory/g0_cycles/L13058_paired_cycle_prefix_count/evidence
desc: "Exact band-word counts, integer continued-fraction enclosures, and native minimum and control checks."
tags: []
sources: []
created: 2026-10-30T07:50:19Z
updated: 2026-10-30T07:50:19Z
---

# theory/g0_cycles/L13058_paired_cycle_prefix_count/evidence

[[theory/g0_cycles/L13058_paired_cycle_prefix_count/_index|..]]

[[theory/g0_cycles/L13058_paired_cycle_prefix_count/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python -O wiki/theory/g0_cycles/L13058_paired_cycle_prefix_count/evidence/main.py`
from the repository root. The default and quick modes both perform every
check; runtime is seconds. Only repository Python dependencies are required.

The program regenerates the exact band stopping counts through mass 560,
checks the 24 dyadic ranges and the mass-264 count used in the uniform
proof, compares small counts with direct rational word enumeration, and
certifies 3000 continued-fraction terms from integer logarithm enclosures.
It reuses L13057's maintained native implementations to replay the entire
minimum check and the eight ordinary and one rational controls. Generated
JSON goes only under ignored `output/`.

The infinite claims follow from the displayed prefix injection and
fixed-mass decomposition in the proof. The checks do not certify the
unproved excursion price or the exclusion of wide paired cycles.
