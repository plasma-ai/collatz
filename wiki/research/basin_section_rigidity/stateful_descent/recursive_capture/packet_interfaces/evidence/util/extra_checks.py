"""Exact tests of the discarded sign-only argument and cancellation fixtures."""

from fractions import Fraction as F
from pathlib import Path
import json

OUT = Path(__file__).resolve().parents[1] / 'output'
OUT.mkdir(exist_ok=True)


def step(x):
    if isinstance(x, int):
        if x & 1:
            return ((3 * x + 1) // 2, 'o')
        if x % 4 == 0:
            return (3 * x // 4, 'u')
        return ((x - 2) // 4, 'p')
    r = x.numerator * pow(x.denominator, -1, 4) % 4
    if r % 2:
        return ((3 * x + 1) / 2, 'o')
    if r == 0:
        return (3 * x / 4, 'u')
    return ((x - 2) / 4, 'p')


x = F(135, 13)
values = [x]
for ch in 'oouuu':
    x, actual = step(x)
    if actual != ch:
        raise ValueError('rational literal guard')
    values.append(x)
if x != values[0] or any((x <= 0 or x.denominator == 1 for x in values)):
    raise ValueError('rational cycle')
if step(4)[0] != 3 or 4 * 3 // 3 != 4:
    raise ValueError('U/forward retrace')
if step(3)[0] != 5 or (2 * 5 - 1) // 3 != 3:
    raise ValueError('forward/V retrace')
if step(78)[0] != 19:
    raise ValueError('descent counterexample')
out = dict(
    rational_positive_cycle=[str(x) for x in values],
    unchanged_original_loops=[[3, 4, 3], [3, 5, 3]],
    unit_return_counterexample=[78, 19],
)
(OUT / 'extra_checks.json').write_text(json.dumps(out, indent=2))
print(json.dumps(out))
