"""Exact finite shadow-revival and reset diagnostic.

Run from the repository root:
    uv run --no-sync python wiki/research/basin_section_rigidity/stateful_descent/shadow_grammar/evidence/main.py

Default domain: q=12,60 and 1<=r<=2000, at most 48 post-packet binary
bits. Every positive reset and every ordinary descent is replayed literally.
Cap exhaustion raises an error, never assigns a terminal basin. The finite
counts give no universal capture bound. Expected runtime is under a minute.
"""

from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
import runpy
from tools import Checker, evidence_parser

_core = runpy.run_path(
    str(
        Path(__file__).resolve().parents[5]
        / 'theory/models_computation/L5824_negative_reserve_minima/evidence/util/core.py'
    )
)
require = _core['require']
endpoint = _core['endpoint']
forward = _core['forward']
POW3 = [3**i for i in range(256)]


@lru_cache(maxsize=300000)
def reset(a, d):
    """Minimum cost 2#P+#U to w=0 from reduced a/2^d, or None."""
    if a == 0:
        return (0, '')
    if d == 0 or a < 0:
        return None
    if d < 2 or a < 1 << d - 2 or a > POW3[d - 2]:
        return None
    ans = []
    if a % 3 == 0:
        child = reset(a // 3, d - 1)
        if child is not None:
            ans.append((child[0], 'V' + child[1]))
    na = a - (1 << d - 2)
    if na == 0:
        return (1, 'U')
    if na % 3 == 0:
        child = reset(na // 3, d - 2)
        if child is not None:
            ans.append((1 + child[0], 'U' + child[1]))
    child = reset(na, d - 2)
    if child is not None:
        ans.append((2 + child[0], 'P' + child[1]))
    return min(ans) if ans else None


def S(y):
    return (3 * y + 1) // 2 if y % 2 else 3 * y // 4 if y % 4 == 0 else (y - 2) // 4


def sample(q, r, bits=48):
    n = q * 8**r - 3
    y = q * 9**r - 3
    z = F(-3)
    a = b = cf = 0
    f = ''
    revival = collision = first_paying = None
    while b < bits:
        letter = 'o' if y % 2 else 'u' if y % 4 == 0 else 'p'
        db = 1 if letter == 'o' else 2
        if b + db > bits:
            break
        f += letter
        a += letter != 'p'
        b += db
        cf += 1 if letter == 'u' else 2 if letter == 'p' else 0
        z = (
            (3 * z + 1) / 2
            if letter == 'o'
            else 3 * z / 4
            if letter == 'u'
            else (z - 2) / 4
        )
        y = S(y)
        w = z + 1
        if revival is None and w >= 0:
            revival = [len(f), b]
        if w < 0:
            continue
        found = reset(w.numerator, w.denominator.bit_length() - 1)
        if found is None:
            continue
        cost, g = found
        if collision is None:
            collision = [len(f), b, cost - cf]
        ag = len(g) - g.count('P')
        k = 2 * r + 1 + a - ag
        if k < 0:
            continue
        E = 2 * r + 1 + cost - cf
        if E < 0:
            continue
        m = q // 3 * (1 << E) - 1
        if 0 <= m < n:
            if not y - z == F(3) ** a / F(2) ** b * (q * 9**r):
                raise ValueError('exact replay failed')
            require(endpoint(y, g + 'V' * k) == m, 'actual reset endpoint')
            first_paying = [len(f), b, cost - cf, g]
            break
    y = q * 9**r - 3
    steps = 0
    while y >= n and steps < 100000:
        y = S(y)
        steps += 1
    if not y < n:
        raise ValueError(('unresolved forward descent', q, r, steps))
    return {
        'q': q,
        'r': r,
        'revival': revival,
        'collision': collision,
        'pay': first_paying,
        'descent_after_packet': steps,
    }


def main():
    evidence_parser(__doc__ or '', quick=False).parse_args()
    check = Checker(quiet=True)
    expected = {12: (1977, 1163, 1163, 1303), 60: (2000, 1223, 1223, 1320)}
    for q in (12, 60):
        rows = [sample(q, r) for r in range(1, 2001)]
        actual = (
            sum(x['revival'] is not None for x in rows),
            sum(x['collision'] is not None for x in rows),
            sum(x['pay'] is not None for x in rows),
            max(x['descent_after_packet'] for x in rows),
        )
        check.check(f'q={q} finite diagnostic', actual == expected[q])
        check.check(
            f'q={q} every collision has a paying witness',
            all(x['collision'] is None or x['pay'] is not None for x in rows),
        )
    # The revival identity is algebraic. Verify its exact running recurrence
    # independently on all prefixes of these two actual post-packet words.
    for q, r in ((12, 5), (60, 6)):
        y = q * 9**r - 3
        z, alpha, total = F(-3), F(1), F(0)
        for _ in range(80):
            letter = 'o' if y % 2 else ('u' if y % 4 == 0 else 'p')
            alpha *= F(3, 2) if letter == 'o' else F(3, 4) if letter == 'u' else F(1, 4)
            if letter != 'o':
                total += 1 / (4 * alpha)
            z = forward(z, letter)
            y = S(y)
            check.check('revival identity', (z + 1) / alpha == -2 + total)
    check.check(
        'ordinary contraction does not force revival',
        forward(forward(F(-3), 'o'), 'p') + 1 == F(-1, 2),
    )
    for v in (F(3), F(1215, 512), F(81, 32)):
        check.check(
            'forward packet increases the inverse potential', (9 * v - 2) / 8 > v > 2
        )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
