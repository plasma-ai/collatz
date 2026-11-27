"""Exact replay and the power-of-two obstruction for a genuine-min finite fit."""

from fractions import Fraction
import json, math
from runtime import P, ASSETS

m = json.loads((ASSETS / 'failed_models.json').read_text())[0]
S = m['supports']
W = [[[Fraction(x) for x in row] for row in mat] for mat in m['weights']]
ini = list(map(Fraction, m['initial']))
scale = math.lcm(
    *[x.denominator for mat in W for row in mat for x in row],
    *[x.denominator for x in ini],
)
W = [[[int(x * scale) for x in row] for row in mat] for mat in W]
ini = [int(x * scale) for x in ini]


def step(x, b):
    return [
        max(0, (min if (b, i) == (1, 0) else max)(x[j] + W[b][i][j] for j in S[b][i]))
        for i in range(3)
    ]


cache = {1: ini}
active = {j: None for j in S[1][0]}
for n in range(2, 10001):
    old = cache[n // 2]
    b = n % 2
    if b:
        values = {j: old[j] + W[1][0][j] for j in S[1][0]}
        v = min(values.values())
        hits = [j for j, x in values.items() if x == v]
        if v > 0 and len(hits) == 1 and active[hits[0]] is None:
            active[hits[0]] = n
    cache[n] = step(old, b)
slacks = []
for n in [171, 339, 595, 659, 675]:
    y = (3 * n + 1) // 2
    slack = n.bit_length() - y.bit_length() + Fraction(cache[n][0] - cache[y][0], scale)
    if slack >= 0:
        raise RuntimeError(('counterexample disappeared', n))
    slacks.append([n, y, str(slack)])
z = Fraction(W[0][0][0], scale)
a = Fraction(W[1][0][0], scale)
p0 = Fraction(ini[0], scale)
if S[0][0] != [0] or 0 not in S[1][0] or not (-1 <= z < 0 and a + z < 0):
    raise RuntimeError('power-family hypotheses')
r = math.ceil((p0 - a) / (-z - a)) + 1
x = ini[:]
for k in range(r):
    x = step(step(x, 0), 1)
y = ini[:]
for k in range(2 * r + 1):
    y = step(y, 0)
slack = -1 + Fraction(x[0] - y[0], scale)
if slack >= 0 or Fraction(x[0], scale) > max(0, a):
    raise RuntimeError('power-family failure')
# The symbolic integers are x=(4**(r+1)-1)/3 and y=2**(2*r+1).
# Their full decimal expansion is unnecessary for exact replay.
if not (3**7 > 2**11 and 3**12 > 2**19):
    raise RuntimeError('rational lower bounds')
out = {
    'unique_odd_min_argument_first_occurrences': active,
    'finite_odd_failures': slacks,
    'power_family': {
        'r': r,
        'x_formula': '(4^(r+1)-1)/3',
        'y_formula': '2^(2r+1)',
        'x_readout': str(Fraction(x[0], scale)),
        'y_readout': str(Fraction(y[0], scale)),
        'slack': str(slack),
        'self_zero': str(z),
        'self_one': str(a),
    },
    'exact_rational_filters': [
        'log2(3)-1 > 7/12 by 3^12>2^19',
        '2*(q0-1)>4/9 by 3^7>2^11',
    ],
}
(P / 'fit_repair_checks.json').write_text(json.dumps(out, indent=2) + '\n')
print(json.dumps(out, indent=2))
