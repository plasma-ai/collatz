"""Two-register unit descent and a fixed-increment modular obstruction.

Both registers may contain computed representatives.  This is explicitly
larger than the one-register rule with canonical increments only.
"""

from fractions import Fraction as F
from math import gcd
from .module_normal_form import Module, pack, data, need, strip, norm, image
from .cross_block import value, controls


def pair_reduce(vs, pair):
    pair = [list(c) for c in pair]
    steps = []
    while True:
        zz = [sum((c * v for c, v in zip(C, vs))) for C in pair]
        need(all(zz), 'two nonzero evaluated registers')
        aa = [strip(z) for z in zz]
        if aa[0] == aa[1]:
            break
        j = 0 if aa[0] > aa[1] else 1
        k = 1 - j
        sign = -1 if aa[j] % 3 == aa[k] % 3 else 1
        u = [abs(z) // strip(z) for z in zz]
        p = (1 if zz[j] > 0 else -1) * u[k]
        q = sign * (1 if zz[k] > 0 else -1) * u[j]
        common = gcd(p, q)
        p, q = (p // common, q // common)
        raw = [p * x + q * y for x, y in zip(pair[j], pair[k])]
        content = gcd(*raw)
        new = [x // content for x in raw]
        nz = sum((c * v for c, v in zip(new, vs)))
        need(
            nz and 3 * strip(nz) <= max(aa),
            'each unequal-value update cuts the larger norm by at least three',
        )
        need(strip(p) == strip(q) == 1, 'both relative multipliers are units')
        steps.append(
            {
                'updated_register': j,
                'p': str(p),
                'q': str(q),
                'nonunit_content': str(strip(content)),
                'new_stripped_numerator': str(strip(nz)),
            }
        )
        pair[j] = new
    return (pair, steps)


def full_module_case(label, w, d, ns, ls, un, q=3, c=1):
    mod = Module(w, ls, q, c)
    vs = [value(lift, un) for lift in mod.lifts]
    Q = strip(gcd(*vs)) if vs else 0
    nonzero = [j for j, v in enumerate(vs) if v]
    if len(nonzero) == 2:
        pair, steps = pair_reduce(vs, [[1, 0], [0, 1]])
        need(
            all((s['nonunit_content'] == '1' for s in steps)),
            'unit updates of a module basis retain a module basis',
        )
        need(
            all((strip(sum((a * b for a, b in zip(C, vs)))) == Q for C in pair)),
            'two-register descent reaches the exact value ideal generator',
        )
        actual = {}
        for z, lift in zip(pair[0], mod.lifts):
            for i, v in lift.items():
                actual[i] = actual.get(i, 0) + z * v
        need(
            sum(actual.values()) == sum((v * ls[i] for i, v in actual.items())) == 0,
            'terminal representative is a literal integer annular vector',
        )
        need(strip(value(actual, un)) == Q, 'actual coefficients realize the minimum')
        count = len(steps)
    else:
        count = 0
    rec = {
        'case': label,
        'rank': mod.rank,
        'denominator': str(d),
        'value_ideal_numerator': str(Q),
        'minimum_norm': str(F(Q, d)),
        'unit_updates': count,
    }
    return rec


def fixed_increment_control():
    group = {1}
    while True:
        more = group | {g * u % 73 for g in group for u in (-1, 2, 3)}
        if more == group:
            break
        group = more
    squares = {x * x % 73 for x in range(1, 73)}
    need(
        group == squares and len(group) == 36 and (5 not in group),
        'signed 2,3 units modulo 73 are exactly the squares, and 5 is not one',
    )
    pair, steps = pair_reduce([5, 73], [[1, 0], [0, 1]])
    need(
        all((strip(5 * C[0] + 73 * C[1]) == 1 for C in pair)),
        'two registers overcome the fixed-increment residue obstruction',
    )
    return {
        'modulus': 73,
        'unit_group_order': 36,
        '5_in_unit_group': False,
        'fixed_increment_strict_escape': False,
        'two_register_terminal_vectors': pair,
        'two_register_steps': len(steps),
        'two_register_minimum_norm': '1/5',
    }


def run():
    out = []
    for name in ('W1', 'W2'):
        w, d, ns, ts, ls, un = data(name)
        out.append(full_module_case(name, w, d, ns, ls, un))
    for w in ([1] * 4 + [4], [1] * 3 + [4] + [1] * 5 + [4]):
        w, d, ns, ts, ls, un = pack(w)
        out.append(full_module_case(str(w), w, d, ns, ls, un))
    for ctl in controls():
        q, c, w = (ctl['q'], ctl['c'], ctl['word'])
        w, d, ns, ts, ls, un = pack(w, q, c)
        rec = full_module_case(str((q, c, ctl['seed'])), w, d, ns, ls, un, q, c)
        need(F(rec['minimum_norm']) >= 1, 'integer control cannot certify')
        out.append(rec)
    obstruction = fixed_increment_control()
    return {'modules': out, 'fixed_increment': obstruction}
