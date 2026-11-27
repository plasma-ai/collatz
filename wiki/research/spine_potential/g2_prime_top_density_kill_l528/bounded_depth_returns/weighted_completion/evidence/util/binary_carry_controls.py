"""Countertests and source-cost checks for the two-ended recurrence."""

from util.common import need
from fractions import Fraction
from util.binary_carries import run as enumerate_cells
from util.binary_successors import check, minimum

P, Q, D = (243, 128, 115)


def literal(y, word, multiplier=3):
    if multiplier == 3:
        z, rem = divmod(36 * y - 172, 115)
        need(rem == 0, 'rem == 0')
        x, coordinate = (z - 1, 1)
    else:
        z, rem = divmod(300 * y - 564, 2997)
        need(rem == 0 and z % 3 == 1, 'rem == 0 and z % 3 == 1')
        x, coordinate = ((z - 1) // 3, 3)
    source = x
    for bit in word:
        macro = '1101110' if bit == '0' else '1110110'
        for parity in macro:
            need(x % 2 == int(parity), 'x % 2 == int(parity)')
            x = (multiplier * x + 1) // 2 if x % 2 else x // 2
            need(x > 0, 'x > 0')
    return dict(x_source=source, x_terminal=x, z_terminal=coordinate * x + 1)


def run(recursion):
    out = {}
    collision = recursion['state_failure']
    replays = []
    for label in ('first', 'second'):
        row = collision[label]
        y = row['left']
        terminal, bits = check(y, len(row['word']), True)
        need(
            ''.join(map(str, bits)) == row['word'],
            "''.join(map(str, bits)) == row['word']",
        )
        need(terminal == row['right'], "terminal == row['right']")
        center, _ = check(y, len(row['word']) // 2, True)
        need(center == row['center'], "center == row['center']")
        replays.append(dict(label=label, **literal(y, row['word'])))
    out['collision_literal_replays'] = replays
    prefix = []
    for m in (1, 2, 4, 8, 16, 32):
        unit = pow(P * Q, m + 1, D)
        k = 107 * pow(unit, -1, D) % D
        y0 = k * (P * Q) ** (m + 1)
        y1 = y0 + D * (P * Q) ** m
        need(y0 % D == y1 % D == 107, 'y0 % D == y1 % D == 107')
        for y in (y0, y1):
            left, past = check(y, m, False)
            right, future = check(y, m, True)
            need(past == future == [0] * m, 'past == future == [0] * m')
        need(check(y0, m, True)[0] % Q == 0, 'check(y0, m, True)[0] % Q == 0')
        failure = check(y1, m, True)[0] % Q
        need(failure % 8 == 3, 'failure % 8 == 3')
        prefix.append(
            dict(
                m=m,
                center_good=y0,
                center_bad=y1,
                bad_next_future_residue=failure,
                same_inner_modulus=D * (P * Q) ** m,
            )
        )
    out['fixed_precision_counterexamples'] = prefix
    zero = []
    for length in (1, 8, 32):
        k = 107 * pow(pow(Q, length, D), -1, D) % D
        y = k * Q**length
        end, bits = check(y, length, True)
        need(
            bits == [0] * length and end * Q**length == P**length * y,
            'bits == [0] * length and end * Q ** length == P ** length * y',
        )
        zero.append(
            dict(length=length, source=y, terminal=end, **literal(y, '0' * length))
        )
    out['original_zero_runs'] = zero
    comparisons = []
    for target in (107, 12):
        for row in enumerate_cells(target, 6)['rows'][1:]:
            n = row['n']
            oracle = minimum(n, [target])[0]
            need(oracle['mu'] == row['minimum'], "oracle['mu'] == row['minimum']")
            normalized = Fraction(oracle['mu'] * Q**n, P**n)
            need(
                oracle['source'] - 1 < normalized <= oracle['source'],
                "oracle['source'] - 1 < normalized <= oracle['source']",
            )
            comparisons.append(dict(target=target, n=n, source=oracle['source']))
    out['independent_minima_comparisons'] = comparisons
    p, q, d = (3125, 128, 2997)
    target = 1187 * pow(100, -1, d) % d
    quinary = []
    for length in (1, 4, 12):
        k = target * pow(pow(q, length, d), -1, d) % d
        y = k * q**length
        endpoint = k * p**length
        replay = literal(y, '0' * length, 5)
        need(
            (d * replay['z_terminal'] + 564) // 300 == endpoint,
            "(d * replay['z_terminal'] + 564) // 300 == endpoint",
        )
        quinary.append(dict(length=length, source=y, terminal=endpoint, **replay))
    out['quinary'] = dict(target=target, rows=quinary)
    rows = []
    data = recursion['rows']
    for old, new in zip(data[1:], data[2:]):
        a, _ = check(old['minimum'], old['n'], False)
        b, _ = check(new['minimum'], new['n'], False)
        need(
            new['minimum'] >= P * old['minimum'], "new['minimum'] >= P * old['minimum']"
        )
        need(
            b > Q * (a - 1) and b >= (Q - 1) * a, 'b > Q * (a - 1) and b >= (Q - 1) * a'
        )
        rows.append(
            dict(n=old['n'], source=a, next_source=b, charged_increment=b - Q * (a - 1))
        )
    out['source_increments'] = rows
    return out
