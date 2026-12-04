"""Optional exact two-path completion search; cutoffs remain unresolved."""

import time
from checks import require
from completion import completions
from native_search import paths, joining


def run(H, L, kind, seconds=120, skip_pairs=0):
    pool = paths(H, L)
    start = time.monotonic()
    tried = 0
    candidates = 0
    timeouts = 0
    first = None
    found = None
    complete = True
    max_new = 0
    print('completion pool', H, L, kind, len(pool), flush=True)
    for i, p in enumerate(pool):
        if time.monotonic() - start > seconds:
            complete = False
            break
        for q in pool[:i]:
            if p['mask'] & q['mask']:
                continue
            tried += 1
            if tried <= skip_pairs:
                continue
            for aa, bb in completions(
                p['start'],
                q['start'],
                p['end'],
                q['end'],
                kind,
                minimum=5,
                avoid_three=True,
            ):
                candidates += 1
                max_new = max(max_new, *aa, *bb)
                if first is None:
                    first = dict(starts=aa, ends=bb)
                full = joining(aa, bb, limit=1000)
                if full == 'timeout':
                    timeouts += 1
                    continue
                if full is None:
                    continue
                if full[0]['path'] != list(p['path']) or full[1]['path'] != list(
                    q['path']
                ):
                    continue
                K = sum((len(item['word']) for item in full))
                A = sum((sum(item['word']) for item in full))
                require(
                    2**A > 3**K and 4 * A < 7 * K, '2 ** A > 3 ** K and 4 * A < 7 * K'
                )
                found = dict(starts=aa, ends=bb, paths=full, K=K, A=A)
                break
            if found:
                break
        if found:
            complete = False
            break
    out = dict(
        H=H,
        L=L,
        kind=kind,
        pool=len(pool),
        pairs=tried,
        skip_pairs=skip_pairs,
        endpoint_candidates=candidates,
        native_timeouts=timeouts,
        max_endpoint=max_new,
        first_endpoint_example=first,
        witness=found,
        complete=complete,
        seconds=time.monotonic() - start,
    )
    print('completion result', out, flush=True)
    return out
