"""Recompute the retained finite native pair certificates from exact inputs.

No mathematical conclusion depends on a cached success flag or approximate log.
"""

from .core import need
from fractions import Fraction as F
from pathlib import Path
from math import gcd
import json
from sympy import Poly, symbols
from .core import R, filter_price, path, source

BASE = Path(__file__).resolve().parents[1] / 'assets'
X = symbols('x')


def poly(c, prime=None):
    return Poly.from_list(c[::-1], X, **{'modulus': prime} if prime else {})


def check_pair(record, original=None, start=0):
    word = list(map(int, record['word']))
    need(all(e in (0, 1) for e in word), 'binary domain')
    g = record['g'] if original is None else original[start]
    gs = path(g, word)
    m = record['m']
    ws = record['witnesses']
    cs = [w['c'] for w in ws]
    p = record['coprime_prime']
    need(
        all((poly(c, p).degree() == poly(c).degree() for c in cs)),
        'exact finite obligation',
    )
    need(poly(cs[0], p).gcd(poly(cs[1], p)).degree() == 0, 'exact finite obligation')
    need(max(len(cs[0]) - 2, len(cs[1]) - 2) <= m, 'exact finite obligation')
    floors = []
    differences = []
    for c, w in zip(cs, ws):
        outputs = [
            sum((a * word[i + j] for j, a in enumerate(c))) for i in range(m + 1)
        ]
        values = [sum((a * gs[i + j] for j, a in enumerate(c))) for i in range(m + 2)]
        need(len(set(outputs)) == 1, 'exact finite obligation')
        difference = values[1] - values[0]
        need(difference % 8**m == 0, 'exact finite obligation')
        f, u = filter_price(c, m)
        need(f == F(w['price']) and u == F(w['norm']), 'exact finite obligation')
        floors.append(f)
        differences.append(difference)
    need(any(differences), 'exact finite obligation')
    need(g > min(floors), 'exact finite obligation')
    return min(floors)


def exact_log_floor(v):
    need(v > 0, 'exact finite obligation')
    b = v.numerator.bit_length() - v.denominator.bit_length()
    if v < F(2) ** b:
        b -= 1
    need(F(2) ** b <= v < F(2) ** (b + 1), 'exact finite obligation')
    return b


def main():
    records = json.loads((BASE / 'bezout_cover.json').read_text())
    transition = json.loads((BASE / 'bezout_transition.json').read_text())
    successful = 0
    for row in records + transition:
        if row['pair_found']:
            bound = check_pair(row)
            need(bound == F(row['lower_bound']), 'exact finite obligation')
            row['floor_bits'] = exact_log_floor(bound)
            successful += 1
        else:
            w = list(map(int, row['word']))
            m = row['m']
            from sympy import Matrix

            Q = Matrix(
                [[w[i + j + 1] - w[i + j] for j in range(m + 2)] for i in range(m)]
            )
            null = Q.nullspace()
            common = None
            for v in null:
                f = Poly(sum((a * X**i for i, a in enumerate(v))), X)
                common = f if common is None else common.gcd(f)
            need(common.degree() > 0, 'exact finite obligation')
            row['common_degree'] = common.degree()
    longest = max(transition, key=lambda a: a['m'])
    transition_word = list(map(int, longest['word']))
    transition_g = source(transition_word)
    transition_states = path(transition_g, transition_word)
    transition_paid = []
    for row in transition:
        need(
            transition_word[: len(row['word'])] == list(map(int, row['word'])),
            'exact finite obligation',
        )
        if row['pair_found']:
            f = check_pair(row, transition_states, 0)
            transition_paid.append(dict(m=row['m'], price=str(f)))
    roots = json.loads((BASE / 'common_root_witness.json').read_text())
    g = roots['g']
    es = roots['word']
    gs = path(g, es)
    m = roots['m']
    cs = [r['c'] for r in roots['rows'][:2]]
    need(poly(cs[0]).gcd(poly(cs[1])).degree() == 0, 'exact finite obligation')
    for c, row in zip(cs, roots['rows']):
        values = [sum((a * gs[i + j] for j, a in enumerate(c))) for i in range(m + 2)]
        outputs = [sum((a * es[i + j] for j, a in enumerate(c))) for i in range(m + 1)]
        need(len(set(values)) == len(set(outputs)) == 1, 'exact finite obligation')
        need(outputs[0] == -values[0], 'exact finite obligation')
        bound, norm = filter_price(c, m)
        need(bound > 5 * 10**20 > g and norm < 6, 'exact finite obligation')
    need(gs[-1] % 8 not in (0, 7), 'exact finite obligation')
    h = next((a for a in records if a['label'] == 'UV' and a['m'] == 24))
    need(h['pair_found'], 'exact finite obligation')
    U = [0, 0, 1, 1] * 3
    V = [0, 0, 1, 0, 1, 1] * 2
    code = [0, 1, 1, 0, 1]
    five = sum(([U, V][b] for b in code), [])
    whole = five + U * 49 + five
    original = source(whole)
    all_states = path(original, whole)
    paid = []
    for u in [0, 648]:
        need(whole[u : u + 50] == list(map(int, h['word'])), 'exact finite obligation')
        local = check_pair(h, all_states, u)
        correction = F(all_states[u], 1) / R**u - original
        need(0 <= correction < 1, 'exact finite obligation')
        bill = local / R**u - correction
        need(original > bill, 'exact finite obligation')
        paid.append(
            dict(
                start=u,
                local=str(local),
                source_correction=str(correction),
                original_bill=str(bill),
                positive=bill > 0,
            )
        )
    need(
        paid[0]['positive'] and F(paid[1]['original_bill']) < 0,
        'exact finite obligation',
    )
    from .core import uv_lattice, large_binary_hankel

    lattice = uv_lattice()
    determinant = large_binary_hankel()
    need(lattice['rM'] == 175040, 'exact finite obligation')
    need(determinant['determinant_bits'] == 799, 'exact finite obligation')
    L = F(18, 145)
    f = lambda y, s: (9 * y - s - L / 2) / 8
    need(
        [f(L, 1), f(F(1, 145), 0), f(F(0), -1), f(F(17, 145), 0)]
        == [F(1, 145), 0, F(17, 145), L],
        'exact finite obligation',
    )
    controls = []
    for a, c, start in [(3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17)]:
        orbit = [start]
        v = start
        for _ in range(100):
            v = v // 2 if v % 2 == 0 else (a * v + c) // 2
            if v == start:
                break
            need(v not in orbit, 'exact finite obligation')
            orbit.append(v)
        else:
            raise AssertionError('control failed to close')
        controls.append(dict(a=a, c=c, cycle=orbit))
    need(successful == 20, 'complete pair fixture set')
    print(
        'PASS:',
        successful,
        'paid coprime certificates, simultaneous roots, U/V lattice,',
    )
    print(
        'one fixed source at two paid placements, binary Hankel determinant, boundary and controls.'
    )
    print(
        'UV transition',
        [
            (a['m'], a['pair_found'], a.get('floor_bits'), a.get('common_degree'))
            for a in transition
        ],
    )
