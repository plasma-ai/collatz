---
name: theory/models_computation/moving_height_blocks/L9745_full_source_merger_exclusions/_proof
desc: |
  Complete full-cutoff two- and three-block exclusions at four long-descent targets and 24 specified native orbit-merger tests.
tags: []
sources: []
created: 2026-10-28T06:20:00Z
updated: 2026-10-28T06:20:00Z
---

# theory/models_computation/moving_height_blocks/L9745_full_source_merger_exclusions/_proof

***

**Verification record.** Complete author-recorded argument at the stated scope; no external theorem premise or independent review.

For each query, every possible original lies between 3 and its cutoff U.
L9742 gives a complete finite rational interval cover with exact cumulative
T,A, bit-length and native count guards. Replay every covered odd integer
through its actual changing blocks, stopping on payment against the original.
Accept only if all J boundaries are unpaid and the total T,A and terminal z
match the row. The retained entry point regenerates the cover, checks its
exact number of entries, and exhausts every row. Each of the stated fibres
is empty.

The four two-block covers contain respectively 143252155,169000585,188021679,
214481126 candidate entries. The corresponding three-block covers contain
1355158805,1539649937,1685515582,1986130838. The 24 further exact targets,
cutoffs and native tails are retained as mathematical inputs in
evidence/assets/source_queries.json under group orbit_mergers. Their native
tails and cutoffs are recomputed, rather than accepted as cached output.

The source-window C replay uses checked 128-bit arithmetic and falls back to
GMP before overflow. Its shortcut table is checked against direct native
replay on all odd originals 3 through 2^18-1. Positive small fibres, the
14-boundary original with an internal odd descent, and a deliberately forced
GMP fallback test guard against vacuous exclusion. The full entry point runs
all required queries; quick mode does not prove these large exclusions.

The conclusion excludes these finite incoming constructions only. A new
endpoint, a different cutoff, or J>=4 is outside this statement. The earlier
cutoff-limited inverse result is consistent with this stronger full-cutoff
calculation; no statement about every source follows without controlling the
unknown final endpoint.
