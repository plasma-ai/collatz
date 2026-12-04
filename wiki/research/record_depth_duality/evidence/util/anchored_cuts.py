"""Exact bounded native cylinders and anchored-cut tests; no floating guards.

Outputs are discovery records, not a proof of an asymptotic survival law.
The bounded census covers even original inputs through 4e9.
"""

from __future__ import annotations

from fractions import Fraction as F

from .native import require


def word(k):
    power, prev, out = (1, 0, [])
    for _ in range(k):
        power *= 3
        curr = power.bit_length()
        out.append(curr - prev)
        prev = curr
    return tuple(out)


def step(d, e):
    if e == 1:
        return None if d % 3 else 2 * d // 3
    return (4 * d + 1) // 3


def trace(m, w, anchor=False):
    d, states, letters = (m, [m], [])
    for e in w:
        if anchor:
            e = 2 if 2 * d < 3 * m else 1
        nxt = step(d, e)
        if nxt is None:
            break
        letters.append(e)
        states.append(nxt)
        d = nxt
    return (states, letters)


def first_even(r, mod):
    h = max(0, (4 - r + mod - 1) // mod)
    h += (r + h) % 2
    return r + h * mod


def bounded_cylinders(w, limit, snapshots=()):
    rows, mod, power = ([(0, 0)], 1, 1)
    history, saved = ([], {})
    for j, e in enumerate(w, 1):
        new, newmod = ([], 3 * mod)
        for r, v in rows:
            lifts = range(3) if e == 2 else (-v * pow(power, -1, 3) % 3,)
            for t in lifts:
                rr = r + mod * t
                if first_even(rr, newmod) > limit:
                    continue
                vv = step(v + power * t, e)
                require(vv is not None, 'vv is not None')
                new.append((rr, vv))
        rows, mod, power = (new, newmod, power << e)
        least = min((first_even(r, mod) for r, _ in rows), default=None)
        history.append({'k': j, 'classes': len(rows), 'least_even': least})
        if j in snapshots:
            saved[j] = [first_even(r, mod) for r, _ in rows]
        if not rows:
            break
    return (history, saved)


def thresholds(w):
    N, power, mod, out = (0, 1, 1, [])
    for j, e in enumerate(w):
        out.append(F(2 * N, abs(2 * power - 3 * mod)))
        N = (N << e) + (mod if e == 2 else 0)
        power <<= e
        mod *= 3
    return out


def run(limit, length):
    w = word(length)
    hsmall, _ = bounded_cylinders(w[:18], 20000)
    candidates = list(range(4, 20001, 2))
    for row in hsmall:
        k = row['k']
        brute = [m for m in candidates if len(trace(m, w[:k])[1]) == k]
        require(
            row['least_even'] == min(brute, default=None),
            "row['least_even'] == min(brute, default=None)",
        )
        count = len({m % 3**k for m in brute})
        require(count == row['classes'], (k, count, row))
    history, saved = bounded_cylinders(w, limit, (12, 40, 41, 52, 53, 60, 61))
    H = thresholds(w)
    for j, h in enumerate(H):
        require(
            h.numerator**10 < 360**10 * (j + 1) ** 143 * h.denominator**10,
            'h.numerator ** 10 < 360 ** 10 * (j + 1) ** 143 * h.denominator ** 10',
        )
    maxH = int(max(H))
    require(maxH <= limit, (maxH, limit))
    smallH, _ = bounded_cylinders(w, maxH)
    leasts = [4] + [row['least_even'] for row in smallH]
    cut_checks = []
    exceptions = []
    for j, h in enumerate(H):
        least = leasts[j] if j < len(leasts) else None
        if least is None or least > h:
            cut_checks.append(
                {'j': j, 'ceiling': int(h), 'method': 'empty below threshold'}
            )
            continue
        tested = 0
        for m in range(4, int(h) + 1, 2):
            states, letters = trace(m, w[:j])
            if len(letters) != j:
                continue
            tested += 1
            actual = 2 if 2 * states[-1] < 3 * m else 1
            if actual != w[j]:
                exceptions.append(
                    {
                        'm': m,
                        'j': j,
                        'state': states[-1],
                        'expected': w[j],
                        'actual': actual,
                    }
                )
        cut_checks.append(
            {'j': j, 'ceiling': int(h), 'native_inputs': tested, 'method': 'direct'}
        )
    require(not exceptions, exceptions)
    require(
        trace(2, w[:2], anchor=True)[1] == [2, 1],
        'trace(2, w[:2], anchor=True)[1] == [2, 1]',
    )
    require(trace(2, w[:2])[1] == [2, 2], 'trace(2, w[:2])[1] == [2, 2]')
    q = [1, 2, 5, 12, 41, 53]
    minima = {r['k']: r['least_even'] for r in history}
    scales = [
        {
            'q': t,
            'prefix': ''.join('AB'[e - 1] for e in w[:t]),
            'least_even': minima.get(t),
        }
        for t in q
    ]
    failures = []
    for a, b, copies in [(1, 2, 2), (2, 5, 2), (5, 12, 3), (12, 41, 1)]:
        n = copies * b + a
        if n <= length:
            concat = w[:b] * copies + w[:a]
            failures.append(
                {
                    'previous': a,
                    'current': b,
                    'next': n,
                    'agrees': concat == w[:n],
                    'first_mismatch': next(
                        (i + 1 for i, (x, y) in enumerate(zip(concat, w)) if x != y),
                        None,
                    ),
                }
            )
    witness = 68132050
    states, letters = trace(witness, w)
    require(
        letters == list(w[:60]) and len(states) == 61,
        'letters == list(w[:60]) and len(states) == 61',
    )
    require(
        trace(witness, w, anchor=True)[0] == states,
        'trace(witness, w, anchor=True)[0] == states',
    )
    return {
        'limit': limit,
        'length': length,
        'history': history,
        'peak_cylinders': max(r['classes'] for r in history),
        'saved_survivors': {k: sorted(v) for k, v in saved.items() if len(v) < 100},
        'universal_cut_check': {
            'through': length,
            'finite_ceiling': maxH,
            'maximizing_j': max(range(len(H)), key=H.__getitem__),
            'exception_m2': True,
            'checks': cut_checks,
        },
        'scales': scales,
        'naive_prefix_recursion_tests': failures,
        'plateau_witness': {'m': witness, 'survival': len(letters), 'states': states},
        'scope': 'finite original-input ranges and all-parameter finite cut agreement',
    }
