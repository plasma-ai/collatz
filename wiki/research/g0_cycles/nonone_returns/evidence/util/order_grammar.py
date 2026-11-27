"""Couple the exact debt automaton with the paired R_s grammar.

Finite components certify exclusion only when every queued edge is exhausted.
Grammar states 0=boundary, 1=one 1, 2=two 1s, 3=first 2.
"""

from collections import deque
from .order_debt import choices, predecessors

GO = {(0, 1): 1, (0, 2): 3, (1, 1): 2, (1, 2): 3, (2, 2): 3, (3, 2): 0}
BACK = {}
for (p, e), q in GO.items():
    BACK.setdefault((q, e), []).append(p)


def edges(state, reverse=False, allow_zero=False):
    d, L, p, q = state
    for dd, LL, a, b in predecessors(d, L, allow_zero) if reverse else choices(d, L):
        if reverse:
            for pp in BACK.get((p, a), []):
                for qq in BACK.get((q, b), []):
                    yield (dd, LL, pp, qq), a, b
        else:
            pp = GO.get((p, a))
            qq = GO.get((q, b))
            if pp is not None and qq is not None:
                yield (dd, LL, pp, qq), a, b


def reverse_component(n, p, q, cap=100000, max_d=40, max_L=10000000):
    """Close an exact inverse component; certify only if no bound is met."""
    target = (0, -2 * n, p, q)
    queue = deque([target])
    seen = {target: None}
    positives = []
    truncated = 0
    while queue and len(seen) < cap:
        s = queue.popleft()
        if s[0] == 0 and s != target:
            if s[1] > 0:
                positives.append(s)
            continue
        for new, a, b in edges(s, True, True):
            if new[0] > max_d or abs(new[1]) > max_L:
                truncated += 1
                continue
            if new in seen:
                continue
            seen[new] = (s, a, b)
            queue.append(new)
    return dict(
        n=n,
        p=p,
        q=q,
        states=len(seen),
        queued=len(queue),
        truncated=truncated,
        positive_boundary=positives,
        complete=(not queue and not truncated),
    )
