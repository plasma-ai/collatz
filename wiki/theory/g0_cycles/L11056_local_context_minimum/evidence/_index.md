---
name: theory/g0_cycles/L11056_local_context_minimum/evidence
desc: "Exact block and prefix reconstruction, local-window constants, complete small base, and nine all-root context certificates."
tags: []
sources: []
created: 2026-10-28T23:10:00Z
updated: 2026-10-28T23:16:42Z
---

# theory/g0_cycles/L11056_local_context_minimum/evidence

[[theory/g0_cycles/L11056_local_context_minimum/_index|..]]

[[theory/g0_cycles/L11056_local_context_minimum/evidence/main.py|main.py]]: ...

***

Run from the repository root
`uv run --no-sync python -O wiki/theory/g0_cycles/L11056_local_context_minimum/evidence/main.py`.
The default is the full finite check. It uses Python integers and gmpy2
exact integers/rationals in the repository environment, takes under a minute
and 1 GiB, and writes no files.

The driver reads L2729's literal anticycle by its corpus path and the exact
block orders and selected contexts in `assets/orders.json`. These are
author-generated rational controls: six mechanical orders, one shuffled
order and two orders with opposed regions of slope drift. The saved input
is the actual order, so replay does not depend on a random generator.

Every U edge, both physical prefix lists, the affine maps, primitive-word
count, complete positive one- and three-block base, and all proof constants
are checked. For each larger source the driver recomputes ordinary S
failure, the selected shared context and its divisor, a scalar physical
minimum bound, and a strict absolute-mass majorant valid at every surviving
minimum root. Six native cycles check the general commutator consumer.

The infinite pigeonhole proof is in the claim's proof page. No finite
experiment verifies the ordinary minimum premise or the unbounded-period
supplier. The period corollary remains conditional on that named premise.
