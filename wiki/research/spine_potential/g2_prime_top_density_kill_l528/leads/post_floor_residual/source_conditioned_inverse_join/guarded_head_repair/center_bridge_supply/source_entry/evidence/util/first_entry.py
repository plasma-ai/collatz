"""Finite exact source-first-entry decomposition with the full incoming guard.

Bounded source pools are justified by R=J_H and positive carry. Every source
trace is closed explicitly; unresolved traces would be errors, not absences.
The finite records do not force a source into an infinite backbone.
"""
from fractions import Fraction as F
from .arithmetic import trace, affine, step

def closed_trace(n):
    x, k, t, w = (n, F(1), 0, '')
    seen = {}
    while x not in seen:
        if t > 10000:
            raise RuntimeError(('unresolved source', n))
        seen[x] = (t, k, w)
        bit = x & 1
        w += str(bit)
        k *= F(3 if bit else 1, 2)
        x = step(x)
        t += 1
    return seen

def case(n, H, unit=False):
    xs, As, w = trace(n, H)
    if not len(xs) == len(set(xs)):
        raise AssertionError('len(xs) == len(set(xs))')
    R = F(xs[-1] + 1) / As[-1]
    if not all((F(x) / A < R for x, A in zip(xs, As))):
        raise AssertionError('all((F(x) / A < R for x, A in zip(xs, As)))')
    bound = (R.numerator - 1) // R.denominator
    hits = []
    maxrat = [F(0)] * (H + 1)
    maxentered = [F(0)] * (H + 1)
    for m in range(1, bound + 1):
        if unit and m % 3 == 0:
            continue
        orbit = closed_trace(m)
        shared = [s for s, x in enumerate(xs) if x in orbit]
        if not shared:
            continue
        first = min(shared)
        M, k, head = orbit[xs[first]]
        gamma = k / As[first]
        p, c, d = affine(head)
        if not d * xs[first] - c == p * m:
            raise AssertionError('d * xs[first] - c == p * m')
        if not p == 3 ** head.count('1'):
            raise AssertionError("p == 3 ** head.count('1')")
        if first == 0:
            kind = 'initial'
        elif M == 0:
            if not m == xs[first]:
                raise AssertionError('m == xs[first]')
            kind = 'empty'
        else:
            if not head[-1] != w[first - 1]:
                raise AssertionError('head[-1] != w[first - 1]')
            previous = trace(m, M - 1)[0][-1]
            if w[first - 1] == '1':
                if not previous == 3 * xs[first - 1] + 1:
                    raise AssertionError('previous == 3 * xs[first - 1] + 1')
                kind = 'odd-side'
            else:
                if not xs[first - 1] % 6 == 4:
                    raise AssertionError('xs[first - 1] % 6 == 4')
                if not previous == (xs[first - 1] - 1) // 3:
                    raise AssertionError('previous == (xs[first - 1] - 1) // 3')
                kind = 'even-side'
        for s in range(first, H + 1):
            if not s in shared:
                raise AssertionError('s in shared')
            _, clock, _ = orbit[xs[s]]
            if not clock / As[s] == gamma:
                raise AssertionError('clock / As[s] == gamma')
            maxentered[s] = max(maxentered[s], gamma)
        for s in shared:
            maxrat[s] = max(maxrat[s], orbit[xs[s]][1] / As[s])
        if gamma > 1:
            hits.append(dict(source=m, time=first, length=M, count=head.count('1'), gamma=str(gamma), kind=kind, word=head))
    if not maxrat == maxentered:
        raise AssertionError('maxrat == maxentered')
    firstgain = next((s for s, g in enumerate(maxrat) if g > 1), None)
    return dict(start=n, horizon=H, unit=unit, R=str(R), source_bound=bound, first_gain=firstgain, gaining_first_entries=hits)

def run():
    rows = [case(27, 59), case(31, 56, True), case(1567, 7)]
    if not [r['first_gain'] for r in rows] == [59, 56, 7]:
        raise AssertionError("[r['first_gain'] for r in rows] == [59, 56, 7]")
    if not any((h['source'] == 15 and h['kind'] == 'even-side' for h in rows[0]['gaining_first_entries'])):
        raise AssertionError("any((h['source'] == 15 and h['kind'] == 'even-side' for h in rows[0]['gaining_first_entries']))")
    if not any((h['source'] == 703 and h['kind'] == 'odd-side' for h in rows[2]['gaining_first_entries'])):
        raise AssertionError("any((h['source'] == 703 and h['kind'] == 'odd-side' for h in rows[2]['gaining_first_entries']))")
    return rows
