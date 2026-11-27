"""Replay the overlap-family fixtures directly, without repeating the searches.

This is author evidence, not an independent review or a universal supplier.
"""

from .core import need
from fractions import Fraction as F
from pathlib import Path
import json
from flint import fmpz_mat, fmpz_poly, nmod_mat
from .core import R, path, source, filter_price
from .pairs import exact_log_floor

BASE = Path(__file__).resolve().parents[1] / 'assets'


def check_family(row):
    m, n = (row['m'], row['n'])
    es = list(map(int, row['word']))
    k = row.get('digit_max', 1)
    need(len(es) == m + n and all((0 <= e <= k for e in es)), 'exact finite obligation')
    gs = path(row['original'], es)
    values = []
    differences = []
    for w in row['witnesses']:
        c = w['c'][:]
        need(len(c) == n, 'exact finite obligation')
        while c and c[-1] == 0:
            c.pop()
        outputs = [sum((a * es[i + j] for j, a in enumerate(c))) for i in range(m + 1)]
        need(
            len(set(outputs)) == 1 and outputs[0] == w['output'],
            'exact finite obligation',
        )
        ev = sum((a * R**j for j, a in enumerate(c)), F(0))
        _, norm = filter_price(c, m)
        bound = (8**m - 2 * k * norm) / abs(ev / 8) - k
        need(
            norm == F(w['norm'])
            and ev == F(w['evaluation'])
            and (bound == F(w['price'])),
            'exact finite obligation',
        )
        delta = sum((a * (gs[j + 1] - gs[j]) for j, a in enumerate(c)))
        need(
            delta == w['entrance_difference'] and delta % 8**m == 0,
            'exact finite obligation',
        )
        values.append(bound)
        differences.append(delta)
    need(min(values) == F(row['price']), 'exact finite obligation')
    cert = row['rank_certificate']
    if cert['full_rank']:
        p = cert['prime']
        need(all((p % d for d in range(2, int(p**0.5) + 1))), 'exact finite obligation')
        need(len(cert['minor_rows']) == m + n, 'exact finite obligation')
        square = []
        for index, shift in cert['minor_rows']:
            need(0 <= shift <= m, 'exact finite obligation')
            c = row['witnesses'][index]['c']
            square.append([0] * shift + c + [0] * (m - shift))
        det = int(nmod_mat(square, p).det())
        need(det and det == cert['determinant_mod_prime'], 'exact finite obligation')
        need(
            any(differences) and row['original'] > min(values),
            'exact finite obligation',
        )
    if min(values) > 0:
        need(
            exact_log_floor(min(values)) == row['floor_bits'], 'exact finite obligation'
        )
    return gs


def main():
    count = 0
    for name in (
        'filter_family.json',
        'family_more.json',
        'selected_family.json',
        'three_filters.json',
    ):
        for row in json.loads((BASE / name).read_text()):
            gs = check_family(row)
            count += 1
            if name == 'three_filters.json':
                need(
                    len(row['witnesses']) == 3 and row['n'] == 2 * row['m'] + 2,
                    'exact finite obligation',
                )
                need(
                    max((abs(x) for w in row['witnesses'] for x in w['c']))
                    <= 4 * row['m'] + 3,
                    'exact finite obligation',
                )
            if not row['rank_certificate']['full_rank']:
                need(
                    row['label'] == 'UV_two' and row['m'] == 90,
                    'exact finite obligation',
                )
                h = None
                for w in row['witnesses']:
                    f = fmpz_poly(w['c'])
                    h = f if h is None else h.gcd(f)
                need(
                    h.degree() == 79 and row['rank_certificate']['rank'] == 103,
                    'exact finite obligation',
                )
                need(all((c >= 0 for c in h.coeffs())), 'exact finite obligation')
    for row in json.loads((BASE / 'common_filter.json').read_text()):
        es = list(map(int, row['word']))
        m = row['m']
        c = row['c']
        outputs = [sum((a * es[i + j] for j, a in enumerate(c))) for i in range(m + 1)]
        need(len(set(outputs)) == 1, 'exact finite obligation')
        gs = path(row['original'], es)
        lam = sum((a * R**j for j, a in enumerate(c)), F(0)) / 8
        delta = sum((a * (gs[j + 1] - gs[j]) for j, a in enumerate(c)))
        eta = F(delta) - lam * row['original']
        root = -eta / lam
        need(root == F(row['root']) < 0, 'exact finite obligation')
        bound, norm = filter_price(c, m)
        need(
            bound == F(row['price']) and norm == F(row['norm']),
            'exact finite obligation',
        )
        need(
            delta and delta % 8**m == 0 and (row['original'] > bound),
            'exact finite obligation',
        )
    counter = json.loads((BASE / 'root_countertests.json').read_text())
    for row in counter['common_sign']['cases']:
        es = list(map(int, row['word']))
        c = row['c']
        m = row['m']
        n = m + 2
        q = fmpz_mat([[es[i + j + 1] - es[i + j] for j in range(n)] for i in range(m)])
        ker, dim = q.nullspace()
        common = None
        for j in range(dim):
            pol = fmpz_poly([int(ker[i, j]) for i in range(n)])
            common = pol if common is None else common.gcd(pol)
        need(common.degree() == len(c) - 1, 'exact finite obligation')
        need(
            common == fmpz_poly(c) * common.leading_coefficient(),
            'exact finite obligation',
        )
        outs = [sum((a * es[i + j] for j, a in enumerate(c))) for i in range(m + 1)]
        need(len(set(outs)) == 1, 'exact finite obligation')
        g = F(row['root'])
        gs = [g]
        for e in es:
            gs.append((9 * gs[-1] + e) / 8)
        delta = sum((a * (gs[j + 1] - gs[j]) for j, a in enumerate(c)))
        need(delta == 0 and g > 0 and (g.denominator > 1), 'exact finite obligation')
    full = [
        a
        for a in json.loads((BASE / 'family_more.json').read_text())
        if a['label'] == 'eight_digit'
    ]
    for saved in counter['cheap_control']:
        a = next(
            (a for a in full if a['original'] == saved['g'] and a['m'] == saved['m'])
        )
        gs = path(a['original'], list(map(int, a['word'])))
        f = [b - a for a, b in zip(gs, gs[1:])]
        need(all((x > 0 for x in f)), 'exact finite obligation')
        cheap = [w for w in a['witnesses'] if F(w['price']) > a['original']]
        matrix = []
        for w in cheap:
            for shift in range(a['m'] + 1):
                row = [0] * shift + w['c'] + [0] * (a['m'] - shift)
                need(
                    sum((x * y for x, y in zip(row, f))) == 0, 'exact finite obligation'
                )
                matrix.append(row)
        rank = nmod_mat(matrix, 1000003).rank()
        need(rank == len(f) - 1 == saved['cheap_rank'], 'exact finite obligation')
    positive = json.loads((BASE / 'uv_long_positive.json').read_text())
    es = list(map(int, positive['word']))
    c = positive['c']
    m = positive['m']
    need(any(c) and all((a >= 0 for a in c)), 'exact finite obligation')
    gs = path(positive['original'], es)
    need(
        len({sum((a * es[i + j] for j, a in enumerate(c))) for i in range(m + 1)}) == 1,
        'exact finite obligation',
    )
    delta = sum((a * (gs[j + 1] - gs[j]) for j, a in enumerate(c)))
    need(delta > 0 and delta % 8**m == 0, 'exact finite obligation')
    bound, norm = filter_price(c, m)
    need(
        bound == F(positive['price']) and norm == F(positive['norm']),
        'exact finite obligation',
    )
    need(
        positive['original'] > bound and exact_log_floor(bound) == 256,
        'exact finite obligation',
    )
    need(count == 40, 'complete family fixture set')
    print('PASS', count, 'family certificates; 20 common-filter cases;')
    print(
        '9 height-bounded triples; positive nonintegral roots; 4 exact rank-one control obstructions.'
    )
