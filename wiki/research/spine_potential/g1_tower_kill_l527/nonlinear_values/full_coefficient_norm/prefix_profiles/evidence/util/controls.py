"""Exact first tests of the graded bound, root-cover lemma and counting repair."""

from __future__ import annotations

import itertools
import json
from fractions import Fraction as Q
from pathlib import Path

from . import renewal as r

HERE = Path(__file__).resolve().parents[1] / 'output'
HERE.mkdir(exist_ok=True)


def finite_field():
    # Work in evaluation coordinates, so this tests all 3-row configurations,
    # including all possible degree-two polynomial evaluation vectors over F3.
    vectors = list(itertools.product(range(3), repeat=3))
    coefficients = list(itertools.product([-1, 0, 1], repeat=3))
    admissible = 0
    for rows in itertools.product(vectors, repeat=3):
        covers = all(any(row[j] for row in rows) for j in range(3))
        if not covers:
            continue
        admissible += 1
        found = any(
            all(sum(cc[i] * rows[i][j] for i in range(3)) % 3 for j in range(3))
            for cc in coefficients
        )
        r.check(found, 'finite-field root removal')
    # Delta(s)=9(s-7)/4096 has primitive numerator s-7. Its root is retained.
    for H in [[-7, 1], [-14, 9, -1], [-21, 17, -9, 1]]:
        if sum(H[i] * 7**i for i in range(len(H))) != 0:
            continue
        r.check(
            sum(H[i] for i in range(len(H))) % 3 == 0,
            'actual root 7 leaves residue root 1',
        )
    return {'admissible_triples': admissible, 'all_triples': 27**3}


def norms():
    rows = []
    for p, e, x0 in [
        (3, 1, 1),
        (3, 1, 6),
        (3, 1, 27),
        (3, -1, 5),
        (3, -1, 17),
        (5, 1, 7),
        (5, -1, 1),
    ]:
        f = r.n.orbit_f(x0, p, e, 4096)
        data = r.a.setup(f, 6, 15, 3, p, e)
        F = r.n.finite_sum(f, 6, p)
        bank = (p - 2) * x0 + e
        for s in data['certificates']:
            weights = r.graded_weights(s, 6, 3, p)
            for N in [0, Q(1, 2), 1, 2, bank, 100]:
                U = r.bound(weights, N)
                V = sum(weights[k] * (N + F) ** k for k in range(1, 4))
                middle = sum(weights[k] * (N**k + F**k) for k in range(1, 4))
                R = sum(v * N**k for k, v in enumerate(s['polynomial']))
                r.check(abs(R) <= U <= middle <= V, 'both-sign full graded bound')
                if N >= 1:
                    r.check(
                        U <= N**3 * Q(s['W']), 'graded bound strengthens crude ceiling'
                    )
        rows.append(
            {
                'p': p,
                'e': e,
                'x0': x0,
                'bank': bank,
                'certificates': len(data['certificates']),
            }
        )
    return rows


def critical():
    rows = []
    for shift in range(-3, 5):
        S = E = 0
        F = Q(0)
        p3 = 1
        anchors = []
        prevE = 0
        for j in range(512):
            floor = p3.bit_length() - 1 - S
            E = floor - ((floor - j) % 2)
            d = max(4, shift + (j + 1).bit_length() - 1)
            A = Q(2 ** (S + E), p3)
            if j:
                F += Q((2**E - 2**prevE) * 2**S, p3)
            r.check(Q(1, 4) < A <= 1 and 0 <= F <= j, 'critical balance and deposit')
            # Exact heights at ANY proposed fixed bank: these are formal real
            # values, never asserted to be integers or realizers.
            for N in [1, 7, 16, 28, 101]:
                y = (N + F) / A
                r.check(y < 4 * (N + j), 'common-bank linear anchor envelope')
            anchors.append((A, F, d))
            prevE = E
            S += d
            p3 *= 3**d
        J = len(anchors)
        # If a fixed bank realized the infinite H1 word, these J values would
        # be DISTINCT positive multiples of 16. The exact slot count is less
        # than J at every N<=3J+1; no actual integer orbit is asserted here.
        for N in [1, 7, 16, 28, 101, 3 * J + 1]:
            top = max((Q(N) + F) / A for A, F, d in anchors)
            slots = int(top // 16)
            r.check(slots < J, 'distinct-anchor contradiction at bounded bank')
        rows.append({'shift': shift, 'anchors': J, 'excludes_banks_through': 3 * J + 1})
    return rows


def harmonic_countermodel():
    out = []
    # In block k use y=2^k(2j+1), 2^(2^k)<=j<2^(2^(k+1)).
    # Every block has 2^k dyadic j intervals. Each contributes >2^(-k-2).
    for k in range(1, 8):
        intervals = 2**k
        lower = Q(intervals, 2 ** (k + 2))
        r.check(lower == Q(1, 4), 'uniform harmonic block lower bound')
        for ell in [2**k, 2 ** (k + 1) - 1]:
            a, b = 2**ell, 2 ** (ell + 1)
            # Termwise estimate, requiring no enormous harmonic computation.
            r.check(
                Q(b - a, 2**k * (2 * b - 1)) > Q(1, 2 ** (k + 2)),
                'dyadic reciprocal bound',
            )
        out.append({'k': k, 'harmonic_lower': str(lower)})
    # Independent literal check of the first two whole blocks.
    seen = set()
    for k in [1, 2]:
        ys = [2**k * (2 * j + 1) for j in range(2 ** (2**k), 2 ** (2 ** (k + 1)))]
        r.check(
            not seen.intersection(ys) and len(set(ys)) == len(ys), 'distinct integers'
        )
        r.check(all(r.c.v2(y) == k for y in ys), 'depth k exactly')
        r.check(
            sum((Q(1, y) for y in ys), Q(0)) > Q(1, 4),
            'literal harmonic divergence block',
        )
        seen.update(ys)
    return out


def main():
    results = {
        'finite_field': finite_field(),
        'norms': norms(),
        'critical': critical(),
        'harmonic_countermodel': harmonic_countermodel(),
    }
    results['checks'] = r.COUNT
    (HERE / 'checks.json').write_text(json.dumps(results, indent=1) + '\n')
    print('PASS', r.COUNT, results['finite_field'], flush=True)


if __name__ == '__main__':
    main()
