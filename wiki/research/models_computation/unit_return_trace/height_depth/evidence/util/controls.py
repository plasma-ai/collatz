"""Exact cycle-weight and measure-convention tests for the revised sketch."""
from fractions import Fraction as F
import importlib.util
import json
import math
from pathlib import Path
from checks import require
BASE = Path(__file__).resolve().parents[1] / 'output'
BASE.mkdir(exist_ok=True)
spec = importlib.util.spec_from_file_location('retained_density', Path(__file__).resolve().parents[3] / 'arithmetic_boundary/evidence/util/density.py')
old = importlib.util.module_from_spec(spec)
spec.loader.exec_module(old)

def next_law(m, b, old, den):
    period = (m - 1) * len(old)
    M = m * len(old)
    ys = []
    y = 1
    for _ in range(period):
        ys.append(y)
        y = 2 * y % M
    require(y == 1 and len(set(ys)) == period, 'failed check at source line 24')
    f = [old[(v - 1) // m] if v % m == 1 else 0 for v in ys]
    factor = b ** period - 1
    current = 0
    for a in range(1, period + 1):
        current = b * current + f[a % period]
    first = current
    nums = [0] * M
    for j, y in enumerate(ys):
        nums[y] = (b - 1) * current
        current = b * current - factor * f[(j + 1) % period]
    require(current == first, 'failed check at source line 35')
    nd = den * factor
    require(min(nums) >= 0 and sum(nums) == nd, 'failed check at source line 37')
    for r in range(len(old)):
        require(sum((nums[r + j * len(old)] for j in range(m))) * den == old[r] * nd, 'failed check at source line 39')
    return (nums, nd)
profiles = [('terminal', (4,), 3, 3, 1), ('rational19_5', (8, 2, 2), 3, 3, 1), ('rational5_7', (8, 2), 3, 3, 1), ('minus3_5', (4, 2), 3, 3, -1), ('minus3_17', (16, 2, 2, 2, 4, 2, 2), 3, 3, -1), ('plus5_13_b3', (32, 2, 2), 5, 3, 1), ('plus5_17_b3', (8, 2, 8), 5, 3, 1), ('plus5_13_b5', (32, 2, 2), 5, 5, 1), ('plus5_17_b5', (8, 2, 8), 5, 5, 1)]
result = []
for m, b, depth in ((3, 3, 8), (5, 3, 4), (5, 5, 4)):
    ps = [p for p in profiles if p[2:4] == (m, b)]
    values = {name: old.solve_profile(Q, m, sign) for name, Q, _, _, sign in ps}
    hs = {name: [F(1)] for name, *_ in ps}
    nums, den = ([1], 1)
    for k in range(1, depth + 1):
        nums, den = next_law(m, b, nums, den)
        for name, Q, _, _, sign in ps:
            z = sign * values[name][0]
            residue = z.numerator * pow(z.denominator, -1, len(nums)) % len(nums)
            hs[name].append(F(len(nums) * nums[residue], den))
    for name, Q, _, _, sign in ps:
        r = len(Q)
        A = sum((q.bit_length() - 1 for q in Q))
        W = F((m * (b - 1)) ** r, b ** A)
        for k in range(depth - r + 1):
            require(hs[name][k + r] >= W * hs[name][k], 'failed check at source line 72')
        result.append(dict(name=name, Q=Q, values=list(map(str, values[name])), denominator=math.lcm(*(v.denominator for v in values[name])), r=r, A=A, b=b, W=str(W), depth=depth, density_values=[float(h) for h in hs[name]]))
        print(name, 'W=', W, 'root diagnostic=', float(W) ** (1 / r), flush=True)
path = [F(5, 7)]
for a in (1, 2):
    path.append((2 ** a * path[-1] - 1) / 3)
require(path == [F(5, 7), F(1, 7), F(-1, 7)], 'failed check at source line 84')
r, A = (306, 485)
Q = tuple((2 ** ((j + 1) * A // r - j * A // r) for j in range(r)))
xs = old.solve_profile(Q)
require(min(xs) > 1025 and all((x.denominator > 1 for x in xs)), 'failed check at source line 90')
require(6 ** r * 20 ** r > 3 ** A * 21 ** r, 'failed check at source line 91')
require(2 ** 317 > 3 ** 200, 'failed check at source line 92')
require(9228 ** 317 * 7 ** 200 < 40 ** 200 * 3075 ** 317, 'failed check at source line 93')
pole_cancellations = []
for r, omega in ((2, F(2)), (7, F(3, 2))):
    a = [omega ** j for j in range(r)]
    product = [F(0)] * (r + 1)
    for j, c in enumerate(a):
        product[j] += c
        product[j + 1] -= omega * c
    require(product == [F(1)] + [F(0)] * (r - 1) + [-omega ** r], 'failed check at source line 105')
    pole_cancellations.append(dict(length=r, weight=str(omega), uncancelled_scalar_denominator='1-omega*t'))
out = dict(controls=result, rational_zero_crossing=list(map(str, path)), scalar_pole_cancellation_controls=pole_cancellations, high_rational=dict(r=306, A=A, minimum=str(min(xs)), maximum=str(max(xs)), nonintegral=True, weight_exceeds_21_20_power=True), cycle_overshoot_integer_comparisons=True)
(BASE / 'controls.json').write_text(json.dumps(out, indent=2))
print('All exact projectivity, cycle lower-bound, lattice, and overshoot checks passed.')
