"""Height-aware reduction of the literal released source coefficients.

All dyadic alignment occurs on sources before clearing/evaluation. LLL is
only a candidate generator; the saved rows are checked by their exact source
norm, content, original-prefix order and common admissible roots.
"""

from __future__ import annotations

import json
import sys
import time
from fractions import Fraction as Q
from math import gcd
from pathlib import Path

import flint

HERE = Path(__file__).resolve().parents[1] / 'output'
from .heterogeneous_compression import cell_data
from .probe import bits, ck, image, norm, poly, w

flint.ctx.threads = 1


def attempt(label, r, m, bound):
    started = time.monotonic()
    data = json.loads((HERE / f'circuit_{label}_{r}_{m}.json').read_text())
    sources = [z for z in data['rows'] if z['name'].startswith(('circuit', 'reduced'))]
    L = max(z['L'] for z in sources)
    K = max(z['T'] for z in sources)
    weights = [bound * 2**i * 3 ** (L - i) for i in range(L + 1)] + [
        2**i * 3 ** (L - i) for i in range(L + 1)
    ]
    rows = []
    for z in sources:
        A, B = ({int(i): int(c) for i, c in p.items()} for p in z['source'])
        align = 2 ** (K - z['T'])
        coeff = [A.get(i, 0) for i in range(L + 1)] + [
            B.get(i, 0) for i in range(L + 1)
        ]
        rows.append([align * c * t for c, t in zip(coeff, weights)])
    matrix = flint.fmpz_mat(rows)
    reduced, transform = matrix.lll(transform=True)
    ck(transform * matrix == reduced, 'exact literal source LLL transformation')
    C, Ds, hs, bl = cell_data(label, 2 * r + 2 * m + 12)
    terms, G = w.series_terms(bl)
    precision = terms[-1][1] + G[-1]
    mod = 2**precision
    fmod = w.two_adic_value_mod(poly(bl), precision)
    out = []
    zero_rows = 0
    zero_images = 0
    for rownum, row in enumerate(reduced.tolist()):
        if not any(row):
            zero_rows += 1
            continue
        ck(
            all(int(x) % t == 0 for x, t in zip(row, weights)),
            'source coordinates remain integral',
        )
        c = [int(x) // t for x, t in zip(row, weights)]
        A = {i: a for i, a in enumerate(c[: L + 1]) if a}
        B = {i: a for i, a in enumerate(c[L + 1 :]) if a}
        LL = max(max(A, default=0), max(B, default=0))
        a = image(A, LL)
        b = image(B, LL)
        g = gcd(a, b)
        if not g:
            zero_images += 1
            continue
        z = (a * fmod - b) % mod
        ck(bool(z), 'known original prefix determines exact residual order')
        T = w.v2(z)
        ck(T >= K, 'dyadically aligned source order is retained')
        U = bound * norm(A, LL) + norm(B, LL)
        gain = Q(2 ** (T - w.v2(g)) * g, U)
        roots = []
        if a and (-b) % a == 0 and 1 <= (-b) // a <= bound:
            roots = [(-b) // a]
        ck(a != 0 or b != 0, 'nonzero affine polynomial')
        out.append(
            dict(
                row=rownum,
                L=LL,
                T=T,
                content=g,
                U=U,
                primitive_order=T - w.v2(g),
                gain_bits=bits(gain),
                good=gain > 1,
                roots=roots,
                source=[A, B],
            )
        )
    good = [z for z in out if z['good']]
    common = None
    for z in good:
        common = set(z['roots']) if common is None else common.intersection(z['roots'])
    covered = bool(good) and not common
    best = (
        max(out, key=lambda z: Q(2 ** z['primitive_order'] * z['content'], z['U']))
        if out
        else None
    )
    result = dict(
        label=label,
        r=r,
        m=m,
        bank_bound=bound,
        L=L,
        aligned_order=K,
        zero_rows=zero_rows,
        zero_images=zero_images,
        covered=covered,
        common_admissible_roots=None if common is None else sorted(common),
        rows=out,
        seconds=round(time.monotonic() - started, 3),
    )
    (HERE / f'height_{label}_{r}_{m}_{bound}.json').write_text(
        json.dumps(result, indent=2)
    )
    print(
        json.dumps(
            dict(
                label=label,
                r=r,
                m=m,
                bank_bound=bound,
                covered=covered,
                zero_images=zero_images,
                good=len(good),
                best=None
                if best is None
                else {k: v for k, v in best.items() if k not in ('source', 'U')},
                seconds=result['seconds'],
            )
        ),
        flush=True,
    )


if __name__ == '__main__':
    for arg in sys.argv[1:]:
        label, r, m, b = arg.split(',')
        attempt(label, int(r), int(m), int(b))
