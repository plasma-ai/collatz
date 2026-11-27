"""Endpoint-only arc diagnostic; actual ordinary scope is stated in L2685."""

from .selection_support import need

def obstruction(p, q, forcing):
    t = p['t']
    for start in range(2 * t):
        total = 0
        for length in range(1, t + 1):
            index = (start + length - 1) % (2 * t)
            if q[index % t] != p['ell'][index]:
                break
            total += p['alpha'][index % t]
            end = (start + length) % (2 * t)
            if 1 << total >= forcing * p['S'][start] or 3 ** length >= forcing * p['S'][end]:
                return dict(start=start, length=length, total=total, S_start=str(forcing * p['S'][start]), S_end=str(forcing * p['S'][end]))
    return None

def count(p, forcing=1):
    t = p['t']
    al = p['alpha']
    H = p['H']
    ell = p['ell']
    rr = p['rr']
    maxS = max((forcing * s for s in p['S']))
    maxrun = 0
    while 3 ** (maxrun + 1) < maxS:
        maxrun += 1
    if maxrun >= t:
        raise ValueError('This short-memory counter requires maxrun < t')
    allowed = []
    for end in range(t):
        lengths = {0}
        total = 0
        for length in range(1, maxrun + 1):
            start = (end - length) % t
            total += al[start]
            if 3 ** length < forcing * p['S'][end] and 2 ** total < forcing * p['S'][start]:
                lengths.add(length)
        allowed.append(lengths)
    answer = 0
    witness = None
    for previous in range(H[t - 1] + 1):
        for left in allowed[0]:
            if (left > 0) != (previous == ell[-1]):
                continue
            for right in allowed[0]:
                if (right > 0) != (previous == rr[-1]):
                    continue
                initial = (previous, left, right)
                dp = {initial: (1, ())}
                for i in range(t):
                    new = {}
                    for (prev, l, r), (n, path) in dp.items():
                        for q in range(max(0, prev + 1 - al[(i - 1) % t]), H[i] + 1):
                            ln = l + 1 if q == ell[i] else 0
                            rn = r + 1 if q == rr[i] else 0
                            if ln not in allowed[(i + 1) % t] or rn not in allowed[(i + 1) % t]:
                                continue
                            key = (q, ln, rn)
                            old = new.get(key)
                            new[key] = (n + (old[0] if old else 0), old[1] if old else path + (q,))
                    dp = new
                n, path = dp.get((previous, right, left), (0, None))
                if n:
                    need(obstruction(p, path, forcing) is None, 'endpoint arc count: obstruction(p, path, forcing) is None')
                    if witness is None:
                        witness = path
                answer += n
    return dict(count=answer, witness=witness, maxrun=maxrun)
