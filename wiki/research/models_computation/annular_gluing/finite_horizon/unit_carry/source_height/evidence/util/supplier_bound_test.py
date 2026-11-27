"""Exact first tests of the logarithmic consequence of the coarse supplier."""

from util.source_cells import step, H, analyse
import json
from pathlib import Path


def first_guard(m, c, W, mult=3, add=1):
    n, A = (m, 0)
    K0 = H(m, c)
    n1, a0 = step(m, mult, add)
    K1 = a0 + H(n1, c)
    for t in range(1, K1 + 1):
        n, a = step(n, mult, add)
        A += a
        if A > K1:
            return None
        D = max(0, A + H(n, c) - K0)
        if n**10 << 10 * A + (W - 10) * D < m**10 << W * t:
            return (t, n)
    return None


if 3**12 <= 2**19 or 6**4 <= 2 * 5**4:
    raise AssertionError('rational logarithm certificates failed')
sources = list(range(3, 1024, 2)) + [
    1723519,
    3732423,
    5649499,
    6649279,
    8400511,
    9973919,
    10507503,
    13298559,
    14960879,
    15761255,
    16408062403,
    10383226991,
]
out = {}
for c, W, num, den in [(16, 19, 79, 1620), (32, 30, 3, 248)]:
    checks = 0
    missing = []
    for m in sources:
        guard = first_guard(m, c, W)
        if guard is None:
            missing.append(m)
            continue
        t, n = guard
        if n >= m or n**den << num * t >= m**den:
            raise AssertionError((c, W, m, t, n))
        checks += 1
    out[f'{c},{W}'] = dict(
        guarded_sources=checks,
        survivors=missing,
        exact_bound=f'n_t^{den} * 2^({num}t) < m^{den}',
    )
if first_guard(1723519, 16, 19) is not None or analyse(1723519)['first_rank_drop'] != 1:
    raise AssertionError('Q16 refutation must retain P16 at its witness')
if out['16,19']['guarded_sources'] != 512 or out['32,30']['guarded_sources'] != 523:
    raise AssertionError('declared finite census')
out['native_controls'] = []
for c, W, controls in [
    (16, 19, [(3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 27)]),
    (32, 30, [(3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17)]),
]:
    for mult, add, m in controls:
        if first_guard(m, c, W, mult, add) is not None:
            raise AssertionError('native cycle must retain a guard failure')
        out['native_controls'].append(dict(c=c, W=W, mult=mult, add=add, m=m))
