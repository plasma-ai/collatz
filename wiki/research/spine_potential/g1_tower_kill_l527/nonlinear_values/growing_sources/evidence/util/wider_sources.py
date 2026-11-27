"""Exact first test of a wider actual-cell source kernel.

Keep every two-phase equation; enlarge the coefficient columns, retain all
maximal circuits, and compare literal source costs. All outputs stay here.
"""

import importlib
import itertools
import json
import sys
import time
from fractions import Fraction
from math import gcd
from pathlib import Path

import flint

# Load the retained compressed-source implementation as a separate package.
# Relative imports then resolve within that owner, without a util collision.
import types

SUPPORT = Path(__file__).resolve().parents[3] / 'compressed_sources/evidence/util'
PKG = 'growing_compressed_support'
if PKG not in sys.modules:
    package = types.ModuleType(PKG)
    package.__path__ = [str(SUPPORT)]
    sys.modules[PKG] = package
hc = importlib.import_module(PKG + '.heterogeneous_compression')
rc = importlib.import_module(PKG + '.released_compression')
jc = importlib.import_module(PKG + '.joint_compression')
pr = importlib.import_module(PKG + '.probe')
flint.ctx.threads = 1
sys.set_int_max_str_digits(0)
P = flint.fmpz_poly
OUT = Path(__file__).resolve().parent.parent / 'output'


def floorlog(q):
    h = q.numerator.bit_length() - q.denominator.bit_length()
    if (
        (q.numerator < (q.denominator << h))
        if h >= 0
        else ((q.numerator << -h) < q.denominator)
    ):
        h -= 1
    return h


def attempt(label, r, m, cols, bound):
    start = time.monotonic()
    C, Ds, hs, blocks = hc.cell_data(label, 2 * r + 2 * m + 12)
    original = [
        [
            hc.mono(C[n - j][0] + phase * Ds[n - j], 2 ** C[n - j][1])
            for j in range(cols)
        ]
        for n in range(r + 1, r + m + 1)
        for phase in (0, 1)
    ]
    pr.ck(cols <= r + 1, 'all actual cell indices nonnegative')
    rows = [
        [hc.divexact(p, jc.polynomial_content(row)) for p in row] for row in original
    ]
    colg = [jc.polynomial_content([row[j] for row in rows]) for j in range(cols)]
    rows = [[hc.divexact(p, colg[j]) for j, p in enumerate(row)] for row in rows]
    common = P([1])
    for g in colg:
        common = hc.divexact(common * g, common.gcd(g))
    restore = [hc.divexact(common, g) for g in colg]
    size = 2 * m
    minors = {
        ids: hc.det([[row[j] for j in ids] for row in rows])
        for ids in itertools.combinations(range(cols), size)
    }
    print(
        json.dumps(
            {
                'stage': 'minors',
                'label': label,
                'r': r,
                'm': m,
                'cols': cols,
                'count': len(minors),
                'seconds': round(time.monotonic() - start, 2),
            }
        ),
        flush=True,
    )
    circuits = []
    labels = []
    for ids in itertools.combinations(range(cols), size + 1):
        a = [P([]) for _ in range(cols)]
        for k, j in enumerate(ids):
            a[j] = (-1) ** k * minors[ids[:k] + ids[k + 1 :]] * restore[j]
        if any(a):
            circuits.append(rc.primitive(a))
            labels.append('circuit:' + ','.join(map(str, ids)))
    # Polynomial row reduction can inflate rational coefficient heights before
    # the weighted objective is even reached. Assess the circuits directly;
    # the integer reduction below retains their literal cost throughout.
    reduced, changes = [], 0
    print(
        json.dumps(
            {
                'stage': 'reduced',
                'rows': len(reduced),
                'changes': changes,
                'seconds': round(time.monotonic() - start, 2),
            }
        ),
        flush=True,
    )
    candidates = list(zip(labels, circuits)) + [
        ('reduced:' + str(j), z) for j, z in enumerate(reduced)
    ]
    precision, fmod = pr.prefix_mod(tuple(tuple(z) for z in blocks), 3)
    mod = 1 << precision
    sources = []
    for name, a in candidates:
        for eq in original:
            pr.ck(
                not sum((p * q for p, q in zip(a, eq)), P([])),
                'original phase equations',
            )
        A0 = sum(a, P([]))
        B = P([1, -1]) * A0
        for j, aj in enumerate(a):
            for n in range(r - j + 1):
                e, g = C[n]
                B += aj * (hc.mono(e + Ds[n], 2**g) - hc.mono(e + 1, 2**g))
        A = P([1, -2]) * A0
        if not A and not B:
            continue
        gpoly = A.gcd(B)
        A, B = hc.divexact(A, gpoly), hc.divexact(B, gpoly)
        sources.append((name, hc.dp(A), hc.dp(B)))

    def assess(name, A, B):
        L = max(max(A, default=0), max(B, default=0))
        av, bv = pr.image(A, L), pr.image(B, L)
        g = gcd(av, bv)
        if not g:
            return None
        residual = (av * fmod - bv) % mod
        pr.ck(bool(residual), 'prefix long enough for exact order')
        T = pr.w.v2(residual)
        U = bound * pr.norm(A, L) + pr.norm(B, L)
        gain = Fraction((1 << T) * (g >> pr.w.v2(g)), U)
        root = -bv // av if av and (-bv) % av == 0 else None
        roots = [root] if root is not None and 1 <= root <= bound else []
        return dict(
            name=name,
            L=L,
            T=T,
            content=g,
            U=U,
            primitive_order=T - pr.w.v2(g),
            gain_floor=floorlog(gain),
            good=gain > 1,
            roots=roots,
            sign_guard=av * bv > 0,
            image=[av, bv],
            source=[A, B],
        )

    output = [z for z in (assess(*s) for s in sources) if z is not None]
    print(
        json.dumps(
            {
                'stage': 'circuits_assessed',
                'count': len(output),
                'best_floor': max(z['gain_floor'] for z in output),
                'seconds': round(time.monotonic() - start, 2),
            }
        ),
        flush=True,
    )
    # The LLL first test keeps all sources at their literal weighted integer
    # coordinates. Exact transformation and every returned source are checked.
    L = max(z['L'] for z in output)
    K = max(z['T'] for z in output)
    weights = [bound * 2**i * 3 ** (L - i) for i in range(L + 1)] + [
        2**i * 3 ** (L - i) for i in range(L + 1)
    ]
    matrows = []
    for z in output:
        A, B = z['source']
        coeffs = [A.get(i, 0) for i in range(L + 1)] + [
            B.get(i, 0) for i in range(L + 1)
        ]
        align = 1 << (K - z['T'])
        matrows.append([align * c * w for c, w in zip(coeffs, weights)])
    mat = flint.fmpz_mat(matrows)
    red, transform = mat.lll(transform=True)
    pr.ck(transform * mat == red, 'integral literal-source transformation')
    zero = 0
    for j, row in enumerate(red.tolist()):
        if not any(row):
            zero += 1
            continue
        pr.ck(
            all(int(x) % w == 0 for x, w in zip(row, weights)),
            'weighted coordinates integral',
        )
        coeff = [int(x) // w for x, w in zip(row, weights)]
        A = {i: c for i, c in enumerate(coeff[: L + 1]) if c}
        B = {i: c for i, c in enumerate(coeff[L + 1 :]) if c}
        z = assess('height:' + str(j), A, B)
        if z is not None:
            pr.ck(z['T'] >= K, 'aligned original order retained')
            output.append(z)
    good = [z for z in output if z['good']]
    common_roots = None
    for z in good:
        common_roots = (
            set(z['roots'])
            if common_roots is None
            else common_roots.intersection(z['roots'])
        )
    best = max(
        output,
        key=lambda z: Fraction((1 << z['primitive_order']) * z['content'], z['U']),
    )
    summary = dict(
        label=label,
        r=r,
        m=m,
        cols=cols,
        bound=bound,
        minors=len(minors),
        circuits=len(circuits),
        reduced=len(reduced),
        changes=changes,
        best={
            k: v
            for k, v in best.items()
            if k not in ('source', 'image', 'U', 'content')
        },
        good=len(good),
        covered=bool(good) and not common_roots,
        zero_rows=zero,
        seconds=round(time.monotonic() - start, 2),
    )
    result = summary | {'rows': output, 'input_fillers': hs[: r + m + 2]}
    (OUT / f'wider_{label}_{r}_{m}_{cols}_{bound}.json').write_text(
        json.dumps(result, indent=1)
    )
    print(json.dumps(summary), flush=True)


def run():
    attempt('TM', 12, 3, 10, 1)
