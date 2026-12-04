---
name: theory/models_computation/moving_height_blocks/L9746_common_head_descent/_proof
desc: |
  An unbounded native class satisfies D16: originals entering either of two exact heads within four block boundaries.
tags: []
sources: []
created: 2026-10-28T06:20:00Z
updated: 2026-10-28T06:20:00Z
---

# theory/models_computation/moving_height_blocks/L9746_common_head_descent/_proof

***

**Verification record.** Complete author-recorded argument at the stated scope; no external theorem premise or independent review.

## Complete finite fibres

Use L9742's finite cover at the full original cutoff U=H, followed by native
replay. The eight common_heads rows of evidence/assets/source_queries.json
give the exact inputs and expected fibres. Every query is rerun separately;
emptiness at one length is not extrapolated to a later length.

| J | entries at H_a | entries at H_b | unpaid fibre |
| --- | ---: | ---: | --- |
| 1 | 7924047 | 10565380 | the stated two and three sources |
| 2 | 241495182 | 285314815 | empty at both heads |
| 3 | 2301414406 | 2633117527 | empty at both heads |
| 4 | 7026865984 | 7979558588 | empty at both heads |

The five one-block sources first descend at boundary 16. Their boundary-16
values are 5945506942675 for the H_a sources and 21139580240621 for the
H_b sources. The native first-descent checks are repeated by the entry point.
The implementation safeguards and exact source domain are described in the
shared evidence index. These finite facts are author-recorded computations.

## From the finite fibres to all heights in the class

Let an arbitrary original x>1 enter a head H at boundary j<=4. If it paid
earlier, it already satisfies D16. If x>H, entry itself pays. Otherwise an
unpaid prefix puts x in the full unpaid fibre at H. At j=2,3,4 that fibre
is empty; at j=1 it is exactly the five sources above, all paid at sixteen.
This proves the statement at every original height. The finite replay's
64-bit source interface omits no required case: every unpaid original on
entry is bounded above by H, and every larger original pays on entry.

The class is unbounded because native insertions of any listed one-block
source retain its head. Indeed it includes all first-block preimages of the
two heads at every word length, and the union of their first four inverse
levels. At a fixed head and boundary number, L9743 permits only the smallest
unpaid original label to be retained: the labels at j=1 are respectively
739683900832185455 and 493122600554790303, and the common tails pay them.
At j=2,3,4 there is no unpaid label.

No all-endpoint cover follows. For example 27 has boundaries
71,137,395,283,911,325,53,1 and avoids both heads while unpaid through seven
boundaries. The same argument with unknown heads would require uniform
control of their minimum-source profiles, which is open.
