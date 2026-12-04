---
name: theory/models_computation/moving_height_blocks/L9736_fifteen_block_descent/_refutation
desc: |
  The exact sixteen-boundary calculation at 493122600554790303 refuting fifteen-boundary descent.
tags: []
sources: []
created: 2026-10-28T04:10:00Z
updated: 2026-10-28T04:10:00Z
---

# theory/models_computation/moving_height_blocks/L9736_fifteen_block_descent/_refutation

***

**Verification record.** Author-recorded exact integer counterexample.
The shared checker reruns every native odd edge, its valuation, carry,
moving-height guard, and the comparison with the unchanged original source.
The table is an exposed witness, not a cached-success substitute.

For x=493122600554790303 the boundary data are:

| j | B^j(x) | Block edges t | Block valuation a |
| --- | --- | --- | --- |
| 1 | 3466682732455237097 | 39 | 59 |
| 2 | 27417371051804015647 | 41 | 62 |
| 3 | 13552441436930787487 | 41 | 66 |
| 4 | 723490819155331928063 | 44 | 64 |
| 5 | 22351402096123295791 | 41 | 70 |
| 6 | 66289959172669473139 | 42 | 65 |
| 7 | 5461201877249419643 | 40 | 67 |
| 8 | 64787497074174224231 | 42 | 63 |
| 9 | 864662643025471609697 | 44 | 66 |
| 10 | 60103665831206367889 | 43 | 72 |
| 11 | 4951553097384989353 | 40 | 67 |
| 12 | 528672744787671482095 | 44 | 63 |
| 13 | 2645901563462264877727 | 45 | 69 |
| 14 | 4965828449088875633353 | 46 | 72 |
| 15 | 2130742472377366633 | 39 | 73 |
| 16 | 21139580240621 | 28 | 61 |

The first fifteen displayed integers are at least x. The sixteenth is
smaller. Hence the universal statement in L9736 is false.

Four further sources with exactly the same first-descent index are
739683900832185455, 986245201109580607, 1479367801664370911, and
1972490402219161213. The evidence retains and checks all five. This does
not imply that sixteen always suffices, nor that any source is minimal.
