---
name: theory/g0_cycles/L9065_nonbinary_rational_rank_obstruction/_proof
desc: "A complete nonbinary rational cell has no lower primitive excess, block, or minimum rank."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g0_cycles/L9065_nonbinary_rational_rank_obstruction/_proof

***

All3003 compositions of15 into9 positive parts are enumerated in
util/nonbinary_rank.py. For each word the checker recomputes the
numerator by recurrence, tests5|N, reduces to its shortest repeated
root, enumerates every rational phase, and compares (E,b,m).
Exactly504 presentations qualify, forming56 cyclic classes; none
has lower rank than the displayed source. No bound on target
exponent size is imposed beyond the exact total.

A separate enumeration via L9064 follows every odd minimum through
19660 under3z+2617. It finds exactly the same56 cyclic classes,
including any repeated presentations. This cross-check tests the
completeness of the word enumeration by a different finite domain.
All counts and the witness data are required obligations, including
under optimized Python. The unit cell(K,A,delta)=(2,4,1) separately
returns only22.

The source has D not dividing N. The obstruction does not refute
a supplier conditioned on a single ordinary positive integer source.
It shows precisely why the delta=1 hypothesis must do more work.
