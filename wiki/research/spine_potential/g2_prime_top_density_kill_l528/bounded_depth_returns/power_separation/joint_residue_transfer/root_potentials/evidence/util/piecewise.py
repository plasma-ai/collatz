"""Exact finite coefficient constraints and one independently reconstructed failure."""
import json
from fractions import Fraction
from pathlib import Path
from .local_checks import counts, forward, in_d, v2
from .common import require

def check():
    HERE = Path(__file__).resolve().parents[1] / 'assets'
    fit = json.loads((HERE / 'two_planes.json').read_text())
    weights = [[Fraction(x) for x in group] for group in fit['weights']]
    require(len(weights) == 2 and all((len(g) == 64 and min(g) >= 0 for g in weights)), 'len(weights) == 2 and all((len(g) == 64 and min(g) >= 0 for g in weights))')

    def value(c):
        return max((sum((w * n for w, n in zip(g, c))) for g in weights))
    rows = json.loads((HERE / 'fit_constraints.json').read_text())
    require(len(rows) == 180, 'len(rows) == 180')
    require(all((value(r['ca']) >= r['cost'] + value(r['cb']) for r in rows)), "all((value(r['ca']) >= r['cost'] + value(r['cb']) for r in rows))")
    new = json.loads((HERE / 'power_constraints.json').read_text())
    failures = []
    for i, row in enumerate(new):
        margin = value(row['ca']) - row['cost'] - value(row['cb'])
        require(margin == Fraction(row['margin']), "margin == Fraction(row['margin'])")
        require((margin >= 0) == row['passed'], "(margin >= 0) == row['passed']")
        if margin < 0:
            failures.append(i)
    require(len(failures) == 8, 'len(failures) == 8')
    first = new[failures[0]]
    a = first['a']
    power = 3 ** (3 * a + 2)
    z, remainder = divmod(7 * (power - 1), 22)
    require(remainder == 0 and 22*z+7 == 7*power, 'literal original power')
    root, remainder = divmod(28*(1 << (4*a))-8, 11)
    require(remainder == 0 and root.bit_length() == 4*a+2,
            'exact original root and input length')
    require((2*root-1) % 3 != 0, 'complete greedy root')
    before_two, remainder = divmod(28*3**(3*a)-8, 11)
    require(remainder == 0 and v2(before_two) == 2 and before_two % 3 != 0,
            'terminal depth-two departure and greedy final inverse')
    # The formula for each preceding cut is
    # (28*27^j*16^(a-j)-8)/11, 0<=j<a. Its depth is exactly three.
    require(11*root+8 == 28*(1 << (4*a))
            and 11*before_two+8 == 28*3**(3*a), 'same-root three-run identity')
    require(forward(before_two)[0] == z and first['prefix_time'] == 4*a+3
            and first['prefix_time'] >= root.bit_length(), 'literal late power cut')
    for _ in range(first['cut']):
        z, _ = forward(z)
    y = z
    cost = 0
    for _ in range(4):
        require(in_d(y), 'in_d(y)')
        y, dt = forward(y)
        cost += dt
        require(in_d(y), 'in_d(y)')
    require(counts(z, 6) == first['ca'] and counts(y, 6) == first['cb'], "counts(z, 6) == first['ca'] and counts(y, 6) == first['cb']")
    require(cost == first['cost'], "cost == first['cost']")
    require(value(counts(z, 6)) - cost - value(counts(y, 6)) < 0, 'value(counts(z, 6)) - cost - value(counts(y, 6)) < 0')
    z = 4
    time = 0
    for _ in range(4):
        z, cost = forward(z, 3, -1)
        time += cost
    require(z == 4 and value(counts(4, 6)) - time - value(counts(z, 6)) == -12, 'z == 4 and value(counts(4, 6)) - time - value(counts(z, 6)) == -12')
    points = [14743768]
    times = [0]
    for d in (3, 3, 2, 2, 2, 3):
        z, dt = forward(points[-1], 5, 1)
        require(in_d(z) and z % 3 == 1, 'in_d(z) and z % 3 == 1')
        points.append(z)
        times.append(times[-1] + dt)
    quinary = []
    for i in range(3):
        cost = times[i + 4] - times[i]
        margin = value(counts(points[i], 6)) - cost - value(counts(points[i + 4], 6))
        quinary.append(dict(cut=i, prefix_time=times[i], cost=cost, late_premise=times[i] >= points[0].bit_length(), drift_passed=margin >= 0, margin=str(margin)))
    report = dict(exact_fit_rows=len(rows), fresh_power_rows=len(new), fresh_power_failures=len(failures), signed_four_block_margin=-12, independent_power_witness=dict(a=a, cut=first['cut'], time=first['cost']), quinary=quinary)
    return report
