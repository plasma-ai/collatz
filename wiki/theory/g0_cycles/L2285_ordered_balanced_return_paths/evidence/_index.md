---
name: theory/g0_cycles/L2285_ordered_balanced_return_paths/evidence
desc: "Complete exact reconstruction of the compact ordered and balanced integer-path countercontrol, including every five-step predecessor and unequal join."
tags: []
sources: []
created: 2026-10-26T19:15:32Z
updated: 2026-10-26T19:15:32Z
---

# theory/g0_cycles/L2285_ordered_balanced_return_paths/evidence

[[theory/g0_cycles/L2285_ordered_balanced_return_paths/_index|..]]

[[theory/g0_cycles/L2285_ordered_balanced_return_paths/evidence/main.py|main.py]]: ...

***

From the repository root run
`uv run --no-sync python -O wiki/theory/g0_cycles/L2285_ordered_balanced_return_paths/evidence/main.py`.
Allow a few minutes and about 2 GiB of memory. The only dependencies
are the standard library, the local helper and `tools.Checker`.

The explicit input is n=32927,c=13481, H=32 and past depth 5,
with the mechanical P/R expansion in the proof. The helper retains
one common denominator for the 79335 rational states. The entry point
checks the complete cut set, all exact valuations, nonintegrality and
primitivity, every real guard, nearest integer selection, the three
source shifts, both strict orders, exact aggregate balance and every
join defect. It independently replays all five predecessors and every
outgoing state after the shifts. The four affine control cycles are
also preserved.

No external data or generated cache is required, and no files are
written. All obligations remain active under optimization. The result
is a family of actual integer paths with failed joins, not a closed
integer orbit. The finite calculation gives no uniform obstruction
against larger context depths.
