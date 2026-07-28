"""L247 leg 3 — the T/C fence.

Replays every link of the r in {1, 2, 3, 5} rebuilt chains under the
shortcut map T (must hold: hop link) and under the charter map C with
the SAME horizon clock k(x) = bitlen(x) - 1 (must FAIL: the card's
convention-sensitivity fence and L559's fence clause both assert the
displayed links fail under C).  Failing input: any displayed link that
is a C-hop as well as the claimed T-hop — that would make the fence
clause false as stated.

Exact arithmetic only.  Rerun:
  $PLASMA_PY l247_tc_fence.py
"""

import sys

from l247lib import (C, Legs, N0, build_chain_ladder, hop, horizon_k)

L = Legs()
stats = {"max_deep": 0, "max_l": 0, "max_z_attempts": 0}

links = t_ok = c_fail = 0
for r in (1, 2, 3, 5):
    chain = build_chain_ladder(r, N0, stats)
    for i in range(len(chain) - 1):
        x, nxt = chain[i], chain[i + 1]
        links += 1
        if hop(x) == nxt:
            t_ok += 1
        y = x
        for _ in range(horizon_k(x)):
            y = C(y)
        if y != nxt:
            c_fail += 1
L.check(f"all {links} links are T-hops under the horizon clock "
        f"({t_ok}/{links})", t_ok == links and links == 1 + 2 + 3 + 5)
L.check(f"NO link is a C-hop under the same clock ({c_fail}/{links} "
        "fail under C — the fence is live, not vacuous)", c_fail == links)

sys.exit(L.finish())
