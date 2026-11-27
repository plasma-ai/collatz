---
name: theory/g0_cycles/L11061_block_context_threshold/evidence
desc: "Entry point for the exact rational logarithm, Farey endpoint and occupancy-constant certificate."
tags: []
sources: []
created: 2026-10-29T02:45:00Z
updated: 2026-10-29T02:53:06Z
---

# theory/g0_cycles/L11061_block_context_threshold/evidence

[[theory/g0_cycles/L11061_block_context_threshold/_index|..]]

[[theory/g0_cycles/L11061_block_context_threshold/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python -O wiki/theory/g0_cycles/L11061_block_context_threshold/evidence/main.py

This entry point runs the complete
[circuit-control checker](../../../../research/g0_cycles/full_u_weighted_selection/evidence/circuit_controls/_index.md)
and propagates its exit status. That owner retains the exact endpoint
input, rational enclosure code and related block constants. The check
uses gmpy2 integers/rationals and the repository Checker/parser, takes
less than a minute and 1 GiB, and writes nothing.

The L11056 elementary minimum and L11057 occupancy arguments are
mathematical premises, not reverified by this numerical certificate.
This entry point does not turn their conditional corollaries into premises
or promote any standing. The proof explains why the one-sided certificate
covers every smaller denominator.
