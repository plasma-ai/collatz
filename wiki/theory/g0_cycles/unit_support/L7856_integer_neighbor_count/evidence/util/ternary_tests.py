"""First tests of signed triple completion and literal orientation filtering."""

from __future__ import annotations

import itertools
from fractions import Fraction

from .checks import require
from .completion_tests import FIX, SEEDS, closure, literal, odd_part, support


def triple(a, b, c):
    den = c * (a + b + 1) - a * b
    return None if den == 0 else Fraction(a * b * (c + 1), den)


def triples(vals):
    new = {}
    for a, b in itertools.combinations_with_replacement(vals, 2):
        for c in vals:
            t = triple(a, b, c)
            if t is not None and t > 0 and (t.denominator == 1) and (t not in vals):
                new.setdefault(int(t), (a, b, c))
    return new


def path(n, length):
    result = []
    while len(result) < length and n > 26:
        result.append(n)
        n, _ = odd_part(3 * n + 1)
    return result


def run(data):
    old = data['completion_tests']
    out = {}
    for name, F in FIX.items():
        if name in ['Q47', 'R47']:
            vals = [Fraction(3 * n, 47) for n, _, _ in F['rows']]
        else:
            vals = [min(F['mult'] * n, 2**e * y) for n, e, y in F['rows']]
        new = triples(vals)
        row = dict(
            source=list(map(str, vals)),
            new={str(t): list(map(str, par)) for t, par in new.items()},
        )
        if name not in ['Q47', 'R47']:
            C = old['controls'][name]['both']
            nc = triples(C)
            row.update(
                from_closed={str(t): par for t, par in nc.items()},
                literal=literal(sorted(new), F['mult'], F['c']),
            )
        elif name == 'Q47':
            scaled = {}
            for a, b in itertools.combinations_with_replacement(vals, 2):
                for c in vals:
                    t = triple(a, b, c)
                    if t is not None and t > 0 and ((47 * t).denominator == 1):
                        scaled[str(int(47 * t))] = list(map(str, (a, b, c)))
            row['cleared_gap47_outputs'] = scaled
        out[name] = row
    out['ordinary_paths'] = []
    for n in [
        35,
        49,
        55,
        65,
        77,
        95,
        127,
        255,
        1001,
        10001,
        100001,
        1000001,
        10000001,
        10**15 + 1,
    ]:
        states = path(n, 20)
        states = [x for x in states if x % 3]
        vals = sorted({3 * x for x in states})
        C, _ = closure(set(vals) | SEEDS)
        direct = triples(vals)
        require(
            all((t % 3 == 0 and t // 3 % 3 for t in direct)),
            'Exact obligation failed: all((t % 3 == 0 and t // 3 % 3 for t in direct))',
        )
        rows = literal(sorted(direct))
        out['ordinary_paths'].append(
            dict(
                start=n,
                states=states,
                closure_size=len(C),
                new_direct=direct,
                literal=rows,
                beyond_both=sorted(set(direct) - set(C)),
            )
        )
    states = [143, 215, 323, 485, 91]
    require(
        [odd_part(3 * x + 1)[0] for x in states] == [215, 323, 485, 91, 137],
        'Exact obligation failed: [odd_part(3 * x + 1)[0] for x in states] == [215, 323, 485, 91, 137]',
    )
    C, _ = closure({3 * x for x in states} | SEEDS)
    t = triple(429, 645, 273)
    require(
        t == 4521 and t not in C, 'Exact obligation failed: t == 4521 and t not in C'
    )
    Cp, parents = closure(set(C) | {int(t)})
    require(
        3 * 1507 + 1 == 2 * 2261, 'Exact obligation failed: 3 * 1507 + 1 == 2 * 2261'
    )
    require(
        3 * 2261 + 1 == 2**7 * 53,
        'Exact obligation failed: 3 * 2261 + 1 == 2 ** 7 * 53',
    )
    out['contiguous_witness'] = dict(
        states=states,
        binary=C,
        triple=4521,
        repaired_binary=Cp,
        parents=parents,
        literal=literal(Cp),
        next_leak=53,
    )
    S = support([Fraction(t) for n in states for t in (3 * n, 3 * n + 1)])
    require(53 not in S, 'Exact obligation failed: 53 not in S')
    require(
        set(support([Fraction(t) for t in (4521, 4522)])) <= set(S),
        'Exact obligation failed: set(support([Fraction(t) for t in (4521, 4522)])) <= set(S)',
    )
    out['contiguous_witness'].update(
        support=S, bound=2 * 3 ** (len(S) - 1) - 2 ** (len(S) - 1)
    )
    C, _ = closure([1, 2, 4, 6])
    extra = triples(C)
    out['atoms7'] = dict(binary=C, triple_new=extra)
    R = lambda t: Fraction(t + 1, t)
    value = R(1) ** 2 * R(2) ** (-2) * R(5) ** (-4) * R(6)
    require(
        value == R(4374) and 4374 not in C and (not extra),
        'Exact obligation failed: value == R(4374) and 4374 not in C and (not extra)',
    )
    out['atoms7']['nine_factor_escape'] = dict(
        exponents={1: 2, 2: -2, 5: -4, 6: 1}, ratio=str(value), parameter=4374
    )
    return out
