"""Source-conditioned integer carries, followed by exact literal edge checks."""

import json
from fractions import Fraction as F
from pathlib import Path

from . import literal as C
from . import potentials as P

ASSETS = Path(__file__).resolve().parents[1] / 'assets'


def floor(x):
    return x.numerator // x.denominator


def candidate(w, states, m=3, offset=1, strict=True):
    n = len(w)
    xs = C.cycle(w, m, offset)
    M = max(xs)
    edges = []
    for i in range(n):
        ee = []
        for d in states[i]:
            for nxt in states[(i + 1) % n]:
                numer = (1 << w[i]) * nxt - m * d
                if numer % offset:
                    continue
                v = 1 + numer // offset
                if v <= 0 or v & (v - 1):
                    continue
                r = v.bit_length() - 1
                y = (xs[i] + d) / v
                if not (0 < y and (y < M if strict else y <= M)):
                    continue
                ee.append((d, nxt, r))
        if not ee:
            return None, dict(empty_phase=i, edges=sum(map(len, edges)))
        edges.append(ee)
    for first in edges[0]:
        paths = {first: [first]}
        for i in range(1, n):
            new = {}
            for edge in edges[i]:
                for previous, path in paths.items():
                    if previous[1] == edge[0] and w[i - 1] + edge[2] - previous[2] >= 1:
                        new[edge] = path + [edge]
                        break
            paths = new
            if not paths:
                break
        for last, path in paths.items():
            if last[1] != first[0] or w[-1] + first[2] - last[2] < 1:
                continue
            r = tuple(e[2] for e in path)
            ds = tuple(e[0] for e in path)
            ys = C.cycle(P.word(w, r), m, offset)
            C.need(
                all((1 << s) * y - x == d for s, y, x, d in zip(r, ys, xs, ds)),
                'integer carries and full literal closure',
            )
            rec = P.record(w, r, m, offset)
            C.need(rec['full_G'], 'whole determinant inheritance from integer carries')
            return rec, dict(edges=sum(map(len, edges)))
    return None, dict(edges=sum(map(len, edges)))


def rounded(w, lam, width, m=3, offset=1, strict=True):
    xs = C.cycle(w, m, offset)
    states = []
    for x in xs:
        z = floor(lam * x)
        states.append(tuple(range(max(0, z - width + 1), z + width + 1)))
    return candidate(w, states, m, offset, strict)


def search(w, m=3, offset=1):
    lams = sorted({F(j, 12) for j in range(1, 49)} | {F(1, 2), F(5, 4), F(19, 8)})
    counts = {}
    witnesses = []
    for width in (1, 2, 4):
        success = 0
        for lam in lams:
            rec, _ = rounded(w, lam, width, m, offset)
            if rec:
                success += 1
                if not witnesses or width != witnesses[-1]['width']:
                    witnesses.append(
                        dict(width=width, lambda_value=str(lam), record=rec)
                    )
        counts[width] = success
    result = dict(
        source=w,
        m=m,
        offset=offset,
        lambdas=[str(v) for v in lams],
        successful_parameters=counts,
        witnesses=witnesses,
    )
    print('rounded', len(w), m, offset, 'counts', counts, flush=True)
    return result


def affine_search(w, m=3, offset=1):
    xs = C.cycle(w, m, offset)
    counts = {}
    witnesses = []
    for E in (1, 3, 7, 15, 31):
        states = [
            tuple((x + e) / 2 for e in range(-E, E + 1, 2) if x + e >= 0) for x in xs
        ]
        rec, diag = candidate(w, states, m, offset)
        counts[E] = bool(rec)
        if rec:
            witnesses.append(dict(E=E, record=rec))
            C.need(
                rec['source_conductor'] == rec['target_conductor']
                if m == 3 and offset == 1
                else True,
                'half-affine numerator three cannot remove a conductor prime',
            )
            break
    print('half-affine', len(w), m, offset, counts, flush=True)
    return dict(source=w, m=m, offset=offset, counts=counts, witnesses=witnesses)


def main(affine=False):
    sources = [
        ((1, 1, 3, 1, 1, 2, 1, 3), 3, 1),
        ((1, 2, 1, 2, 1, 2, 2, 2), 3, 1),
        ((1,) * 12 + (2, 3, 7), 3, 1),
        ((1, 1, 3), 3, 1),
        ((1, 2), 3, -1),
        ((1, 1, 1, 2, 1, 1, 4), 3, -1),
        ((1, 1, 5), 5, 1),
        ((1, 3, 3), 5, 1),
        ((1, 4), 5, 1),
        ((1, 2, 1, 2, 1, 3), 3, 59),
    ]
    guard = json.loads((ASSETS / 'guard_witness.json').read_text())
    sources.append(
        (tuple(guard['expanded_dictionary_repair']['witness']['source']), 3, 1)
    )
    for obj in json.loads((ASSETS / 'paired_sources.json').read_text()):
        sources.append((sum(((1,) * s + (2, 2) for s in obj['s']), ()), 3, 1))
    if affine:
        out = [affine_search(w, m, b) for w, m, b in sources]
    else:
        out = [search(w, m, b) for w, m, b in sources]

    return out
