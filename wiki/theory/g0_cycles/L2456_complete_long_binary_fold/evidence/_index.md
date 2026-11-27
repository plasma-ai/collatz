---
name: theory/g0_cycles/L2456_complete_long_binary_fold/evidence
desc: "Exact finite obligations and sign or multiplier controls for L2456."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T01:24:51Z
---

# theory/g0_cycles/L2456_complete_long_binary_fold/evidence

[[theory/g0_cycles/L2456_complete_long_binary_fold/_index|..]]

[[theory/g0_cycles/L2456_complete_long_binary_fold/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L2456_complete_long_binary_fold/evidence/main.py
```

Default and `--quick` have identical scope. The entry point replays
all four base-row types, the unbounded Z loop, internal exit formulas and every macro-boundary type.
It also retains the native positive 3x-1 cycles through 5 and 17 and
positive 5x+1 cycles through 13 and 17. Allow a few seconds and less than
256 MiB. No cached success output is accepted.

The exact shared arithmetic is in
[[research/g0_cycles/integral_return_folding/evidence/util/return_certificates.py|return_certificates.py]].
