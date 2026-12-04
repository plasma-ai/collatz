---
name: theory/models_computation/moving_height_blocks/L9740_two_syracuse_jumps/_refutation
desc: |
  Sparse binary sources with Syracuse first-jump descent index three.
tags: []
sources: []
created: 2026-10-28T04:10:00Z
updated: 2026-10-28T04:10:00Z
---

# theory/models_computation/moving_height_blocks/L9740_two_syracuse_jumps/_refutation

***

**Verification record.** Author-recorded exact integer computation, using
only the map definition.

For n=2^5314-1-2^5298, n is odd and exceeds 2^5000. Iterate S
exactly bitlength(n) times for its first Syracuse jump, then use each new
endpoint's own bit length for subsequent jumps. The first two endpoints
are at least the original n, and the third is smaller. The shared evidence
replays all native edges and compares with the unchanged source.

Six additional sources with the same first-descent index are retained:
2^5343-1-2^5327, 2^5326-1-2^5310, 2^5348-1-2^5332,
2^5341-1-2^5325, 2^5238-1-2^5224-2^5229, and
2^5273-1-2^5254-2^5255-2^5256-2^5270. They are exact inputs in
`../evidence/assets/witnesses.json`, not rounded decimal encodings.

The [[theory/models_computation/moving_height_blocks/evidence/_index|shared entry point]]
verifies their range, parity, and first-descent index. These finite
counterexamples refute precisely L9740's stated bound.
