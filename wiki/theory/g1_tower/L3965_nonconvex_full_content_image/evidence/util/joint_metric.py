"""Exact full-image norms for interval and rectangular non-affine contacts.

All source coordinates are original. No sampled family is called exhaustive;
within each chosen two-dimensional metric the minima are certified exactly.
"""

import argparse
import importlib.util
import json
import math
from pathlib import Path
from time import monotonic

from flint import fmpq as Q, fmpq_mat, fmpz_mat, ctx

ctx.threads = 1
HERE = Path(__file__).resolve().parents[1] / 'output'
ROOT = Path(__file__).resolve().parents[6]
path = (
    ROOT
    / 'wiki/research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/evidence/main.py'
)
spec = importlib.util.spec_from_file_location('primitive_evidence', path)
lib = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lib)
require = lib.two_free.require


def v2q(x):
    x = Q(x)
    require(x, 'nonzero valuation argument')
    return lib.candidates.v2(int(x.p)) - lib.candidates.v2(int(x.q))


def local_kernel(C):
    """Column elimination over Z_(2); free columns are a saturated local basis."""
    C = [list(row) for row in C]
    rank = len(C)
    width = len(C[0])
    T = [[Q(int(i == j)) for j in range(width)] for i in range(width)]
    for k in range(rank):
        candidates = [
            (v2q(C[i][j]), i, j)
            for i in range(k, rank)
            for j in range(k, width)
            if C[i][j]
        ]
        require(candidates, 'full contact row rank')
        _, i, j = min(candidates)
        C[k], C[i] = C[i], C[k]
        if j != k:
            for mat in (C, T):
                for row in mat:
                    row[k], row[j] = row[j], row[k]
        pivot = C[k][k]
        for j in range(k + 1, width):
            ratio = C[k][j] / pivot
            require(not ratio or v2q(ratio) >= 0, 'integral local column operation')
            for mat in (C, T):
                for row in mat:
                    row[j] -= ratio * row[k]
        for i in range(k + 1, rank):
            ratio = C[i][k] / pivot
            require(not ratio or v2q(ratio) >= 0, 'integral local row operation')
            C[i] = [a - ratio * b for a, b in zip(C[i], C[k])]
    K = [row[rank:] for row in T]
    return K


def depths(family, length):
    if family == 'tm':
        ds = [4]
        for i in range(length):
            ds.append(ds[-1] + 1 + i.bit_count() % 2)
        return ds
    if family == 'p2':
        return [4 + i + i // 2 for i in range(length + 1)]
    if family == 'defect':
        return [4 + i + i.bit_count() % 2 for i in range(length + 1)]
    if family == 'quadratic':
        return [4 + i * (i + 1) // 2 for i in range(length + 1)]
    if family == 'affine':
        return [4 + i for i in range(length + 1)]
    raise ValueError(family)


def normalized_chart(rows, rho, H):
    scale = 1 << H
    chart = [[Q(1), Q(0)], [Q(-rho), Q(scale)]]
    source_rows = lib.two_free.matmul(rows, chart)
    den = math.lcm(*(int(x.q) for row in source_rows for x in row))
    embed = fmpz_mat([[int(row[j] * den) for row in source_rows] for j in range(2)])
    reduced, transform = embed.lll(transform=True)
    require(transform * embed == reduced, 'LLL transform')
    require(abs(int(transform.det())) == 1, 'unimodular transform')
    change = [[int(transform[j, i]) for j in range(2)] for i in range(2)]
    Z = lib.two_free.matmul(chart, change)
    reduced_rows = lib.two_free.matmul(rows, Z)
    return [[x / scale for x in row] for row in reduced_rows], Z


def build(family, m, starts):
    began = monotonic()
    p = starts[0] - 1
    ds = depths(family, max(180, starts[-1] + m + 30))
    a, S = lib.candidates.series(ds, 0, len(ds) - 1)
    w = [s + k for k, s in enumerate(S)]
    C = [
        [sum(a[k - i] for k in range(s, t)) for i in range(m + 1)]
        for s, t in zip(starts, starts[1:])
    ]
    head = [sum(a[: p - i + 1]) for i in range(m + 1)]
    E = [[Q(1)] * (m + 1), [-x for x in head]]
    full = fmpq_mat(C + E)
    if not full.det():
        answer = dict(family=family, m=m, p=p, starts=starts, singular=True)
        print(family, m, starts, 'SINGULAR', flush=True)
        return answer
    # Map original (A,B) to U=-A/81, V=(B-A)/16 and solve all contacts.
    rhs = fmpq_mat(
        [[Q(0), Q(0)]] * (m - 1) + [[Q(-1, 81), Q(0)], [Q(-1, 16), Q(1, 16)]]
    )
    sol = full.solve(rhs)
    require(full * sol == rhs, 'exact complete original lift')
    lift = [[sol[i, j] for j in range(2)] for i in range(m + 1)]
    weights = [Q(162) + 16 * x for x in head]
    norm = [[weight * x for x in row] for weight, row in zip(weights, lift)]
    predicted_H = 4 + sum(w[s - j - 1] for j, s in enumerate(starts))
    predicted_H -= sum(w[s - j - 2] for j, s in enumerate(starts[:-1]))
    local_K = local_kernel(C)
    require(
        all(not x for row in lib.two_free.matmul(C, local_K) for x in row),
        'complete local kernel',
    )
    local_image = lib.two_free.matmul(E, local_K)
    image = [
        [-81 * x for x in local_image[0]],
        [-81 * x + 16 * y for x, y in zip(*local_image)],
    ]
    det_H = v2q(fmpq_mat(image).det())
    require(min(v2q(x) for x in image[0] if x) == 0, 'odd first-coordinate local image')
    guard = max(predicted_H, det_H) + 200
    source = lib.candidates.fast_source(ds, guard)
    value_H = min(v2q(image[0][j] * source + image[1][j]) for j in range(2))
    require(value_H <= det_H, 'value ideal bounded by image index')
    H = value_H
    Qcut = 1 << H
    rho = source % Qcut
    rows, Z = normalized_chart(norm, rho, H)
    minima = lib.minima.certified_minima(rows)
    require(H < S[-1] + len(S) - 1, 'actual source cut')
    forms = []
    for v in minima['vectors']:
        pair = [int(x) for row in Z for x in [sum(c * t for c, t in zip(row, v))]]
        full_image_gcd = math.gcd(*pair)
        pair = [x // full_image_gcd for x in pair]
        b = [sum(x * t for x, t in zip(row, pair)) for row in lift]
        bint, clear, bgcd = lib.candidates.primitive(b)
        U = sum(bint)
        V = -sum(x * y for x, y in zip(bint, head))
        recovered, image_clear, content = lib.candidates.primitive(
            [-81 * U, -81 * U + 16 * V]
        )
        require(
            recovered == pair or recovered == [-x for x in pair], 'full primitive image'
        )
        require(math.gcd(*bint) == 1, 'primitive coefficient direction')
        value = (pair[0] * source + pair[1]) % (1 << guard)
        require(value, 'source cutoff needs extending')
        actual = lib.candidates.v2(value)
        charge = sum(abs(x) * weight for x, weight in zip(b, weights))
        paid_recovered = Q(image_clear, content) * sum(
            abs(x) * weight for x, weight in zip(bint, weights)
        )
        require(charge == paid_recovered, 'rational and full integral charge agree')
        require(charge >= sum(abs(x) for x in pair), 'charge dominates image height')
        root = Q(-pair[1], pair[0]) if pair[0] else None
        forms.append(
            dict(
                pair=list(map(str, pair)),
                lift=list(map(str, bint)),
                image_clear=str(image_clear),
                content=str(content),
                coefficient_clear=str(clear),
                coefficient_gcd=str(bgcd),
                charge=str(charge),
                actual=actual,
                actual_gain=actual - lib.two_free.logq(charge),
                root=str(root),
                odd_first=bool(pair[0] % 2),
            )
        )
    answer = dict(
        family=family,
        m=m,
        p=p,
        starts=starts,
        H=H,
        predicted_H=predicted_H,
        det_H=det_H,
        actual_source_image=value_H == det_H,
        minima=minima,
        forms=forms,
        seconds=monotonic() - began,
    )
    if m == 2:
        s, t = starts
        x, y = a[s - 1], a[s - 2]
        xt, yt = a[t - 1], a[t - 2]
        determinant = xt * y - yt * x
        require(determinant, 'separated endpoint slopes')
        # Endpoint formulas independent of inversion implementation.
        for pair in [(Q(1), Q(0)), (Q(0), Q(1))]:
            U = -pair[0] / 81
            V = (pair[1] - pair[0]) / 16
            W = -V - head[2] * U
            X = (-C[0][2] * U * y - (yt - y) * W) / determinant
            Y = ((xt - x) * W + C[0][2] * U * x) / determinant
            direct = [X, Y - X, U - Y]
            require(
                direct == [sum(q * r for q, r in zip(row, pair)) for row in lift],
                'endpoint inverse formula',
            )
        answer['endpoint'] = dict(
            det=str(determinant),
            real_tail_scale=str(1 / abs(determinant)),
            first_boundary_moment=str(y),
            last_boundary_moment=str(yt),
        )
    print(
        family,
        m,
        starts,
        'H',
        H,
        'gains',
        round(minima['gain1'], 4),
        round(minima['gain2'], 4),
        'actual',
        [round(f['actual_gain'], 4) for f in forms],
        'roots',
        [str(Q(f['root']) < 0) for f in forms],
        'seconds',
        round(answer['seconds'], 3),
        flush=True,
    )
    return answer


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('mode', choices=['interval', 'rectangle'])
    args = parser.parse_args()
    output = []
    if args.mode == 'interval':
        cases = [
            ('tm', 2, [s, t])
            for s, t in [
                (3, 14),
                (23, 26),
                (22, 27),
                (3, 26),
                (3, 40),
                (3, 80),
                (12, 26),
                (12, 40),
                (12, 80),
                (23, 40),
                (23, 80),
                (23, 120),
            ]
        ]
        cases += [('quadratic', 2, [3, t]) for t in (12, 24, 39, 60)]
    else:
        cases = [
            (family, n, list(range(p + 1, p + n + 1)))
            for family in ('affine', 'p2', 'tm', 'defect')
            for n in (2, 4, 8, 12, 16)
            for p in (n, 2 * n, 3 * n)
        ]
    for family, m, starts in cases:
        output.append(build(family, m, starts))
        (HERE / (args.mode + '.json')).write_text(json.dumps(output))


if __name__ == '__main__':
    main()
