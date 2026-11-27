---
name: theory/g0_cycles/L12164_ordinary_resonant_block_floor
desc: "Simultaneous forward and inverse ordinary residues give an all-label product bound and an exact necessary block-count floor in the positive resonant stratum."
tags: []
sources: []
id: L12164
statement: |
  Let g=1004872583, R=1398020, and let a nonempty cyclic
  list l_j>=0 and positive integers N_j obey
  2^(36+l_j) N_(j+1)=3^(21+l_j) N_j+2^l_j g.
  Write J for the list length, t=21J+sum l_j and a=36J+sum l_j.
  Then 0<(a log 2-t log 3)/J<C, where
  C=1004872583/3686841027812067236235534064761.
  If sum l_j=4J+Rk with an integer k>=1, then J>=47518826196561.
  The first positive rational k/J allowed by this product interval has
  k=21844390 and J=47518826196561. That rational candidate is not
  asserted to have an ordinary source. In particular the bound applies
  to the conductor-unit least-source remainder of L11060.
status: proved
tier: 0
depends_on: [L11060]
created: 2026-10-29T09:05:00Z
updated: 2026-10-29T09:12:34Z
---

# theory/g0_cycles/L12164_ordinary_resonant_block_floor

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L12164_ordinary_resonant_block_floor/_proof|_proof]]: Ordinary CRT minima bound every product correction; exact logarithm enclosures and Farey adjacency determine the first possible resonant denominator.

[[theory/g0_cycles/L12164_ordinary_resonant_block_floor/evidence/_index|evidence/]]: Exact CRT floors for 64 labels, the unbounded tail comparison, and the full certified Farey calculation.

***

The [_proof.md](_proof.md) combines both ordinary local residues
on the same cyclic source and covers every nonnegative label. A rigorous
logarithm enclosure and adjacent Farey fractions then give the exact first
denominator for this necessary product condition.

**Dependency roles.**
[[theory/g0_cycles/L11060_anticycle_conductor_resonance/_index|L11060 supplies the literal template and the necessary positive resonance for the least-source application]].
The ordinary-residue floor and the stronger block-count bound are proved
here. The general boundary statement needs only its displayed recurrence.

**Standing.** Author-recorded proof, tier 0. No independent review or
solution of the complete ordinary half-target implication is claimed.

**Area frame.**
[[theory/g0_cycles/_index|The cycle chapter supplies the least-period descent context]].
[[research/g0_cycles/full_u_weighted_selection/actual_order_selection|The selection sketch distinguishes the full ordinary implication from these literal-template results]].

## How to verify

Read the proof and run from the repository root:

    uv run --no-sync python -O wiki/theory/g0_cycles/L12164_ordinary_resonant_block_floor/evidence/main.py

The [evidence index](evidence/_index.md) states the all-label reduction
and exact rational enclosure. This is a necessary lower bound, not a
strict-cut supplier or a construction at the first rational candidate.

## Roadmap

The necessary floor is closed at author standing. It gives neither source existence at the mediant nor an exclusion at unbounded J; the linked selection sketch retains that gap.
