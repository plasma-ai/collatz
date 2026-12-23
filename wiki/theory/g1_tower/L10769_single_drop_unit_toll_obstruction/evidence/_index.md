---
name: theory/g1_tower/L10769_single_drop_unit_toll_obstruction/evidence
desc: |
  Exact check of both size inequalities for all 64,770 depth and period
  pairs in the finite part of L10769.
tags: []
sources: []
created: 2026-12-22T21:02:53Z
updated: 2026-12-22T21:08:24Z
---

# theory/g1_tower/L10769_single_drop_unit_toll_obstruction/evidence

[[theory/g1_tower/L10769_single_drop_unit_toll_obstruction/_index|..]]

[[theory/g1_tower/L10769_single_drop_unit_toll_obstruction/evidence/main.py|main.py]]: ...

***

Run from the repository root.

~~~sh
uv run --no-sync python wiki/theory/g1_tower/L10769_single_drop_unit_toll_obstruction/evidence/main.py
~~~

The full run takes about two seconds using Python integers and the shared
tools harness. It reads no data files. For $2\le d\le255$ and $1\le t\le255$,
put $Q=3^d$, let $N$ be the bit length of $Q^t$ and set $\Delta=2^N-Q^t$.
Of the 64,770 pairs, 456 satisfy $2^t\Delta<2^N$. None of those satisfies
$\Delta\le tQ^{t-1}$. A surviving pair or a count mismatch gives a nonzero exit.

The [[theory/g1_tower/L10769_single_drop_unit_toll_obstruction/_proof|proof of
L10769]] derives the two tests for positive excess, bounds the parameters
using L328 and handles constant words and rotations. Those steps are outside
the computation.
