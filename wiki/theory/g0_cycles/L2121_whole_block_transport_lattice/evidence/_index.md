---
name: theory/g0_cycles/L2121_whole_block_transport_lattice/evidence
desc: "Complete bounded transports in both coordinates and exact exceptional W/Y lattice checks."
tags: []
sources: []
created: 2026-10-26T20:13:56Z
updated: 2026-10-26T20:22:06Z
---

# theory/g0_cycles/L2121_whole_block_transport_lattice/evidence

[[theory/g0_cycles/L2121_whole_block_transport_lattice/_index|..]]

[[theory/g0_cycles/L2121_whole_block_transport_lattice/evidence/main.py|main.py]]: ...

[[theory/g0_cycles/L2121_whole_block_transport_lattice/evidence/transport.py|transport.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L2121_whole_block_transport_lattice/evidence/main.py
```

The default run is full, without a reduced mode. [main.py](main.py)
uses [transport.py](transport.py), Python integers and Fractions, and
the shared Checker. It enumerates all protected bounded transports for
each of two four-run controls in both coordinates, checks exact defect
additivity, ordinary closure and strict global minimum decrease, and
retains the failed binary subset test. Each control has 2730 choices
including zero and 404 descents. These controls change forcing.

It computes the orders 12 and 166 at the exceptional primes and checks
the count formula for 1<=m<=332 at five B counts. The all-count formula
is proved in the text. It also derives the scaled W-integral sources
at counts (12,162) and (166,2241), checks every W phase and the exact
Y denominators 13 and 499. All inputs are embedded; nothing is written.

The shared module also supplies the separate L2122 entry point. This
entry point does not claim to run L2122's exhaustive permutation census.
Runtime is under a few seconds, memory well below one GiB. Checks stay
active under optimized Python. They are author evidence, not an
independent audit or a source-integrality supplier.
