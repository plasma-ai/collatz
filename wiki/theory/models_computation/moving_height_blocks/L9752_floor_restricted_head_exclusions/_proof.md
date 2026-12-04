---
name: theory/models_computation/moving_height_blocks/L9752_floor_restricted_head_exclusions/_proof
desc: |
  Proof of L9752, with its precise native scope and remaining limitations.
tags: []
sources: []
created: 2026-10-28T09:45:00Z
updated: 2026-10-28T09:45:00Z
---

# theory/models_computation/moving_height_blocks/L9752_floor_restricted_head_exclusions/_proof

***

## Finite complete computation

For each head use source cutoff U=z, R=16 and J=1..6. The interval cover
of L9749 includes every admissible original in its exact cumulative
(T,A) row. Every candidate is replayed from that original through its
native blocks. All small binades outside the rational-bound domain are
instead replayed exhaustively. A candidate is accepted only when all
boundary comparisons and its full internal floor hold.

| J | Entries at H_a | Entries at H_b | Additional small originals per head |
| --- | ---: | ---: | ---: |
| 1 | 34786 | 36150 | 31 |
| 2 | 444896 | 453982 | 63 |
| 3 | 2223016 | 2268686 | 255 |
| 4 | 7929256 | 8088733 | 255 |
| 5 | 24104531 | 24590533 | 511 |
| 6 | 67396577 | 68763875 | 1023 |

Count-cell entries may overlap; they are not counts of distinct sources.
The exact inputs and expected full fibres are retained in
`evidence/assets/floor_queries.json`. The evidence entry point rebuilds
all covers, verifies every row and candidate was consumed, and compares
the complete native hit sets with the lists in the statement. Replay uses
checked 128-bit arithmetic with exact GMP fallback. These are finite
computational conclusions, not inferences from cached output.

## Native consequence

If an original has already descended at a boundary, D16 is paid. If its
first entry into one of these heads occurs with x>z, that boundary pays.
For entry by four with x<=z, L9746 applies without a floor assumption.
For an unpaid first entry at five or six satisfying the stipulated floor,
the original would lie in the corresponding empty fibre, a contradiction.
The J=1 fibres recover the five sources whose first descent is sixteen;
no smaller horizon is inferred.

The added exclusions concern only these two endpoints and this fixed
floor. They neither exclude deeper internal valleys nor supply a uniform
bound on the remaining endpoint parameter. All finite and deductive
parts remain author-recorded, tier 0.
