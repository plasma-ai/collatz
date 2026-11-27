"""Repair constant source combinations with polynomial shifts and exact deflation."""

import json
import time
from fractions import Fraction as Q
from math import gcd
from pathlib import Path

import flint
from . import wider_sources as ws

flint.ctx.threads = 1
OUT = Path(__file__).resolve().parent.parent / 'output'


def run(shiftmax=4, count=12):
    start = time.monotonic()
    data = json.loads((OUT / 'wider_TM_12_3_10_1.json').read_text())
    old = [z for z in data['rows'] if z['name'].startswith('circuit')]
    old.sort(
        key=lambda z: Q(2 ** z['primitive_order'] * z['content'], z['U']), reverse=True
    )
    old = old[:count]
    sources = []
    for z in old:
        A, B = ({int(i): int(c) for i, c in p.items()} for p in z['source'])
        for j in range(shiftmax + 1):
            sources.append(
                dict(
                    A={i + j: c for i, c in A.items()},
                    B={i + j: c for i, c in B.items()},
                    T=z['T'] + j,
                )
            )
    L = max(max(max(s['A'], default=0), max(s['B'], default=0)) for s in sources)
    weights = [2**i * 3 ** (L - i) for i in range(L + 1)] * 2
    _, _, _, blocks = ws.hc.cell_data('TM', 42)
    precision, fmod = ws.pr.prefix_mod(tuple(tuple(z) for z in blocks), 3)
    mod = 1 << precision
    rows = []
    cuts = sorted(
        {min(s['T'] for s in sources), old[0]['T'], max(s['T'] for s in sources)}
    )
    for K in cuts:
        mat = []
        for s in sources:
            align = 2 ** max(0, K - s['T'])
            coeff = [s['A'].get(i, 0) for i in range(L + 1)] + [
                s['B'].get(i, 0) for i in range(L + 1)
            ]
            mat.append([align * c * w for c, w in zip(coeff, weights)])
        M = flint.fmpz_mat(mat)
        R, H = M.lll(transform=True)
        ws.pr.ck(H * M == R, 'exact shifted source transformation')
        count_out = 0
        for row in R.tolist():
            if not any(row):
                continue
            ws.pr.ck(
                all(int(c) % w == 0 for c, w in zip(row, weights)),
                'integral shifted coefficients',
            )
            coeff = [int(c) // w for c, w in zip(row, weights)]
            A, B = ws.P(coeff[: L + 1]), ws.P(coeff[L + 1 :])
            common = A.gcd(B)
            A, B = ws.hc.divexact(A, common), ws.hc.divexact(B, common)
            ad, bd = ws.hc.dp(A), ws.hc.dp(B)
            ell = max(A.degree(), B.degree())
            av, bv = ws.pr.image(ad, ell), ws.pr.image(bd, ell)
            g = gcd(av, bv)
            if not g:
                continue
            residual = (av * fmod - bv) % mod
            ws.pr.ck(bool(residual), 'exact shifted source order below tail reserve')
            T = ws.pr.w.v2(residual)
            U = ws.pr.norm(ad, ell) + ws.pr.norm(bd, ell)
            gain = Q(2**T * (g >> ws.pr.w.v2(g)), U)
            root = -bv // av if av and (-bv) % av == 0 else None
            rows.append(
                dict(
                    cut=K,
                    L=ell,
                    T=T,
                    content=g,
                    U=U,
                    gain_floor=ws.floorlog(gain),
                    good=gain > 1,
                    roots=[root] if root == 1 else [],
                    sign_guard=av * bv > 0,
                    divided_degree=common.degree(),
                    source=[ad, bd],
                )
            )
            count_out += 1
        print(
            json.dumps(
                dict(
                    stage='shifted_cut',
                    shiftmax=shiftmax,
                    count=count,
                    cut=K,
                    rows=count_out,
                    best_floor=max(z['gain_floor'] for z in rows),
                    seconds=round(time.monotonic() - start, 2),
                )
            ),
            flush=True,
        )
    result = dict(
        shiftmax=shiftmax,
        count=count,
        cuts=cuts,
        rows=rows,
        seconds=round(time.monotonic() - start, 2),
    )
    (OUT / f'shifted_{count}_{shiftmax}.json').write_text(json.dumps(result, indent=1))
    best = max(
        rows,
        key=lambda z: Q(
            2 ** (z['T'] - ws.pr.w.v2(z['content'])) * z['content'], z['U']
        ),
    )
    print(
        json.dumps(
            {k: v for k, v in best.items() if k not in ('source', 'U', 'content')}
        ),
        flush=True,
    )
