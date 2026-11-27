"""Counterexample-first scan of the reciprocal prime-content boundary.

Uses the independently retained field/source construction, not the scalar
reciprocal checker, for the actual primitive output and bank value.
"""

from __future__ import annotations

from util.reverse_pade import run, vp


def require(condition, message):
    if not condition:
        raise ValueError(message)


def replay():
    tested = regular = exceptional = departures = 0
    for a in (3, 5):
        for m in range(8, 41):
            for q in sorted({1, 2, 3, 5, m // 3, m // 2, m - 1}):
                if not 1 <= q < m:
                    continue
                rec = run(m, q, a, p=0)
                w = m - q - 1
                gw = -(-3 * (w + 11) // 10)
                r = vp(2**gw - 1, a)
                expected = w * (w + 21) // 2 + 10 - r
                actual = vp(int(rec['primitive'][0]), a)
                alpha = -(-(13 * m * m + 282 * m - 3) // 20)
                tau = alpha + -(-3 * (m + 11) // 10)
                require(rec['K'] == rec['V'] == tau, "rec['K'] == rec['V'] == tau")
                if q > r:
                    require(actual == expected, (a, m, q, r, expected, actual))
                    regular += 1
                else:
                    exceptional += 1
                    departures += actual != expected
                tested += 1
    result = dict(
        tested=tested,
        regular_exact=regular,
        exceptional=exceptional,
        exceptional_departures_from_first_term=departures,
    )
    near = []
    for p, margin in [(1, -338), (2, -380)]:
        rec = run(20, 12, p=p)
        require(rec['margin'] == margin, "rec['margin'] == margin")
        near.append(dict(m=20, p=p, q=12, K=rec['K'], H=rec['H'], margin=margin))
    result['near_reciprocal'] = near
    return result
