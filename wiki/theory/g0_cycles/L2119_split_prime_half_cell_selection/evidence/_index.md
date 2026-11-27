---
name: theory/g0_cycles/L2119_split_prime_half_cell_selection/evidence
desc: "Integer arithmetic checks of five split-prime sources, complete norm-bounded cycle censuses and all small half words."
tags: []
sources: []
created: 2026-10-26T20:10:38Z
updated: 2026-10-26T20:22:06Z
---

# theory/g0_cycles/L2119_split_prime_half_cell_selection/evidence

[[theory/g0_cycles/L2119_split_prime_half_cell_selection/_index|..]]

[[theory/g0_cycles/L2119_split_prime_half_cell_selection/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L2119_split_prime_half_cell_selection/evidence/main.py
```

The default run is the full declared check; there is no reduced mode.
[main.py](main.py) uses Python integers and the shared Checker. It
reconstructs all five sources, exact valuations, primitive periods,
normalized recurrences, signed conductor identities and inverses.
It proves each finite census bound by a strict integer power inequality,
enumerates the complete norm disks, and separately tests all 5200300
positive (13,26) words. Inputs are embedded in the script and
[refutation](../_refutation.md); it writes no files.

Runtime is a few seconds to tens of seconds, using much less than one
GiB. Optimized Python retains every explicit check. This is author
evidence for the finite countermodels, not an independent verification
or a result for ordinary positive integer cycles.
