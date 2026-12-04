"""Optional factor-pair rectangle search and exact native joining."""

import time
from collections import defaultdict
from checks import require
from flows import verify
from native_search import joining


def run(H, kind):
    start = time.monotonic()
    groups = defaultdict(list)
    seen = defaultdict(list)
    ns = [n for n in range(5, H + 1, 2) if n % 3]
    for i, a in enumerate(ns):
        for b in ns[i + 1 :]:
            r = a + b if kind == 'Q2' else (a + 1) * (b + 1)
            groups[a * b].append((r, a, b))
    rectangles = 0
    timeouts = 0
    first = None
    found = None
    print(
        'rectangle pool',
        H,
        kind,
        'pairs',
        len(ns) * (len(ns) - 1) // 2,
        'products',
        len(groups),
        flush=True,
    )
    for v, row in groups.items():
        row.sort()
        for i, (r, a, b) in enumerate(row):
            for s, c, d in row[i + 1 :]:
                for w, g, h, e, f in seen.get((r, s), ()):
                    aa = (a, b, e, f)
                    bb = (c, d, g, h)
                    if len(set(aa) | set(bb)) != 8:
                        continue
                    verify(aa, bb, kind)
                    rectangles += 1
                    if first is None:
                        first = dict(
                            starts=aa, ends=bb, products=(v, w), features=(r, s)
                        )
                    for left, right in ((aa, bb), (bb, aa)):
                        paths = joining(left, right)
                        if paths == 'timeout':
                            timeouts += 1
                        elif paths is not None:
                            K = sum((len(p['word']) for p in paths))
                            A = sum((sum(p['word']) for p in paths))
                            require(
                                2**A > 3**K and 4 * A < 7 * K,
                                '2 ** A > 3 ** K and 4 * A < 7 * K',
                            )
                            found = dict(starts=left, ends=right, paths=paths, K=K, A=A)
                            break
                    if found:
                        break
                if found:
                    break
                seen[r, s].append((v, a, b, c, d))
            if found:
                break
        if found:
            break
    out = dict(
        H=H,
        kind=kind,
        rectangles=rectangles,
        native_timeouts=timeouts,
        first_endpoint_example=first,
        witness=found,
        seconds=time.monotonic() - start,
        complete=found is None,
    )
    print('rectangle result', out, flush=True)
    return out
