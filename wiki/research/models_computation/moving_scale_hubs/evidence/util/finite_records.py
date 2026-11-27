from __future__ import annotations

import math


def finite_records():
    peak = {1: 2, 2: 2}
    for n in range(3, 65537):
        v = n
        path = []
        seen = set()
        while v not in peak:
            if not v not in seen:
                raise ValueError('v not in seen')
            seen.add(v)
            path.append(v)
            v = (3 * v + 1) // 2 if v % 2 else v // 2
        M = peak[v]
        for v in reversed(path):
            M = max(M, v)
            peak[v] = M
    bad = [n for n in range(2, 65537) if peak[n] ** 93 >= n**256]
    if bad:
        raise ValueError('not bad')
    if not peak[27] ** 2 > 27**5:
        raise ValueError('peak[27] ** 2 > 27 ** 5')
    if not all(peak[n] ** 2 < n**5 for n in range(2, 65537) if n != 27):
        raise ValueError(
            'all((peak[n] ** 2 < n ** 5 for n in range(2, 65537) if n != 27))'
        )
    r = dict(
        through=65536,
        map=[3, 1],
        checked_C='256/93',
        failures=bad,
        largest_log_proxy_start=27,
        maximum=peak[27],
        exact_separation='27 exceeds 5/2; every other checked start is below 5/2',
        proxy=math.log(peak[27]) / math.log(27),
        unresolved=0,
    )
    return r
