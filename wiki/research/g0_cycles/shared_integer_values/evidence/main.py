"""Exact finite evidence for the shared-value arithmetic-selection argument.

Full run: seconds to a minute, below 512 MiB. Reconstructs the literal
L2171 center, exactly reruns three stated 416-modulus grids, and checks
retained rectangles, incidence circuits, zero transports and integer
controls. Reads local literal witnesses and the L2171 fixture; no
cached success, floating-point decision, or uniform exclusion.
"""

import json
from fractions import Fraction
from pathlib import Path

from util.arithmetic import core, rational_cycle
from util.circuits import study as circuit_study
from util.collision import study as collision_study
from util.selection import exact_select
from util.transport import chain

from tools import Checker, evidence_parser

FIXTURE = (
    Path(__file__).resolve().parents[4]
    / 'theory/g0_cycles/L2171_bounded_combination_hybrid_obstruction/evidence/assets/fixture.json'
)


def odd_step(value, multiplier=3, offset=1):
    n = multiplier * value + offset
    e = 0
    while n % 2 == 0:
        n //= 2
        e += 1
    return n, e


def valid_cycle(P, Q, word, multiplier=3, offset=1):
    return (
        len(P) == len(word)
        and len(set(P)) == len(P)
        and Q > 0
        and Q % 2 == 1
        and all(p > 0 and p % 2 == 1 for p in P)
        and all(
            multiplier * p + offset * Q == (1 << e) * P[(i + 1) % len(P)]
            for i, (p, e) in enumerate(zip(P, word))
        )
    )


def is_rectangle(values, A, B):
    a, b, c, d = values
    return (
        a % A == b % A
        and c % A == d % A
        and a % A != c % A
        and a % B == c % B
        and b % B == d % B
        and a % B != b % B
        and a - b - c + d == 0
    )


def is_simple_incidence_cycle(P, indices, A, B):
    """Check one connected circuit, including distinct edges and degree two."""
    graph = {}
    cells = set()
    for i in indices:
        u, v = (0, P[i] % A), (1, P[i] % B)
        if (u, v) in cells:
            return False
        cells.add((u, v))
        graph.setdefault(u, set()).add(v)
        graph.setdefault(v, set()).add(u)
    if not graph or any(len(neighbors) != 2 for neighbors in graph.values()):
        return False
    stack = [next(iter(graph))]
    seen = set()
    while stack:
        u = stack.pop()
        if u not in seen:
            seen.add(u)
            stack.extend(graph[u] - seen)
    return len(seen) == len(graph)


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker()
    data = json.loads(FIXTURE.read_text())
    witnesses = json.loads(
        (Path(__file__).parent / 'assets/witnesses.json').read_text()
    )
    P, Q = rational_cycle(data['word'])
    check.check(
        'fixture reconstructs a positive primitive rational cycle',
        valid_cycle(P, Q, data['word']) and min(P) > Q and len(P) == 306,
    )
    ordered = sorted(range(len(P)), key=lambda i: P[i])
    for n, r in [(100, 1), (100, 2), (60, 3)]:
        found = exact_select(P, Q, ordered[:n], r)
        expected = witnesses['selection'][f'fixture_{n}_{r}']
        found.pop('decimal', None)
        check.check(
            f'exact selection grid n={n}, r={r}',
            json.loads(json.dumps(found)) == expected,
        )
    C = witnesses['circuit']
    coeff = [int(i in C['positive']) - int(i in C['negative']) for i in range(len(P))]
    N = sum(c * p for c, p in zip(coeff, P))
    A, B = 1 << C['s'], 3 ** C['t']
    balanced = True
    for modulus in [A, B]:
        for residue in {P[i] % modulus for i, c in enumerate(coeff) if c}:
            balanced &= sum(c for c, p in zip(coeff, P) if p % modulus == residue) == 0
    check.check(
        'literal ten-value incidence circuit and certificate',
        balanced
        and len(C['positive']) == len(C['negative']) == 5
        and len(set(C['positive'] + C['negative'])) == 10
        and is_simple_incidence_cycle(P, C['positive'] + C['negative'], A, B)
        and N != 0
        and N % (A * B) == 0
        and Fraction(450, 1000) < Fraction(core(N), Q) < Fraction(451, 1000),
    )
    cs = circuit_study('fixture', P, Q)['summary']
    check.check(
        'all declared high-modulus fixture graphs are forests',
        cs['depth_pairs'] == 624
        and cs['high_depth_pairs'] == 44
        and cs['high_cycles'] == 0
        and cs['high_duplicates'] == 0,
    )

    off17 = witnesses['offset17']
    values, word = off17['values'], off17['word']
    check.check(
        'literal offset-17 clearing and its normalized center',
        valid_cycle(values, 1, word, offset=17)
        and valid_cycle(values, 17, word)
        and min(values) > 17,
    )
    quartet = [values[i] for i in [0, 3, 2, 9]]
    check.check(
        'normalized zero rectangle has singleton occupied cells',
        is_rectangle(quartet, 16, 9)
        and [(p * pow(17, -1, 16) % 16, p * pow(17, -1, 9) % 9) for p in quartet]
        == [(9, 2), (9, 8), (11, 2), (11, 8)]
        and len({(p % 16, p % 9) for p in values}) == 18
        and 144 * 17 > 2 * (max(values) - min(values)),
    )
    check.check(
        'integer offset-17 zero rectangle',
        is_rectangle([59, 91, 113, 145], 32, 27)
        and 864 > 2 * (max(values) - min(values)),
    )
    seq = []
    n = 27
    while n != 1 and n not in seq and len(seq) < 1000:
        seq.append(n)
        n, _ = odd_step(n)
    seq.append(n)
    check.check(
        'ordinary trajectory and its zero rectangle',
        n == 1
        and max(seq) - min(seq) == 3076
        and all(v in seq for v in [107, 395, 1079, 1367])
        and is_rectangle([107, 395, 1079, 1367], 32, 243)
        and 32 * 243 > 2 * (max(seq) - min(seq)),
    )
    vs = [107, 395, 1079, 1367]
    result = []
    for _ in range(6):
        v = vs[0] - vs[1] - vs[2] + vs[3]
        result.append(None if v == 0 else core(v))
        vs = [odd_step(x)[0] for x in vs]
    check.check(
        'six transported transient rectangles', result == [None, None, 1, 205, 131, 125]
    )
    off5 = data['zero_sum_control']
    ch5 = chain(
        off5['values'],
        5,
        off5['word'],
        [(0, 1), (14, 1), (2, -1), (3, -1)],
        3 * len(off5['word']),
    )
    ch17 = chain(values, 17, word, [(0, 1), (3, -1), (2, -1), (9, 1)], 3 * len(word))
    check.check(
        'offset-five zero transport, three periods checked',
        [r['normalized_evaluation'] for r in ch5[:8]] == [0, 0, 0, 0, 7, 17, 16, 27],
    )
    check.check(
        'offset-17 zero transport, three periods checked',
        [r['normalized_evaluation'] for r in ch17[:8]] == [0, 0, 0, 0, 0, -1, -2, -2],
    )
    check.check(
        'midpoint does not preserve the odd branch',
        odd_step(17, offset=-1) == (25, 1)
        and odd_step(37, offset=-1) == (55, 1)
        and odd_step(27, offset=-1) == (5, 4)
        and (25 + 55) // 2 == 40,
    )
    i, j, L = 254, 259, 4
    S = sum(data['word'][i : i + L])
    ratio = Fraction(P[i + L] - P[j + L], P[i] - P[j])
    check.check(
        'actual transported pair gives a zero linear form',
        data['word'][i : i + L] == data['word'][j : j + L]
        and S == 5
        and ratio == Fraction(81, 32)
        and 3**L - (1 << S) * ratio == 0,
    )

    controls = {
        'minus5': ([5, 7], [1, 2], 3, -1),
        'minus17': ([17, 25, 37, 55, 41, 61, 91], [1, 1, 1, 2, 1, 1, 4], 3, -1),
        'five13': ([13, 33, 83], [1, 1, 5], 5, 1),
        'five17': ([17, 43, 27], [1, 3, 3], 5, 1),
        'offset59': ([217, 355, 281, 451, 353, 559], [1, 2, 1, 2, 1, 3], 3, 59),
        'offset5': (off5['values'], off5['word'], 3, 5),
        'offset17': (values, word, 3, 17),
        'trivial': ([1], [2], 3, 1),
    }
    for name, (p, e, m, c) in controls.items():
        check.check(name + ': actual integer cycle', valid_cycle(p, 1, e, m, c))
        for r in range(1, min(3, len(p)) + 1):
            out = exact_select(p, 1, range(len(p)), r, prime=m)
            check.check(
                name + f': r={r} has no false separation',
                'minimum_on_grid' not in out or Fraction(out['minimum_on_grid']) >= 1,
            )
        circuit_study(name, p, 1, prime=m)
    for name, q in [('offset59', 59), ('offset5', 5)]:
        p = controls[name][0]
        for r in [1, 2, 3]:
            out = exact_select(p, q, range(len(p)), r)
            check.check(
                name + f': normalized r={r} detects denominator',
                Fraction(out['minimum_on_grid']) == Fraction(1, q),
            )
    for name, q, p, e in [
        ('normalized5', 5, off5['values'], off5['word']),
        ('normalized17', 17, values, word),
    ]:
        out = collision_study(p, q, e)
        bad = out[-1]['bad']
        check.check(
            name + ': pair/triple zero rows give bad division at depth two',
            out[-1]['depth'] == 2
            and bad is not None
            and Fraction(bad['rhs'], bad['coefficient_gcd'])
            == (Fraction(-1993, 5) if q == 5 else Fraction(61, 17)),
        )
        cleared = collision_study(p, 1, e, offset=q)
        check.check(
            name + ': integer clearing survives primitive divisions',
            all(row['bad'] is None for row in cleared),
        )
    minus = controls['minus17']
    out = collision_study(minus[0], 1, minus[1], offset=-1)
    check.check(
        'negative forcing survives all zero-row elimination tests',
        all(row['bad'] is None for row in out),
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
