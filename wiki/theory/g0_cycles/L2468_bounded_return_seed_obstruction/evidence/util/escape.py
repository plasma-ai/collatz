from collections import Counter, deque
from fractions import Fraction as F
from checking import need
from state_rows import emit, affine, P, WORDS

def probe(a, b, s, steps=24):
    seen = {}
    for j in range(steps + 1):
        l, c = affine(a, b, s)
        v = -5 * l + c
        if v > -1:
            return ('half_line', j, s)
        if v in seen:
            old_j, old_s = seen[v]
            if old_s != s:
                need(affine(a, b, old_s)[0] != l, 'affine(a, b, old_s)[0] != l')
                return ('wrong_period', (old_j, j), (old_s, s))
            return None
        seen[v] = (j, s)
        s, out = emit(a, b, s, P)
    return None

def escaped(a, b, seed, cap=96):
    seen = {seed}
    pending = deque([(seed, ())])
    while pending:
        s, path = pending.popleft()
        if a == b == 1 and s == (0, 0):
            return ('identity', dict(path=path, state=s))
        verdict = probe(a, b, s)
        if verdict:
            return (verdict[0], dict(path=path, state=s, probe=verdict))
        for idx, word in enumerate(WORDS):
            t, out = emit(a, b, s, word)
            if t not in seen:
                seen.add(t)
                if len(seen) > cap:
                    return ('cap', dict(path=path + (idx,), state=t))
                pending.append((t, path + (idx,)))
    return ('closed', dict(states=sorted(seen)))
