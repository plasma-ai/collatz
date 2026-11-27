"""Literal packet-budget regression and exact finite inverse queries.

The mathematical proof covers unbounded P depth; the finite query prunes
only with w_final >= (2/3)^remaining * w_current, so reports are complete
at their displayed division budget. A numerical cap is an unresolved query.
"""

from pathlib import Path
from fractions import Fraction
import json, sys, time

HERE = Path(__file__).resolve().parents[1] / 'output'
HERE.mkdir(exist_ok=True)


def step(x):
    if x % 2:
        return (3 * x + 1) // 2
    if x % 4 == 0:
        return 3 * x // 4
    return (x - 2) // 4


def query(start, original, E, cap=1000000):
    pending = [(start, 0, '')]
    seen = set()
    visits = 0
    while pending:
        x, f, w = pending.pop()
        if (x, f) in seen:
            continue
        seen.add((x, f))
        visits += 1
        if visits > cap:
            return dict(status='cap', visits=visits)
        if x < original:
            y = x
            for _ in w:
                y = step(y)
            if not y == start:
                raise ValueError('Exact arithmetic obligation failed: y == start')
            return dict(status='paid', m=x, f=f, word=w, visits=visits)
        left = E - f
        if 2**left * (x + 1) >= 3**left * (original + 1):
            continue
        pending.append((4 * x + 2, f, w + 'P'))
        if f < E and x % 3 == 0:
            pending.append((4 * x // 3, f + 1, w + 'U'))
        if f < E and x % 3 == 2:
            pending.append(((2 * x - 1) // 3, f + 1, w + 'V'))
    return dict(status='exhausted', visits=visits)


def smaller_union(original, cap=100000):
    union = {0}
    words = []
    for m in range(original):
        x = m
        path = []
        seen = set()
        while x not in union and x not in seen and (len(path) < cap):
            seen.add(x)
            path.append(x)
            x = step(x)
        if x in seen or len(path) >= cap:
            return dict(status='unresolved', owner=m)
        union.update(path)
        if original in union:
            return dict(status='has_smaller_ancestor', owner=m)
        words.append(path)
    return dict(
        status='reverse_minimum',
        completed_owners=original,
        orbit_union_size=len(union),
        paths=words,
    )


def potential_test(depth=14):
    layer = {(2, 0, '')}
    states = 0
    for _ in range(depth):
        nxt = set()
        for y, d, w in layer:
            states += 1
            if not (y >= 2 and y * Fraction(2, 3) ** d <= 2 and (d >= 0)):
                raise ValueError(
                    'Exact arithmetic obligation failed: y >= 2 and y * Fraction(2, 3) ** d <= 2 and (d >= 0)'
                )
            if d == 0:
                if not w == 'UV' * (len(w) // 2):
                    raise ValueError(
                        "Exact arithmetic obligation failed: w == 'UV' * (len(w) // 2)"
                    )
            succ = [(4 * y + 1, d + 4, w + 'P')]
            if y % 3 == 2:
                succ.append(((4 * y + 1) // 3, d + 1, w + 'U'))
            if y % 3 == 0:
                succ.append((2 * y // 3, d - 1, w + 'V'))
            for yy, dd, ww in succ:
                if not yy * Fraction(2, 3) ** dd <= y * Fraction(2, 3) ** d:
                    raise ValueError(
                        'Exact arithmetic obligation failed: yy * Fraction(2, 3) ** dd <= y * Fraction(2, 3) ** d'
                    )
                nxt.add((yy, dd, ww))
        layer = nxt
    return dict(depth=depth, visited=states, final_layer=len(layer))


def main():
    start = time.monotonic()
    rows = []
    escapes = []
    extra_queries = []
    for t in range(1, 7):
        for q in range(1, 17):
            n = q * 8**t - 3
            x = q * 9**t - 3
            y = n
            for _ in range(2 * t):
                y = step(y)
            if not y == x:
                raise ValueError('Exact arithmetic obligation failed: y == x')
            ans = query(x, n, 2 * t)
            if not ans['status'] == 'exhausted':
                raise ValueError((t, q, ans))
            rows.append(dict(t=t, q=q, clock=2 * t, n=n, x=x, answer=ans))
            if q % 2 == 0:
                xx = step(x)
                ans = query(xx, n, 2 * t + 1)
                if not ans['status'] == 'exhausted':
                    raise ValueError((t, q, 'odd', ans))
                rows.append(dict(t=t, q=q, clock=2 * t + 1, n=n, x=xx, answer=ans))
    for t in range(1, 4):
        for q in range(1, 65):
            n = q * 8**t - 3
            x = q * 9**t - 3
            ans = query(x, n, 2 * t + 1)
            if not ans['status'] in ('paid', 'exhausted'):
                raise ValueError((t, q, ans))
            extra_queries.append(dict(t=t, q=q, n=n, x=x, answer=ans))
            if ans['status'] == 'paid':
                if not (ans['word'] == 'UV' * t + 'V' and n % 3 == 2):
                    raise ValueError(
                        "Exact arithmetic obligation failed: ans['word'] == 'UV' * t + 'V' and n % 3 == 2"
                    )
                escapes.append(dict(t=t, q=q, n=n, x=x, answer=ans))
            elif not n % 3 != 2:
                raise ValueError('Exact arithmetic obligation failed: n % 3 != 2')
    out = dict(
        potential=potential_test(),
        packet_queries=rows,
        one_extra_division=escapes,
        one_extra_queries=extra_queries,
        seconds=time.monotonic() - start,
    )
    (HERE / 'packet_budget.json').write_text(json.dumps(out, indent=2))
    print(
        json.dumps(
            dict(
                potential=out['potential'],
                queries=len(rows),
                escapes=len(escapes),
                examples=escapes[:8],
                seconds=out['seconds'],
            )
        )
    )


if __name__ == '__main__':
    main()
