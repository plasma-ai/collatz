---
name: theory/g2_divergence/L4880_completed_signed_quiet_returns/evidence
title: "Exact finite identities and actual signed renewal controls"
desc: "Exact finite identities and actual signed renewal controls, its exact domain and finite limitations."
tags: []
sources: []
created: 2026-10-28T01:00:00Z
updated: 2026-12-04T04:00:12Z
---

# Exact finite identities and actual signed renewal controls

[[theory/g2_divergence/L4880_completed_signed_quiet_returns/_index|..]]

[[theory/g2_divergence/L4880_completed_signed_quiet_returns/evidence/main.py|main.py]]: ...

***

From the repository root run
`uv run --no-sync python -O wiki/theory/g2_divergence/L4880_completed_signed_quiet_returns/evidence/main.py`.
Full and quick modes use the same finite domain. The checks use exact
integers and rational fractions, tools.Checker, and explicit exceptions
that remain active under python -O. They need no optional dependency
or private input and write no cached success artifact.

The checker replays 505 ordinary sources for 120 paired steps each,
including 27 and 23547, checks both lag signs and zero, and verifies both
finite mass identities. Eleven literal ordinary inputs in assets/inputs.json
are then iterated to the first one, with a cap of 100000 clocks that fails
rather than certifies a truncated future. Backward recursion from the known
1,2 cycle computes complete D. The named five inputs and six longer inputs
are checked on their stated bounded-lag prefixes with their exact quiet-cut
thresholds. Every selected same-lag growth-doubling return satisfies the
finite signed telescoping identity. Empty selections have no infinite
implication. The assets contain inputs only, not a success cache.

The slow formal floor word is computed by integer comparisons for 4096
clocks, checking its binary letters, absence of 111, polynomial multiplier
bounds and the finite inequalities used in the mass estimate. It supplies
no ordinary infinite original. The signed cycle and quinary projection
controls preserve their respective positive integer histories.

These are finite algebra and replay checks. The infinite completion and
conditional consumer are justified in the written proof; no evidence run
supplies Delta=0, bounded signed centers, or the Subspace Theorem premise.

`assets/README.md` and `util/README.md` describe the files in those
folders.
