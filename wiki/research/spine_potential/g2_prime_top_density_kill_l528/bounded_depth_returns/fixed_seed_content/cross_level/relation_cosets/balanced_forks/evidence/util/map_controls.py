"""Signed/quinary same-source algebra and identification of mixed controls."""

import itertools
import json
import sys
from math import gcd
from pathlib import Path

sys.path.insert(0, sys.argv[1])
from util.checks import require
from util.relations import history, v2
from util.cosets import image


def control(p, sigma):
    for z0 in range(4, 1001):
        if p == 5 and z0 % 3 != 1:
            continue
        hist = history(z0, p=p, sigma=sigma, steps=500)
        end = len(hist[1]) - 2
        for d in range(4):
            starts = [
                t
                for t in range(max(0, end - d - 6))
                if hist[0][t] and v2(hist[0][t]) == d + 1
            ]
            for a, b, c in itertools.islice(itertools.combinations(starts, 3), 5000):
                ea, eb, ec = [hist[0][t + d] for t in (a, b, c)]
                if len({ea, eb, ec}) < 3:
                    continue
                r, s = v2(ea - eb), v2(eb - ec)
                N, M = c + 1, c + 1 + d
                if s < r + 2 or N + d + r + 1 >= len(hist[0]):
                    continue
                de, do = ea - eb, p * (eb - ec) // 2
                g = gcd(de, do)
                alpha, beta = do // g, de // g
                cc = [alpha, -alpha, -beta, beta]
                ts = [a, b, b + 1, c + 1]
                require(beta % 2, 'map_controls: beta % 2')
                initial = image(hist, ts, cc, 0)
                require(
                    initial[0] % 2 and initial[0] * z0 + initial[1] == 0,
                    'map_controls: initial[0] % 2 and initial[0] * z0 + initial[1] == 0',
                )
                f0, f1, f2 = [image(hist, ts, cc, d + j) for j in (0, 1, r + 1)]
                value = lambda F: F[0] * z0 + F[1]
                require(
                    v2(value(f1)) == M + s + v2(p - 1) - 1,
                    'map_controls: v2(value(f1)) == M + s + v2(p - 1) - 1',
                )
                require(
                    v2(value(f2)) == M + s - 1,
                    'map_controls: v2(value(f2)) == M + s - 1',
                )
                t = a + d + r
                eps = hist[1][a + d + r] - hist[1][b + d + r]
                q = hist[1][b + d + r + 1]
                o = sum(hist[1][b + d : b + d + r + 1])
                base = (
                    [p ** (o - 1) * x for x in f1] if not q else [p**o * x for x in f0]
                )
                W = [
                    2 ** (N - a) * (p - 1) * hist[2][t],
                    2 ** (N - a) * ((p - 1) * hist[3][t] - sigma * 2**t),
                ]
                require(
                    f2 == [x + eps * alpha * y for x, y in zip(base, W)],
                    'map_controls: f2 == [x + eps * alpha * y for x, y in zip(base, W)]',
                )
                require(
                    all((gcd(*F) % 2 for F in (f1, f2))),
                    'map_controls: all((gcd(*F) % 2 for F in (f1, f2)))',
                )
                if p == 5:
                    require(
                        all((z % 3 == 1 for z in hist[0])),
                        'map_controls: all((z % 3 == 1 for z in hist[0]))',
                    )
                return dict(
                    p=p,
                    sigma=sigma,
                    seed=z0,
                    d=d,
                    starts=[a, b, c],
                    contacts=[r, s],
                    coefficients=cc,
                    first=f1,
                    second=f2,
                    precisions=[v2(value(f1)), v2(value(f2))],
                    scope='finite source algebra; no global pd assertion',
                )
    raise AssertionError('no finite algebraic control located')


rows = json.loads(Path(sys.argv[2]).read_text())
identifications = []
for row in rows:
    z0 = row['seed']
    A, B = row['best']['form']['primitive']
    hist = history(z0)
    best = None
    for t in range(len(hist[0])):
        u, v = 2**t * A, hist[2][t] * B - A * hist[3][t]
        g = gcd(u, v)
        u, v = u // g, v // g
        if best is None or abs(u) + abs(v) < best['height']:
            best = dict(t=t, local=[u, v], height=abs(u) + abs(v))
    identifications.append(dict(seed=z0, cuts=row['cuts'], smallest_local=best))
    print('mixed local', z0, row['cuts'], best)

signed_cycle = history(4, p=3, sigma=-1)[0]
require(signed_cycle == [4, 6, 9, 4], 'map_controls: signed_cycle == [4, 6, 9, 4]')
require(1 * 4 - 4 == 0, 'map_controls: 1 * 4 - 4 == 0')
controls = [control(3, -1), control(5, 1)]
for row in controls:
    print(
        'control',
        {
            k: row[k]
            for k in ('p', 'sigma', 'seed', 'd', 'starts', 'contacts', 'precisions')
        },
    )
Path(sys.argv[3]).write_text(
    json.dumps(
        dict(
            signed_cycle=signed_cycle,
            controls=controls,
            mixed_local_identifications=identifications,
        ),
        indent=2,
    )
)
