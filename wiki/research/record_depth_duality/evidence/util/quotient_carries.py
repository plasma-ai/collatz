"""Exact finite checks for quotient carries; no asymptotic inference."""

from __future__ import annotations

from .induced_returns import pair
from .native import require
from .ordered_returns import phase_words


def track(z, word, q, R):
    cur = {(z - r) // q for r in range(-R, R + 1) if (z - r) % q == 0}
    path = [z]
    for j, k in enumerate(word):
        z = pair(z, k)
        if z is None:
            return None
        path.append(z)
        nxt = {(z - r) // q for r in range(-R, R + 1) if (z - r) % q == 0}
        cur = {yy for y in cur if (yy := pair(y, k)) in nxt}
        if not cur:
            return {'q': q, 'R': R, 'path': path, 'word': list(word[: j + 1])}
    return False


def run():
    require(track(9, (1,), 3, 2)['path'] == [9, 8], 'rounded division at 9')
    require(
        track(76, (2, 1), 3, 8)['path'] == [76, 90, 80], 'enlarged remainder witness'
    )
    out = []
    for q in [2, 3, 4]:
        for R in [2, 4, 8]:
            fail = None
            for n in range(1, 9):
                for word in phase_words(n):
                    for z in range(max(3, q * (R + 1)), 1537):
                        a = track(z, word, q, R)
                        if a:
                            fail = a
                            break
                    if fail:
                        break
                if fail:
                    break
            out.append(fail or {'q': q, 'R': R, 'passes_through': 8})
    require(
        all('path' in row for row in out),
        'all stated scale/window variants have native counterexamples',
    )
    for k, p, Q in [(1, 8, 9), (2, 32, 27)]:
        digits = set()
        rows = []
        for z in range(3 * Q):
            y = pair(z, k)
            if y is None:
                continue
            r = (z + 1) % 3 - 1
            s = (y + 1) % 3 - 1
            x = (z - r) // 3
            xx = (y - s) // 3
            eta = Q * xx - p * x
            require(
                3 * eta == p * r + (Q * y - p * z) - Q * s,
                'quotient_carries: 3 * eta == p * r + (Q * y - p * z) - Q * s',
            )
            digits.add(eta)
            if pair(x, k) != xx:
                rows.append([z, y, x, xx, eta])
        require(
            digits
            == (
                set([-6, -5, -3, -2, -1, 0, 1, 2, 3, 5, 6])
                if k == 1
                else set(range(-23, 24))
            ),
            'quotient_carries: digits == (set([-6, -5, -3, -2, -1, 0, 1, 2, 3, 5, 6]) if k == 1 else set(range(-23, 24)))',
        )
        for z in range(3 * Q):
            end = pair(z, k)
            if end is None:
                continue
            for r in range(-2, 3):
                if (z - r) % 3 == 0 and (end - r) % 3 == 0:
                    require(
                        pair((z - r) // 3, k) == (end - r) // 3,
                        'quotient_carries: pair((z - r) // 3, k) == (end - r) // 3',
                    )
    return out
