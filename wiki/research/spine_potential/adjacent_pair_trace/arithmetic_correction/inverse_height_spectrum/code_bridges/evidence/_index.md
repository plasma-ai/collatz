---
name: research/spine_potential/adjacent_pair_trace/arithmetic_correction/inverse_height_spectrum/code_bridges/evidence
desc: Exact standalone replay of unit bridges, all 4096 terminal words and 63 integer heads, adaptive residue selectors and map controls.
tags: []
sources: []
created: 2026-10-27T04:06:00Z
updated: 2026-10-27T04:13:59Z
---

# research/spine_potential/adjacent_pair_trace/arithmetic_correction/inverse_height_spectrum/code_bridges/evidence

[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/inverse_height_spectrum/code_bridges/_index|..]]

[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/inverse_height_spectrum/code_bridges/evidence/main.py|main.py]]: ...

[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/inverse_height_spectrum/code_bridges/evidence/table_codes.json|table_codes.json]]: ...

***

Run the full declared scope from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/adjacent_pair_trace/arithmetic_correction/inverse_height_spectrum/code_bridges/evidence/main.py
```

The same entrypoint supports Python `-O`; every check remains active. It has
no reduced default and needs only the standard library and shared `tools`
harness. It normally takes seconds to minutes and stays below 1 GiB.

The nine named groups check the pure-period potential on 8061 finite
inverse nodes, regular bridges, both exact repairs, the complete fixed-tail
denominator test, the signed and quinary controls, and all 4096 possible
12-letter tails of 1631/4096. All 63 integer heads and every negative-head
trace are regenerated. Exact integer inequalities certify the all-length
proof's constants, and a positive unit realizer at j=4096 is followed for
all 12301 symbols. Separate exact residue censuses check both means 25/24,
the full 162-cell certificate with mean 77117/73728, and the fixed-word
Haar identities. The 48 numeric rows in table_codes.json supply the complete finite source-table
comparisons; their guards, partitions and means are replayed. No cached result
or held transcription is read.

The full unbounded reductions are written in L1553 and L1554, and the
explicit counterexamples and measure proofs are in L1555. The finite replay
tests their ingredients; it does not assert convergence, an infinite positive
realizer, or an independently reviewed standing.
