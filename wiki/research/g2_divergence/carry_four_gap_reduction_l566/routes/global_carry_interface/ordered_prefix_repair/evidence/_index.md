---
name: research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/ordered_prefix_repair/evidence
desc: |
  Complete short repair trees against direct smaller-origin simulation,
  signed carries, strict and enlarged suffix cuts, convergent clock
  obstructions, and exact inverse-retiming controls.
tags: []
sources: []
created: 2026-10-21T12:39:23Z
updated: 2026-10-21T12:39:23Z
---

# research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/ordered_prefix_repair/evidence

[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/ordered_prefix_repair/_index|..]]

[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/ordered_prefix_repair/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/ordered_prefix_repair/evidence/main.py
```

Full and quick modes have identical deterministic coverage. The
driver uses exact integers and fractions, the standard library and
`tools`, writes nothing, and normally takes a few seconds. It does
not read private search output or a cached success record.

The finite coverage is explicit:

- For `2<=n<=64`, `1<=t<=18`, all 1,134 complete ordered repair
  trees are compared with direct iteration of every positive
  `m<n`, matching endpoint and odd count. Every acceptance also
  checks its carry identity and mandatory early edit. There is
  no search cutoff on these trees.
- The separate control `369,368` retains their actual positions,
  carries and signed intermediate repair values. Discarding
  negative carries loses this successful repair.
- Every one-zero and two-zero word is enumerated for `1<=d<=32`,
  checking the carry formulas, the single-gap failure, and the
  unique two-gap balanced rewrite.
- All six suffix cuts of the depth-six run from `63` are tested
  under both strict and enlarged bounds. All enlarged cuts give
  the same `62` path; only the first strict cut succeeds. The
  depth-one boundary and the changed value at time one are included.
  All twelve analogous seeded trees at the actual run starting
  at time `33` from `27` exhaust without a repair.
- Actual separator and terminal-residue identities are checked
  through time `80` for `1<=n<=127`.
- On the length-48 words from `1<=n<=127`, a greedy disjoint set
  of unit rewrites in both orientations is constructed. Its full
  collection, singletons and consecutive pairs are substituted
  into the whole word. The exact carry difference checks that
  the reduced denominator is the last preceding power of three.
- Every start `1<=n<=27` is followed to its first `1`. Exceeding
  the limit fails. The resulting values establish the stated
  disjoint `lambda` ranges; the owning page's cycle argument,
  not a finite horizon scan, gives the all-time conclusion for
  `27`. A common-time literal comparison tests the phase identity.
- Legal accelerated inverse exponents `1,...,5` are enumerated
  through `s=1,...,4` odd steps from inputs `2^(s+r)u-1`, for
  `r=2,3` and `u=1,3,5`. The affine recurrence and overshoot bound
  are compared with literal integer predecessors, including both
  unchanged and nontrivial legal choices.

The all-weight long-run classification has its own
[[theory/g2_divergence/L888_long_run_local_coalescence/evidence/_index|L888
evidence]]. Neither driver supplies divergent witnesses, a lower
density law, or forced repair on a fixed CARRY orbit. The arguments
and reopening conditions remain on the owning research pages.
These are author checks and confer no independent tier.
