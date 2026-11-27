# evidence: full
"""Check exact finite-tail identities, complete Gauss images and paid lifts."""

import importlib.util
import json
import math
from fractions import Fraction as F
from pathlib import Path

from tools import Checker, evidence_parser

AREA = Path(__file__).resolve().parents[2]
_spec = importlib.util.spec_from_file_location(
    'contact_exact', AREA / 'L3453_contact_defect_image_update/evidence/util/exact.py'
)
ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(ex)


def replay(path):
    r = json.loads(path.read_text())
    D, L, N = r['D'], r['L'], r['N']
    kind = r['kind']
    b = 27 if kind == 'burst' else 243
    c = ex.source(kind, N)
    ex.check(c == r['finite_source'], 'retained source regenerated from its definition')
    K = r.get('basis') or ex.kernel(c, D, L)
    ex.full_check(K, c, D, L)
    im = ex.image(K, D)
    e = ex.precision(c, im)
    ex.check(e == r['precision'], 'common precision from full source image')
    f, U, sigma = ex.finite_strip(c, D, L, N)
    ex.check(
        f == F(*r['source_value']) and U == F(*r['tail_bound']),
        'exact finite real source and tail',
    )
    ex.check(0 < f <= b and U > 0, 'source-aligned cone hypothesis')
    kappa = (1 + b) * sigma / U

    def metric(v, w):
        return (
            v[0] * w[0]
            + b * b * v[1] * w[1]
            + kappa * kappa * (v[0] - f * v[1]) * (w[0] - f * w[1])
        )

    new = r['new_images']
    ex.check(
        ex.index(new) == ex.index(im), 'source-aligned rows form the full image basis'
    )
    ex.check(
        metric(new[0], new[0]) <= metric(new[1], new[1])
        and 2 * abs(metric(*new)) <= metric(new[0], new[0]),
        'exact Gauss reduction in the source metric',
    )
    for row, imrow in zip(r['new_lifts'], new):
        ex.pair_check(row, c, D, L)
        ex.check(
            ex.evaluate(row, D) == imrow, 'actual integral lift of the selected image'
        )
        A, B = imrow
        cp = ex.conv(row[D + 1 :], c)
        tail = sum(F(cp[j]) * F(2, 3) ** j for j in range(L, len(cp)))
        ex.check(A - f * B == -(3**D) * tail, 'finite exact real-tail identity')
        H = max(map(abs, row))
        CH = 3**D * (1 + b) * sigma * H
        ex.check(
            abs(A - f * B) <= 3**D * H * U and metric(imrow, imrow) <= 2 * CH * CH,
            'real-tail and necessary metric bounds',
        )
    branch = int(ex.bad(new[0], d=3 if b == 27 else 5))
    ex.check(
        branch == r['chosen'] and not ex.bad(new[branch], d=3 if b == 27 else 5),
        'exact positive-integer-root guard branch',
    )
    if kind == 'binary':
        old = [ex.evaluate(row, D) for row in r['old_lifts']]
        ex.check(
            ex.index(old) == ex.index(im),
            'ordinary Gauss rows form the full image basis',
        )
        norm = lambda v, w: v[0] * w[0] + b * b * v[1] * w[1]
        ex.check(
            norm(old[0], old[0]) <= norm(old[1], old[1])
            and 2 * abs(norm(*old)) <= norm(old[0], old[0]),
            'ordinary paid Gauss reduction',
        )
        for row, (A, B) in zip(r['old_lifts'], old):
            ex.pair_check(row, c, D, L)
            odd = ex.oddpart(math.gcd(A, b * B))
            lowercost = (1 + b) * sigma * abs(A - f * B) / U
            ex.check(
                lowercost > 2**e * odd,
                'every lift of this ordinary image fails the uniform height certificate',
            )
            if D == 37:
                ex.check(
                    len(K) == 2
                    and ex.dot(ex.weights(D, 1, b), list(map(abs, row))) > 2**e * odd,
                    'unique ordinary lift also fails weighted cost',
                )
        row = r['new_lifts'][branch]
        A, B = new[branch]
        odd = ex.oddpart(math.gcd(A, b * B))
        ex.check(
            max(map(abs, row)).bit_length() == {37: 6, 80: 16, 160: 49}[D],
            'declared binary lift height',
        )
        uniform_bits = {37: 4, 80: 11, 160: 16}[D]
        weighted_bits = {37: 10, 80: 18, 160: 25}[D]
        ex.check(A * B > 0, 'binary selected lift has same-sign evaluations')
        ex.check(
            3**D * (1 + b) * sigma * max(map(abs, row)) * 2**uniform_bits < 2**e * odd,
            'declared uniform gain lower bound',
        )
        ex.check(
            ex.dot(ex.weights(D, 1, b), list(map(abs, row))) * 2**weighted_bits
            < 2**e * odd,
            'declared weighted gain lower bound',
        )
    if kind == 'burst' and L == 145:
        row = r['new_lifts'][branch]
        A, B = new[branch]
        odd = ex.oddpart(math.gcd(A, b * B))
        ex.check(
            max(map(abs, row)).bit_length() == 50 and e == 164,
            'released contact height and precision',
        )
        ex.check(
            ex.dot(ex.weights(D, 1, b), list(map(abs, row))) < 2**e * odd,
            'released contact gives a paid guarded row',
        )
    if kind == 'B':
        ex.check(
            branch == 1 and new[0] in ([243, -1], [-243, 1]),
            'rational bank control rejects the first minimum',
        )
        A, B = new[branch]
        ex.check(
            abs(A) + b * abs(B) == 2**e, 'usable rational control has zero output gain'
        )
        ex.check(
            ex.dot(ex.weights(D, 1, b), list(map(abs, r['new_lifts'][branch]))) > 2**e,
            'rational control coefficient cost remains too large',
        )


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker(quiet=True)
    ex.CHECKER = checker
    for path in sorted((Path(__file__).parent / 'assets').glob('*.json')):
        replay(path)
    # Infinite real convergence is not needed, including on a rational cycle.
    for N in (20, 40):
        f, U, _ = ex.finite_strip([2**j for j in range(N + 1)], 1, 10, N)
        ex.check(
            abs(3 + f) <= 6 * U and 3 + 3 * (-1) == 0,
            'finite strip remains valid on the actual 3x+1 cycle',
        )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
